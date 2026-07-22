# Sources and Dashboard

## Source health

每个信源维护：`source_id`、`label`、`kind`、`endpoint`、`auth_mode`、`status`、`last_checked_at`、`last_success_at`、`fetched_count`、`accepted_count`、`duplicate_count`、`failure_count`、`latency_ms`、`message`。

状态仅使用：

- `connected`：最近检查成功；
- `degraded`：仍可采集，但存在限流、部分失败或内容不完整；
- `auth_required`：端点可达，但需要认证；
- `not_configured`：缺少账号、channel ID 或配置；
- `blocked`：网络、地区、平台策略或持续错误阻断。

采集优先级：公开官方页面/RSS → 官方 API/OAuth → 用户已登录浏览器中的可见公开页面。默认不使用 Cookie 文件。

## Source semantics

- X：早期观点、实践反馈和弱信号；优先官方 API。
- YouTube/Podcast：长访谈、教程、完整论证；分别记录视频发现和字幕可用性。
- Official Blog/RSS：产品事实、版本说明和官方立场。
- Academic：概念、方法与可检验证据；预印本须标注。
- GitHub：代码、Release、Issue 和采用信号。

## Dashboard

页面显示观察窗口、截止时间、连接源/总源数、原始/保留/重复条目数、各源状态、按源采集量、跨源趋势、双轨机会矩阵和关键原文。HTML 内嵌聚合 JSON，不发起浏览器端网络请求。颜色不是唯一状态编码。
