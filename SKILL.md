---
name: meta-ads-standardize
metadata:
  version: "2.0.0"
description: 检查 Meta Ads 广告系列、广告组与广告的预算出价、归因、受众、版位、创意及 UTM。适用于只读审计、跨市场比较、按授权统一设置、发布后验收和冲突感知的恢复规划。Use for Meta Ads campaign settings audits and creative standardization.
---

# Meta Ads 多市场设置同步

按当前 Agent 的工具及授权范围执行。Codex 以外的客户端使用其原生 MCP 配置、OAuth 和技能调用方式，跳过 Codex 专用命令。脚本路径相对本技能目录解析。缺少在线连接时仅做离线分析或给出配置步骤。

用户仅要求检查、建议或梳理时只读。明确要求修改时只执行指定范围。用户指定的设置优先于下表。缺少明确市场时保留原定位。只处理网站购买系列，其他目标需用户明确指定。

## 前置步骤 · Connect

在线操作前先使用 [$codex-meta-ads-connect](https://github.com/aidenduan-growth/codex-meta-ads-connect) 的只读验收流程。复用同一会话已验证的连接，核对身份、账户范围、广告组与创意读取能力。未安装时可用现有授权连接完成等效检查。按账户隔离权限失败，禁止自动扩权。离线检查无需登录。

## v2.0 工作入口

按任务读取相应文件，所有路径相对技能根目录。先用 [快照与模式](references/modes.md) 确认输入范围。通过 [review.py](scripts/review.py) 执行 audit、compare、standardize、verify 或 rollback。默认只读审计。脚本只生成报告或计划，写入和恢复由已获授权的在线工具执行。若用户只要求规划，不提交任何改动。

| 范围 | 核对依据 |
| --- | --- |
| Campaign | [目标、预算、竞价、实验与特殊类别](references/campaign-settings.md) |
| Ad Set | [转化、受众、地域、版位与排期](references/adset-settings.md) · [归因与计数](references/attribution.md) |
| Ad | [身份、广告形式、展示与翻译](references/ad-settings.md) · [UTM](references/utm-standards.md) |
| 共用 | [命名约定](references/naming-conventions.md) · [策略模板](templates/default-settings.json) · [虚构快照](templates/demo.json) |

模板值是网站购买场景的运营偏好，不代表平台强制要求。按市场复制策略文件并只修改实际目标值。核对原始字段、账户币种、资产权限和支持程度，再生成候选变更。不得把归一化字段名直接作为写入参数。

## 定位和范围

1. 通过用户已连接的 Meta Marketing API 或 MCP 核对账户与系列 ID。重名且无法定位时请用户选择。不要把凭据写入文件或聊天。无写入能力时提供差异清单并说明阻塞项。
2. 分页读取广告组和广告。默认仅处理系列、组、广告均为 ACTIVE 且处于投放期的对象。分列暂停、处理、审核、已到期的项目。不要因子广告开关打开而修改暂停组。跨系列按用户顺序分别执行。
3. 私下保存变更前的投放状态、创意 ID、完整可写配置与时间。发布前再比对当前 ID 和设置，遇到冲突跳过并重算。仅同步差异，已符合的广告不重发。
4. 每个市场独立解析国家和语言。用 adlocale 搜索当前语言选项。简体中文与香港、台湾繁体分别解析，不能用语言代替地域。若要求仅限某地，检查城市、半径、排除、地域扩展及地域类型，不能自动添加相邻市场。不要从参考组复制其他市场的受众。

## 默认模板

| 项目 | 策略 |
|---|---|
| 受众和版位 | 开启 Advantage+ 受众和自动版位，保留市场、语言及明确的硬性约束 |
| 转化与归因 | 核对网站 Purchase。保留像素、预算、出价、排期和原有归因。归因不可编辑时报告，不重建广告组 |
| 翻译 | 文案和有旁白的视频语音开启，按市场例外覆盖。翻译语言与定向语言分开管理 |
| 创意 | 文案优化、多图转视频开启。图片背景生成、动画、扩图、亮度对比度、视频自动裁剪、滤镜和扩展关闭 |
| 目的地 | 保留落地页，UTM 按下节处理。关闭自动选择页面、落地页截图、网站附加链接和商品浏览 |
| 其他 | 关闭多广告主广告、商品元数据自动化、隐藏价格。保留标准增强的其他子项和 CV transformation |
| Related media | 检查关联素材选择数量，目标为零。它与多广告主广告不同。接口不可见时标为待核实，不能凭素材列表断定关闭 |

## 广告级 URL Parameters

```text
utm_source=facebook&utm_medium=paid_social&utm_campaign={{campaign.id}}&utm_term={{adset.id}}&utm_content={{ad.id}}
```

- 在用户已授权新建的网站广告流程中使用以上动态模板。含网站目的地的 Partnership Ads 同样适用。纯互动或增粉且无网站跳转的 Post Boost 跳过。不能仅凭广告形式判断。
- 读取实际绑定的 creative.url_tags 和全部落地页、CTA、素材链接。按键比较五个值，保留双花括号，忽略参数顺序。缺失、错误、同名重复及链接冲突分开报告。禁止用实际 ID 替换动态宏。字段缺失先定向重读，仍不可见则标记未知。
- 只有明确授权 UTM 同步才修改现有广告。保留无关参数及原始编码，禁止向原始落地页重复追加。若与落地页同名键冲突且无权修改链接，跳过并报告。提交后按原广告 ID 重新读取真实绑定和 url_tags，核对五个键各出现一次及其他参数不变。写入返回成功但实际未变时报告失败。
- 离线脚本输入创意对象加布尔值 has_website。明确为空使用空字符串 url_tags。未返回、非字符串或无法判断目的地时保留为待核实。脚本会检查已提供的 landing_urls，未提供完整链接时必须补查。

## 读回字段与常见例外

- 用 status、effective_status、父级状态和起止时间共同判定投放范围。组级读取 targeting、promoted_object、optimization_goal、attribution_spec。核对实际国家集合、locales、targeting_automation.advantage_audience 和 individual_setting.geo。城市扩展仅在明确授权且适用时启用。不得把一个市场的城市列表复制到全国组。
- 使用 creative.destination_spec.website.optimization.status 检查自动选页，使用 creative.creative_sourcing_spec.destination_screenshot_spec.enroll_status 检查落地页截图。多广告主广告读取 creative.contextual_multi_ads.enroll_status。三项独立核验。
- 创意子项读取 degrees_of_freedom_spec.creative_features_spec。具体字段见 [离线比对脚本](scripts/audit.py)。保留已有 customizations。视频声轨是否适合配音须另查，静态图片跳过语音。翻译开关开启并不保证每个语言生成译音。
- 汇总接口缺字段时复查创意详情，继续缺失则保持未知。旧版名称宏归为 mismatch，误填广告正文、整条 URL 或格式错误归为 invalid_format。不要在报告中复述原始内容。对同名重复键、失效宏与无关参数分别处理。

## 操作与验证

使用 scripts/audit.py 对单条或多条已读取的创意 JSON 做离线比对。输入为创意数组，每项包含本地代号 alias 和可选布尔值 has_voice。不要向脚本传入令牌。脚本输出字段路径、当前值及目标值，缺失值只做待核实提示。模板只适用于支持对应功能的素材。

    python3 scripts/audit.py < creatives.json

- 自动版位按当前接口移除 publisher_platforms、各平台 positions 和手动设备限制，保留其他 targeting 字段。遇到明确设备限制冲突先说明。回读确认限制已移除，选择多个平台仍可能是手动版位。
- 修改前确认接口版本和写权限。只写支持的字段。不可原地修改的创意，在用户已授权发布且可完整保留原素材时，创建候选创意并校验后挂回原广告。不要把只读返回值整体回写，不发送弃用的 standard_enhancements 总开关。保留原主页、身份、视频或图片、封面、正文、标题、CTA、链接、未授权修改的 UTM 及版位专属素材。已有帖子、合作广告或动态素材无法无损保留时跳过。
- 先验证每种素材的一条样本。读回候选配置，确认目标及保留项，再更新原广告的 creative_id。不得另建在投广告或暂停旧广告。写入超时先读回，避免重复提交。同类失败停止批量写入。发现意外差异，优先恢复本次改动前的原绑定并核验，避免覆盖并发编辑。
- 最终从广告重新读取实际绑定的创意和广告组。按市场报告已修改、已符合、不支持、未确认、失败数量及广告处理状态。IN_PROCESS 和 PENDING_REVIEW 不能报告为正常投放。只在私有环境保存回滚记录，不上传客户数据。
