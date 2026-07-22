# Insight Factory

**Research & Content Intelligence Radar** —— 一个面向学术研究者与中文内容创作者的开源 AI 情报工作流。

Insight Factory 不追求“把一周的新闻全部堆在一起”，而是把公开信号加工成两类可执行成果：

- 科研机会：研究空白、论文种子、研究问题、方法建议与科研价值评分；
- 内容机会：小红书选题、标题、开场钩子、内容大纲与传播价值评分。

同一批信号只采集一次，但在分析阶段分成双轨输出。档案学、教育、医疗等专业领域不会污染通用趋势判断，而是作为独立的 **Domain Lens（领域透镜）** 叠加分析。

## 项目缘起：不是再造一个“新闻篮子”

这个项目最初参考了 [ai-creator-radar](https://github.com/yimeizhanggemini-arch/ai-creator-radar) 的设计。它给我最大的启发，不是“应该关注哪几个账号”，而是两件更耐用的事：

1. **先把信源分开看。** X、YouTube、官方博客和论文各有脾气：X 像消息灵通的前线记者，YouTube/Podcast 像愿意坐下来讲完整故事的访谈者，官方博客负责确认事实，论文则负责追问“证据在哪里”。
2. **再把消息聚成主题，并判断价值。** 十个人讨论同一件事，不应该在日报里占十行；它们更可能共同指向一条正在升温的趋势。系统需要合并重复信息、保留不同观点，并判断哪些值得研究、哪些适合做内容、哪些只需要看一眼。

在真正搭建采集流程时，我也踩到了一个很现实的坑：**雷达再聪明，信号线没接通也只能看见一片雪花。** 在我的本机网络环境中，X 和部分 YouTube 请求只有在代理软件开启全局模式或 TUN 模式后才能稳定连通；仅仅在浏览器里“能打开网页”，并不代表后台采集脚本也能访问同一个地址。不同地区和网络环境可能不同，因此项目会把“信源是否连通”作为正式结果展示，而不是采集失败后悄悄跳过。

X 还有第二道门槛：本项目当前用于稳定、可追溯采集的路线是 **X 官方 API**。这需要开发者账号、有效的 API 权限，以及能够覆盖所用端点和调用量的付费方案或额度；具体套餐和价格可能变化，请以 X Developer Platform 的当前说明为准。仓库不会提供共享 Token，也不会建议把 Cookie 复制进配置文件。

如果用一句简单的话解释 Insight Factory，它就像一间小型情报厨房：

> 信源是食材，聚类是把同类食材放在一起，趋势分析是判断这一桌最近流行什么口味；最后，同一锅信息会盛成两盘菜——一盘给科研选题，一盘给中文内容创作。

它的目标不是让你每天读更多，而是帮助你更快决定：**什么值得继续追、什么可以变成论文、什么值得今天就发。**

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
git clone https://github.com/poonkitman-dot/insight-factory.git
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
