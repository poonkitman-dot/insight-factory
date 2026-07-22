# Insight Factory

**Research & Content Intelligence Radar** —— 一个面向学术研究者与中文内容创作者的开源 AI 情报工作流。

Insight Factory 不追求“把一周的新闻全部堆在一起”，而是把公开信号加工成两类可执行成果：

- 科研机会：研究空白、论文种子、研究问题、方法建议与科研价值评分；
- 内容机会：小红书选题、标题、开场钩子、内容大纲与传播价值评分。

同一批信号只采集一次，但在分析阶段分成双轨输出。档案学、教育、医疗等专业领域不会污染通用趋势判断，而是作为独立的 **Domain Lens（领域透镜）** 叠加分析。

## 核心思路

```text
公开信号
  ↓
信源健康检查 → 去重与证据分级
  ↓
按信源分类聚类（X / YouTube / 官方博客 / 论文 / GitHub）
  ↓
跨信源趋势主线（必须由多个独立来源支持）
  ↓
中性核心分析
  ├─ 科研机会
  └─ 中文内容机会
  ↓
可选领域透镜（例如档案学）
  ↓
关键原文排序 + HTML 雷达
```

### 为什么先按信源聚类

不同信源回答的问题不同：X 擅长捕捉早期弱信号，YouTube/Podcast 提供长访谈与实践细节，官方博客确认产品事实，论文提供可检验的概念、方法和证据。先分别总结，再做跨源汇总，可以避免把转述当成多个独立证据，也保留每条结论的来源语境。

### 为什么把“通用趋势”和“领域分析”分开

跨信源趋势主线、按信源聚类、双轨机会矩阵只依据已采集信息，不预设档案学结论。专业交叉分析放在后置 Domain Lens 中，因此同一套雷达可以复用于档案学、教育、公共治理或其他研究方向。

## 页面结构

1. 全信源趋势总标题与一句话判断；
2. 跨信源趋势主线；
3. 按信源分类聚类与信源连通情况；
4. 双轨机会矩阵；
5. 科研机会清单与小红书机会清单；
6. 可选领域透镜；
7. 按价值排序的关键原文，明确作者、平台、日期与链接。

## 快速开始

要求：Python 3.9+。演示流程只使用 Python 标准库，无需安装依赖。

```bash
git clone https://github.com/YOUR_NAME/insight-factory.git
cd insight-factory
python3 scripts/run_demo.py
open examples/sample-dashboard.html
```

运行后会从 `examples/sample-signals.json` 生成：

- `examples/sample-analysis.json`
- `examples/sample-dashboard.html`

这份演示数据是虚构且可公开复用的，不代表实时新闻。

## 安装为 Codex Skill

```bash
python3 scripts/install_skill.py
```

然后在 Codex 中使用：

```text
使用 $insight-factory 分析过去一周的 AI 信号，分别生成科研选题和小红书内容机会，并输出 HTML 雷达。
```

也可以手动把 `skill/insight-factory` 复制到 `$CODEX_HOME/skills/insight-factory`。

## 接入真实信源

复制 `config/sources.example.toml` 为本机配置，根据需要启用：

- X：优先官方 API；令牌只从 `X_BEARER_TOKEN` 环境变量或系统钥匙串读取；
- YouTube：优先公开频道 RSS，字幕作为独立可用性指标；
- Blog/RSS：官方 RSS/Atom；
- Academic：arXiv、OpenAlex 等公开学术接口；
- GitHub：Release、Trending 或仓库事件。

所有采集器都应输出 `docs/data-contract.md` 中的统一数据结构。项目不包含任何 Cookie、API Token、个人路径或真实私有采集结果。

## 评分

科研与内容采用独立评分，避免“热度高”等同于“学术价值高”。

- Research Score：新颖性、问题重要性、证据基础、可研究性、可发表性；
- Content Score：新鲜度、受众相关性、可解释性、视觉化潜力、讨论潜力；
- Domain Fit：仅在开启领域透镜时计算，不回写通用趋势。

每项 0–10 分，默认等权平均。评分必须附一条简短理由；证据不足时降置信度，不制造精确感。

## 项目结构

```text
skill/insight-factory/   Codex Skill 本体
config/                  无秘密的信源配置示例
docs/                    架构、数据契约与方法论
scripts/                 演示、安装与安全验证工具
examples/                可复现的虚构样例与 HTML 页面
```

## 安全

不要把 Cookie、Bearer Token、Access Token 或浏览器会话粘贴进提示词、日志、HTML 或 Git 仓库。详见 [SECURITY.md](SECURITY.md)。

## License

[MIT](LICENSE)
