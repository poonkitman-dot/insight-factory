# Data Contract

采集适配器输出 JSON：顶层包含 `window`、`sources` 和 `signals`。

`signals[]` 必填：`id`、`source_id`、`source_kind`、`title`、`url`、`published_at`、`author`、`summary`。可选：`content`、`tags`、`language`、`engagement`、`canonical_url`、`evidence_level`。

`sources[]` 使用 `sources-and-dashboard.md` 的 Source Health 字段。时间均使用带时区 ISO 8601；URL 不含认证参数；未知值使用 `null`，不要编造。
