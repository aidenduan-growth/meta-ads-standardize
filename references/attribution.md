# 归因与计数

网站购买模板建议新组使用 7 天点击、1 天浏览、1 天互动观看，采用标准归因及全部转化。根据目标及账户实际提供的选项调整。以当前接口返回的事件枚举为准，不自行把新版互动归因等同于旧事件。

| 字段 | 核验 |
| --- | --- |
| click_days、view_days、engaged_view_days | 分别从 attribution_spec 的 CLICK_THROUGH、VIEW_THROUGH、ENGAGED_VIDEO_VIEW 读取天数。未返回留作未知，只有确定禁用才记 0 |
| attribution_model | 核实 standard 或 incremental。可用性随账户和目标变化 |
| conversion_count | 核实 all 或 first。归因窗口内首次转化不能代表用户历史首购 |

已有窗口、归因模型和计数方式只报告差异。遇到不可变字段时保留原组，不自动重建。报表窗口对比与广告组优化设置分开处理。
