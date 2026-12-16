# 快照协议与五种模式

在技能根目录运行 Python 3。脚本只读本地文件，结果输出到标准输出。快照和计划可能包含敏感信息，存入私有目录，不能提交至公开仓库。每个市场单独使用模板副本。

## 输入

参考 templates/demo.json。顶层为 campaign、adset、ad 三个数组。每项提供稳定的本地 alias，子项 parent 指向父级 alias。两个状态均为 ACTIVE 且广告组 in_schedule 为 true 才纳入。比较不同系列时用私有映射对齐同一职责的代号；验收和恢复必须沿用同一对象的映射，不可跨账户套用。

支持归一化字段和部分嵌套 API 数据。字段清单见 templates/default-settings.json。脚本解析 targeting、promoted_object、attribution_spec 及 creative 下的增强字段。其他值需由 Agent 核实后按模板字段名补入。仅在完整读取后填 targeting_complete 和 links_complete。未提供值标 unknown，已确认不支持用 unsupported 字段名数组。模板 null 表示保留，[] 表示明确无限制。数组按无序集合比较，素材顺序、受众嵌套逻辑需另行比对。只用可信快照和本地生成的计划。

## 执行

- audit 逐字段输出状态，review 表示受保护的差异，excluded 表示投放范围外或状态不完整。
- compare 以左、右快照同级同代号比较，列出变化字段。缺失对象单列。
- standardize 仅为 --fields 指定的明确差异输出 before 和 after。先检查审计结果，计划为空不能证明所有设置符合。计划不是 API 请求体。
- verify 对原计划及重新读取的快照逐字段比对。verified 表示值相同。另行核对目标绑定和非目标字段。
- rollback 比对当前值和计划。仅 restore_candidate 且有成功回执、原始快照及恢复授权时才考虑还原。conflict、inactive_or_missing、already_restored 均跳过。恢复前再次核对真实对象、版本与绑定，恢复后再次读取验证。不要删除候选创意。

线上写入由用户已授权的 Agent 连接执行。预算、出价、特殊类别、身份、归因、排期和命名等只出复核意见。若策略要求替换地域、受众或设备限制，须有明确范围，并验证所有保留项。

自动计划仅支持 OUTCOME_SALES 下经确认的 WEBSITE 和 PURCHASE。缺少这两项时，广告组及广告的计划会跳过。使用私有快照前先检查别名、父子关系、排期和目标。声明字段为 unsupported 时不纳入变更。
