# UTM 字段与验收

广告级 URL Parameters 对应 creative.url_tags。网站广告与带网站目的地的合作广告使用同一规则。纯站内互动或增粉跳过。

```text
utm_source=facebook&utm_medium=paid_social&utm_campaign={{campaign.id}}&utm_term={{adset.id}}&utm_content={{ad.id}}
```

检查入口是 scripts/audit_utm.py。按目标键解析，顺序不影响匹配。快照 has_website 必须为布尔值，确认未填写用空字符串。完整收集所有 landing_urls 后才标记 links_complete。落地页已有同名键时标 link_conflict，先解决冲突。无效格式、未返回、地址冲突时不自动生成计划。保留非目标键的原顺序和编码。禁止将动态宏替换为实际 ID。仅在明确授权时同步，回读实际绑定创意和所有链接。
