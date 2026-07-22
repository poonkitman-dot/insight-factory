# Architecture

Insight Factory 将采集、证据整理、分析和呈现拆开：

1. Source adapters 只负责连接与标准化，不做趋势结论。
2. Evidence layer 做去重、来源归属和证据分级。
3. Source-lane clustering 保留各平台语境。
4. Cross-source synthesis 寻找独立来源共同支持的变化。
5. Opportunity engine 生成科研与内容双轨结果。
6. Domain Lens 在中性核心之后叠加专业解释。
7. Renderer 生成 Markdown、JSON 和离线 HTML。

这种分层使采集故障不会污染分析规则，也让同一分析方法可以换信源、换领域、换呈现风格。
