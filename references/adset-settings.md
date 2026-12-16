# 广告组 · Ad set

读取父级状态和起止时间，在账户时区核对投放期。将核验结果写入 in_schedule。保留排期与原始 targeting 快照。

| 项目 | 取值和例外 |
| --- | --- |
| 转化 | destination_type、promoted_object.pixel_id、custom_event_type、optimization_goal。网站购买模板为 WEBSITE、指定数据集、PURCHASE、OFFSITE_CONVERSIONS |
| 预算 | 系列未管理预算时额外核对广告组日预算、总预算、出价限制及花费上限。只按用户指定金额操作 |
| 地域 | 分别比对 countries、cities、regions、excluded_geo。城市对象保留 key、半径及单位。仅在明确要求的城市或地区使用 geo_expansion |
| 语言 | 用 adlocale 解析 locales。语言、国籍与翻译开关分开核对。保留市场例外 |
| 受众 | 核对 advantage_audience、age_min、age_max、genders、interests、custom_audiences、lookalikes、exclude_buyers。区分硬性约束与建议，核对年龄建议区间和嵌套兴趣条件，保留原逻辑 |
| 设备与版位 | 检查 publisher_platforms、各平台 positions、device_platforms 和独立设备限制。核对完整 targeting 后才标 targeting_complete。发现指定设备时，先确认是否属于必要约束 |
| 时间 | start_time、end_time 使用含时区的时间串。排期变更须单独授权 |

未见某个限制字段时不要自动归一为空数组。确认完全不限制才填 []。定向差异须在该市场的策略下评估。只有核对完硬性限制后才生成候选修改。更新 targeting 时保留未涉及的所有可写字段。
