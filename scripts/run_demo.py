#!/usr/bin/env python3
"""Build a deterministic, offline Insight Factory demo from sanitized signals."""

from __future__ import annotations

import html
import json
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "examples" / "sample-signals.json"
ANALYSIS = ROOT / "examples" / "sample-analysis.json"
DASHBOARD = ROOT / "examples" / "sample-dashboard.html"


def score(tags: list[str]) -> tuple[float, float]:
    research = 8.6 if "evaluation" in tags else 6.8
    content = 8.2 if "agent" in tags else 7.4
    return research, content


def build_analysis(data: dict) -> dict:
    groups = defaultdict(list)
    tag_counts = Counter()
    for signal in data["signals"]:
        groups[signal["source_kind"]].append(signal)
        tag_counts.update(signal.get("tags", []))

    trends = []
    for tag, count in tag_counts.most_common():
        supporting = sorted({s["source_kind"] for s in data["signals"] if tag in s.get("tags", [])})
        if len(supporting) >= 2:
            trends.append({"name": f"{tag.title()} moves from discussion to verification", "supporting_lanes": supporting, "signal_count": count, "confidence": "medium"})

    opportunities = []
    for tag, count in tag_counts.most_common(3):
        r, c = score([tag])
        opportunities.append({
            "topic": tag,
            "research_score": r,
            "content_score": c,
            "research_seed": f"Operationalizing and evaluating {tag} in real workflows",
            "xiaohongshu_topic": f"{tag.title()} 为什么从热词变成了工作流关键？",
            "evidence_count": count,
        })

    ranked = sorted(data["signals"], key=lambda s: (len(s.get("tags", [])), "paper" == s["source_kind"]), reverse=True)
    return {
        "window": data["window"],
        "headline": "Agent systems are moving from impressive demos toward verifiable workflows",
        "source_health": data["sources"],
        "source_clusters": {kind: {"count": len(items), "summary": f"{len(items)} accepted signals", "signal_ids": [i["id"] for i in items]} for kind, items in groups.items()},
        "trends": trends,
        "opportunities": opportunities,
        "ranked_originals": ranked,
        "note": "Fictional demonstration data; not a current news report."
    }


def render(analysis: dict) -> str:
    health = "".join(
        f"<tr><td>{html.escape(s['label'])}</td><td>{s['kind']}</td><td><span class='status'>{s['status']}</span></td><td>{s['accepted_count']}/{s['fetched_count']}</td><td>{html.escape(s['message'])}</td></tr>"
        for s in analysis["source_health"]
    )
    trends = "".join(
        f"<article class='card'><span class='kicker'>TREND {i:02}</span><h3>{html.escape(t['name'])}</h3><p>Channels: {', '.join(t['supporting_lanes'])} · Confidence: {t['confidence']}</p></article>"
        for i, t in enumerate(analysis["trends"], 1)
    ) or "<p>No cross-source trend met the evidence threshold.</p>"
    cards = "".join(
        f"<article class='opp'><div><span>{html.escape(o['topic']).upper()}</span><h3>{html.escape(o['research_seed'])}</h3><p>Research {o['research_score']:.1f}</p></div><div><span>小红书</span><h3>{html.escape(o['xiaohongshu_topic'])}</h3><p>Content {o['content_score']:.1f}</p></div></article>"
        for o in analysis["opportunities"]
    )
    originals = "".join(
        f"<li><a href='{html.escape(s['url'])}'>{html.escape(s['title'])}</a><small>{html.escape(s['author'])} · {s['source_kind']} · {s['published_at'][:10]}</small></li>"
        for s in analysis["ranked_originals"]
    )
    payload = html.escape(json.dumps(analysis, ensure_ascii=False))
    return f"""<!doctype html><html lang='zh-CN'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>Insight Factory Demo</title><style>
    :root{{--ink:#101010;--paper:#fff8e8;--pink:#ff4fa3;--cyan:#41dbe5;--yellow:#ffe45c}}*{{box-sizing:border-box}}body{{margin:0;background:var(--paper);color:var(--ink);font-family:ui-sans-serif,system-ui,"PingFang SC",sans-serif}}main{{max-width:1120px;margin:auto;padding:32px}}header{{border:4px solid;padding:40px;background:var(--yellow);box-shadow:10px 10px 0 var(--ink)}}.eyebrow,.kicker,article span{{font-weight:900;letter-spacing:.08em}}h1{{font-size:clamp(42px,8vw,96px);line-height:.92;margin:16px 0}}section{{margin:64px 0}}h2{{font-size:32px}}.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:22px}}.card,.opp{{border:3px solid;padding:22px;background:white;box-shadow:7px 7px 0 var(--ink)}}.card:nth-child(odd){{background:var(--cyan)}}.opp{{display:grid;grid-template-columns:1fr 1fr;gap:20px;background:var(--pink)}}.opp>div{{background:white;border:2px solid;padding:18px}}table{{width:100%;border-collapse:collapse;background:white}}th,td{{border:2px solid;padding:12px;text-align:left}}.status{{background:var(--yellow);padding:3px 7px}}li{{margin:18px 0}}small{{display:block;margin-top:4px}}a{{color:inherit;font-weight:800}}footer{{border-top:3px solid;padding-top:18px}}@media(max-width:650px){{main{{padding:18px}}.opp{{grid-template-columns:1fr}}}}
    </style></head><body><main><header><div class='eyebrow'>INSIGHT FACTORY · SAMPLE RADAR</div><h1>{html.escape(analysis['headline'])}</h1><p>{html.escape(analysis['note'])}</p></header><section><h2>01 跨信源趋势主线</h2><div class='grid'>{trends}</div></section><section><h2>02 信源连通与采集</h2><table><thead><tr><th>信源</th><th>类型</th><th>状态</th><th>保留/采集</th><th>说明</th></tr></thead><tbody>{health}</tbody></table></section><section><h2>03 双轨机会</h2><div class='grid'>{cards}</div></section><section><h2>04 关键原文</h2><ol>{originals}</ol></section><footer>Offline HTML · Embedded analysis data</footer><script type='application/json' id='insight-data'>{payload}</script></main></body></html>"""


def main() -> None:
    data = json.loads(INPUT.read_text(encoding="utf-8"))
    analysis = build_analysis(data)
    ANALYSIS.write_text(json.dumps(analysis, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    DASHBOARD.write_text(render(analysis), encoding="utf-8")
    print(f"Wrote {ANALYSIS.relative_to(ROOT)}")
    print(f"Wrote {DASHBOARD.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
