# 广告系列 · Campaign

以账户时区、币种和系列 ID 确认范围。以同一账户内的对象为一批，读取完整分页。

| 快照字段 | 检查方法 |
| --- | --- |
| objective | 网站销售模板期望 OUTCOME_SALES。其他目标仅报告，不套用购买模板 |
| budget_level、budget_type、budget_minor、currency | 核对预算归属、日预算或总预算、账户币种及最小货币单位。系列无预算字段时继续查组级，不能推断预算为零 |
| bid_strategy | 默认最大数量 LOWEST_COST_WITHOUT_CAP。结合组级有效出价读取 |
| cost_cap、roas_goal、value_optimization | 从有效出价约束、最低回报目标及组级优化目标确认。不同组配置不一致时保留未知并逐组列出 |
| ab_test | 查看实验关联。无法访问实验时留空 |
| special_ad_categories | 按业务、地域及适用政策核验声明，不能为了扩展定向自动移除 |
| name_ok | 根据已确认的命名约定判断 |

默认模板偏好系列预算，已有组预算或价值优化需单独评估。变更预算归属、投放目标和出价可能影响投放，不能通过创建平行系列解决。模板中的值是可选运营偏好。
