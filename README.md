# Meta Ads Standardize · v2.0

[01　连接与验收](https://github.com/aidenduan-growth/codex-meta-ads-connect)　→　**02　Campaign → Ad Set → Ad**

<div align="center">

**Codex Skill** · **Meta Ads** · **Python 3** · **Offline audit**

[三层审计](#三层审计)　·　[快速开始](#快速开始)　·　[设置清单](#设置清单)　·　[UTM](#utm)　·　[离线示例](#离线示例)　·　[English](#english)

</div>

## 三层审计

从预算归属到单条广告的追踪参数，按层级找出差异、缺失证据和需要人工判断的设置。在线操作前先通过 [Connect](https://github.com/aidenduan-growth/codex-meta-ads-connect) 核对账户与工具权限，离线示例只需要 Python 3。

| 层级 | 核查内容 | 详细规则 |
| --- | --- | --- |
| Campaign | 目标、预算归属及金额、出价、成本上限、ROAS、价值优化、实验、特殊类别 | [系列](references/campaign-settings.md) |
| Ad Set | 转化位置、像素、购买、年龄、性别、兴趣、相似受众、排除、地域、语言、设备、版位、排期 | [广告组](references/adset-settings.md) · [归因](references/attribution.md) |
| Ad | 身份、合作授权、格式、CTA、网站目的地、AI 增强及动态追踪 | [广告](references/ad-settings.md) · [UTM](references/utm-standards.md) |

**先试一次**　从仓库根目录运行下列命令。示例使用虚构记录，演示一个手动版位、一个自动选页和一个旧版追踪模板。预期得到 3 个候选变更，保留额外参数 `ref=demo`。

```bash
python3 scripts/review.py audit templates/demo.json
python3 scripts/review.py standardize templates/demo.json \
  --fields adset.automatic_placements,ad.website_optimization,ad.url_tags
```

### 五种工作模式

| 模式 | 用法与输出 |
| --- | --- |
| Audit | `audit snapshot.json` 逐字段区分符合、偏差、未知、不适用及受保护项 |
| Compare | `compare before.json --other after.json` 对比同代号对象，单列新增与缺失 |
| Standardize | `standardize before.json --fields ad.url_tags > plan.json` 只输出指定项变更计划 |
| Verify | `verify after.json --plan plan.json` 识别已生效、未改变及冲突项 |
| Rollback | `rollback current.json --plan plan.json` 核对当前值，列出可恢复候选项 |

以上用法均接在 `python3 scripts/review.py` 后。脚本不联网。实际写入或恢复需通过授权连接执行，不能直接向 API 提交计划文件。请在私有目录保存快照和计划。

[输入协议与示例](references/modes.md) · [完整配置模板](templates/default-settings.json) · [命名规范](references/naming-conventions.md)

复制模板并使用 `--policy my-settings.json` 指定团队偏好。缺少证据时报告未知。保留原有预算与归因，不会因为偏好不同自动重建广告组。

## 多市场广告设置同步

同一支视频投放到三个市场，广告团队通常希望每个市场用自己的语言和落地页，同时遵循同一套创意规则。复制广告或添加新素材后，哪些广告又打开了自动选页？哪几条会被自动扩图？哪些设置根本没有从接口返回？

**Meta Ads Standardize** 帮助投手在 Codex 里逐条回答这些问题。先列出差异，获得明确授权后只修改指定项，再从原广告读回实际生效的配置。适用于以网站购买为目标的 Meta 广告系列。

![创意设置比对结果示例](assets/creative-review.svg)

[![Meta Marketing API 开发文档与广告管理入口](assets/marketing-api-docs.jpg)](https://developers.facebook.com/documentation/ads-commerce/marketing-api)

<sub>图片来自 Meta for Developers。独立开发的 Codex 技能，与 Meta 无官方隶属关系。</sub>

> **第一次使用，建议从只读检查开始。** 无需连接广告账户，也可以直接运行[离线示例](#离线示例)，了解如何区分已符合、需修改和待核实的设置。

## 一次检查会得到什么

假设团队为同一产品投放了三条视频。下面是虚构的复盘示例。

| 广告 | 检查结果 | 建议动作 |
| --- | --- | --- |
| Video A · 英语 | 原始网址正确，但网站目的地优化已开启 | 关闭自动选页，保留网址与 UTM |
| Video B · 韩语 | 语音翻译已开启，图片动画与模板一致 | 跳过，避免重复提交 |
| Video C · 繁体中文 | 接口没有返回 Related media 选择数量 | 标为待核实，在广告管理工具中查看 |

三个市场可以共享创意规则，同时保留各自的国家、语言、素材、追踪参数和页面路径。也可以只检查本周新增的广告，避免重新提交历史素材。

## 快速开始

### 1. 安装到 Codex

在 macOS 或 Linux 终端执行以下命令。已有同名目录时，先检查本地版本，避免覆盖自己的修改。

```bash
mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills"
git clone https://github.com/aidenduan-growth/meta-ads-standardize.git \
  "${CODEX_HOME:-$HOME/.codex}/skills/meta-ads-standardize"
```

重新启动 Codex 后，在对话中输入 `$meta-ads-standardize`。查看真实广告需要已授权的 Meta Marketing API 或 MCP 连接。能否写入取决于连接提供的工具、账户权限和素材类型。

### 2. 先用 Connect 验收账户

首次使用请按 [Codex Meta Ads Connect 安装指南](https://github.com/aidenduan-growth/codex-meta-ads-connect#安装) 配置连接。已有可用连接时直接复验，无需重新登录。离线示例无需账户。

> 使用 $codex-meta-ads-connect 验证目标账户、广告系列、广告组、创意和报表的读取权限，只列出已验证范围与缺失权限。

只有确认目标账户和对象可读，才开始在线审计。写入另需管理权限、工具支持及用户明确授权。某个账户未通过时，单独报告原因，不影响其他已通过的账户。

### 3. 选择工作方式

**只读审计**

> 使用 $meta-ads-standardize 检查我指定的美国和加拿大网站购买系列。按广告组列出版位和语言差异，再逐条检查自动选页、翻译及图片增强。只给报告，不做修改。

**按市场同步**

> 使用 $meta-ads-standardize 同步指定系列的在投广告。加拿大组保留英语和法语，澳大利亚组保留英语。统一自动版位，关闭落地页截图和自动选页。其余设置不动，提交后逐条验证。

**只处理新增素材**

> 使用 $meta-ads-standardize 检查过去 7 天新建且正在投放的视频。仅为有旁白且支持翻译的素材开启语音翻译。跳过暂停和审核中的广告，列出未能确认的项目。

## 设置清单

这些是调用完整模板时的默认偏好。可以在指令中逐项覆盖，例如保留由母语团队录制的本地配音。

| 层级 | 默认处理 | 保留或单独核对 |
| --- | --- | --- |
| 广告系列 | 核对网站购买目标 | 日预算、出价策略、排期 |
| 广告组 | 启用 Advantage+ 受众与自动版位 | 市场边界、语言、像素、归因窗口、明确的设备限制 |
| 翻译 | 开启文案翻译及适用的语音翻译 | 无旁白素材跳过语音项，按市场覆盖 |
| 创意优化 | 开启文案优化、多图转视频 | 其他标准增强子项与 CV transformation 保持原配置 |
| 图片与视频 | 关闭背景生成、图片动画、扩图、亮度与对比度调整、视频裁剪、滤镜和扩展 | 原图、视频、封面及版位专属素材 |
| 网站目的地 | 关闭自动选页、落地页截图、网站附加链接和商品浏览 | 原始 URL、CTA，UTM 按下方规则处理 |
| 展示与关联 | 关闭多广告主广告、商品元数据自动化、隐藏价格 | Related media 独立核实，目标为零项选中 |

### 三个容易误判的细节

- **勾选多个平台和自动版位有区别。** 检查平台、具体版位及设备限制，避免单凭平台数量判断。
- **填写了首页 URL，仍需核对自动选页。** 分别读取原始链接与 `destination_spec.website.optimization.status`。
- **多广告主广告和关联素材是两个设置。** `contextual_multi_ads` 已关闭时，仍需独立确认 Related media。缺失字段保留为未知。

## UTM

网站引流广告使用广告层级的 **URL Parameters**，对应创意字段 `url_tags`。以下模板直接粘贴，不加问号。

```text
utm_source=facebook&utm_medium=paid_social&utm_campaign={{campaign.id}}&utm_term={{adset.id}}&utm_content={{ad.id}}
```

| 参数 | 用途 |
| --- | --- |
| `utm_source`、`utm_medium` | 固定为 `facebook`、`paid_social`，Instagram 也合并统计 |
| `utm_campaign` | 广告系列 ID |
| `utm_term` | 广告组 ID |
| `utm_content` | 广告 ID |

已授权新建的网站广告默认套用模板，含有网站落地页的 Partnership Ads。仅互动、增粉且不跳转网站的 Post Boost 跳过。现有广告先检查，只有明确要求同步 UTM 时才改动。保留其他追踪参数，避免与落地页已有参数重复。

> 使用 $meta-ads-standardize 只检查本次验收通过的网站广告，区分 UTM 缺失、值不符、重复、已符合和无法确认。仅输出差异，不发布。

离线输入用 `has_website` 标注是否跳转网站。明确未填写时传 `"url_tags": ""`。省略字段代表尚未取到。检查器单独输出 `utm.status`，不把未知当作缺失，也不回显额外追踪值。

### 常见追踪异常

| 检查器状态 | 示例 | 处理 |
| --- | --- | --- |
| `link_conflict` | 落地页已有相同追踪键 | 先核对链接与 URL Parameters |
| `invalid_format` | URL Parameters 误填成正文或整条网址 | 先核实原字段，避免把正文带进报表 |
| `mismatch` | 名称宏、静态 ID、重复键或缺少部分字段 | 查看 wrong、duplicates、missing 后按授权修正 |
| `missing` | 已读取的字段为空字符串 | 确认是网站广告后补齐 |
| `unknown` | 未读取字段或未标注目的地类型 | 补查，保留现有配置 |
| `not_applicable` | 明确无网站跳转 | 跳过 |
| `matched` | 五个目标键的值均一致 | 保留其他追踪参数 |

## 离线示例

[检查脚本](scripts/audit.py) 只依赖 Python 3 标准库。它从标准输入读取创意 JSON 数组，输出字段级差异，不联网、不写入广告账户。以下命令在仓库根目录运行。

```bash
python3 scripts/audit.py <<'JSON'
[
  {
    "alias": "demo-video",
    "has_website": true,
    "url_tags": "",
    "has_voice": true,
    "contextual_multi_ads": {"enroll_status": "OPT_IN"},
    "degrees_of_freedom_spec": {
      "creative_features_spec": {
        "translate_voiceover": {"enroll_status": "OPT_IN"},
        "image_animation": {"enroll_status": "OPT_IN"}
      }
    }
  }
]
JSON
```

这条虚构广告的语音翻译已开启，另有两项创意设置需要调整，并且缺少 UTM。

| 输出 | 示例结果 |
| --- | --- |
| `utm.status` | `missing`，网站广告未填写 URL Parameters |
| `matched` | 1 项符合，语音翻译无需修改 |
| `changes` | 2 项差异，多广告主广告和图片动画均建议从 `OPT_IN` 改为 `OPT_OUT` |
| `verify` | 列出未提供的字段和需要独立核对的关联素材 |

每条输入可添加 `alias` 作为本地代号。用 `has_voice: true` 标记有旁白的视频，`false` 跳过语音检查，省略时提示人工确认。这个兼容入口只检查创意。三层检查和变更计划请使用 [review.py](scripts/review.py)。

## 发布与回读

1. **确认范围**　按账户和系列 ID 定位，只处理投放期内符合条件的对象。单列暂停、处理和审核中的广告。
2. **记录原值**　在私有环境保存原创意绑定和必要配置。提交前检查是否有人同时编辑。
3. **验证样本**　每种素材先检查一条。需要替换创意时，先确认身份、原素材、文案、链接和追踪参数均可保留。无法无损处理的广告单独列出。
4. **核对结果**　从原广告重新读取绑定的创意。区分已提交、处理中、审核中和正常投放。写入超时时先查询实际状态，再决定是否重试。

> **数据安全**　请勿把令牌、真实广告导出、账户截图或回滚记录提交到公开仓库。提交 Issue 时请使用虚构代号和最小化示例。

## Agent Skills 兼容性

本仓库根目录就是一个 [Agent Skills 标准目录包](https://agentskills.io/specification)。该开放格式由 Anthropic 最初开发，现已被多种 Agent 采用。参见 [Agent Skills 官方介绍](https://agentskills.io/home)。

| 文件 | 用途 |
| --- | --- |
| [SKILL.md](SKILL.md) | 通用入口，包含 YAML 元数据和任务步骤 |
| [scripts/audit.py](scripts/audit.py) | 可选的 Python 3 本地工具 |
| [agents/openai.yaml](agents/openai.yaml) | Codex 界面配置，其他客户端可忽略 |

支持目录技能的客户端可按各自的安装方式导入整个 `meta-ads-standardize` 目录。若从 GitHub 下载源码 ZIP，请去掉解压目录名的 `-main` 后缀。Codex 的 `# Meta Ads Standardize

[01　连接与验收](https://github.com/aidenduan-growth/codex-meta-ads-connect)　→　**02　Campaign → Ad Set → Ad**

<div align="center">

**Codex Skill** · **Meta Ads** · **Python 3** · **Offline audit**

[三层审计](#三层审计)　·　[快速开始](#快速开始)　·　[设置清单](#设置清单)　·　[UTM](#utm)　·　[离线示例](#离线示例)　·　[English](#english)

</div>

## 三层审计

从预算归属到单条广告的追踪参数，按层级找出差异、缺失证据和需要人工判断的设置。在线操作前先通过 [Connect](https://github.com/aidenduan-growth/codex-meta-ads-connect) 核对账户与工具权限，离线示例只需要 Python 3。

| 层级 | 核查内容 | 详细规则 |
| --- | --- | --- |
| Campaign | 目标、预算归属及金额、出价、成本上限、ROAS、价值优化、实验、特殊类别 | [系列](references/campaign-settings.md) |
| Ad Set | 转化位置、像素、购买、年龄、性别、兴趣、相似受众、排除、地域、语言、设备、版位、排期 | [广告组](references/adset-settings.md) · [归因](references/attribution.md) |
| Ad | 身份、合作授权、格式、CTA、网站目的地、AI 增强及动态追踪 | [广告](references/ad-settings.md) · [UTM](references/utm-standards.md) |

**先试一次**　从仓库根目录运行下列命令。示例使用虚构记录，演示一个手动版位、一个自动选页和一个旧版追踪模板。预期得到 3 个候选变更，保留额外参数 `ref=demo`。

```bash
python3 scripts/review.py audit templates/demo.json
python3 scripts/review.py standardize templates/demo.json \
  --fields adset.automatic_placements,ad.website_optimization,ad.url_tags
```

### 五种工作模式

| 模式 | 用法与输出 |
| --- | --- |
| Audit | `audit snapshot.json` 逐字段区分符合、偏差、未知、不适用及受保护项 |
| Compare | `compare before.json --other after.json` 对比同代号对象，单列新增与缺失 |
| Standardize | `standardize before.json --fields ad.url_tags > plan.json` 只输出指定项变更计划 |
| Verify | `verify after.json --plan plan.json` 识别已生效、未改变及冲突项 |
| Rollback | `rollback current.json --plan plan.json` 核对当前值，列出可恢复候选项 |

以上用法均接在 `python3 scripts/review.py` 后。脚本不联网。实际写入或恢复需通过授权连接执行，不能直接向 API 提交计划文件。请在私有目录保存快照和计划。

[输入协议与示例](references/modes.md) · [完整配置模板](templates/default-settings.json) · [命名规范](references/naming-conventions.md)

复制模板并使用 `--policy my-settings.json` 指定团队偏好。缺少证据时报告未知。保留原有预算与归因，不会因为偏好不同自动重建广告组。

## 多市场广告设置同步

同一支视频投放到三个市场，广告团队通常希望每个市场用自己的语言和落地页，同时遵循同一套创意规则。复制广告或添加新素材后，哪些广告又打开了自动选页？哪几条会被自动扩图？哪些设置根本没有从接口返回？

**Meta Ads Standardize** 帮助投手在 Codex 里逐条回答这些问题。先列出差异，获得明确授权后只修改指定项，再从原广告读回实际生效的配置。适用于以网站购买为目标的 Meta 广告系列。

![创意设置比对结果示例](assets/creative-review.svg)

[![Meta Marketing API 开发文档与广告管理入口](assets/marketing-api-docs.jpg)](https://developers.facebook.com/documentation/ads-commerce/marketing-api)

<sub>图片来自 Meta for Developers。独立开发的 Codex 技能，与 Meta 无官方隶属关系。</sub>

> **第一次使用，建议从只读检查开始。** 无需连接广告账户，也可以直接运行[离线示例](#离线示例)，了解如何区分已符合、需修改和待核实的设置。

## 一次检查会得到什么

假设团队为同一产品投放了三条视频。下面是虚构的复盘示例。

| 广告 | 检查结果 | 建议动作 |
| --- | --- | --- |
| Video A · 英语 | 原始网址正确，但网站目的地优化已开启 | 关闭自动选页，保留网址与 UTM |
| Video B · 韩语 | 语音翻译已开启，图片动画与模板一致 | 跳过，避免重复提交 |
| Video C · 繁体中文 | 接口没有返回 Related media 选择数量 | 标为待核实，在广告管理工具中查看 |

三个市场可以共享创意规则，同时保留各自的国家、语言、素材、追踪参数和页面路径。也可以只检查本周新增的广告，避免重新提交历史素材。

## 快速开始

### 1. 安装到 Codex

在 macOS 或 Linux 终端执行以下命令。已有同名目录时，先检查本地版本，避免覆盖自己的修改。

```bash
mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills"
git clone https://github.com/aidenduan-growth/meta-ads-standardize.git \
  "${CODEX_HOME:-$HOME/.codex}/skills/meta-ads-standardize"
```

重新启动 Codex 后，在对话中输入 `$meta-ads-standardize`。查看真实广告需要已授权的 Meta Marketing API 或 MCP 连接。能否写入取决于连接提供的工具、账户权限和素材类型。

### 2. 先用 Connect 验收账户

首次使用请按 [Codex Meta Ads Connect 安装指南](https://github.com/aidenduan-growth/codex-meta-ads-connect#安装) 配置连接。已有可用连接时直接复验，无需重新登录。离线示例无需账户。

> 使用 $codex-meta-ads-connect 验证目标账户、广告系列、广告组、创意和报表的读取权限，只列出已验证范围与缺失权限。

只有确认目标账户和对象可读，才开始在线审计。写入另需管理权限、工具支持及用户明确授权。某个账户未通过时，单独报告原因，不影响其他已通过的账户。

### 3. 选择工作方式

**只读审计**

> 使用 $meta-ads-standardize 检查我指定的美国和加拿大网站购买系列。按广告组列出版位和语言差异，再逐条检查自动选页、翻译及图片增强。只给报告，不做修改。

**按市场同步**

> 使用 $meta-ads-standardize 同步指定系列的在投广告。加拿大组保留英语和法语，澳大利亚组保留英语。统一自动版位，关闭落地页截图和自动选页。其余设置不动，提交后逐条验证。

**只处理新增素材**

> 使用 $meta-ads-standardize 检查过去 7 天新建且正在投放的视频。仅为有旁白且支持翻译的素材开启语音翻译。跳过暂停和审核中的广告，列出未能确认的项目。

## 设置清单

这些是调用完整模板时的默认偏好。可以在指令中逐项覆盖，例如保留由母语团队录制的本地配音。

| 层级 | 默认处理 | 保留或单独核对 |
| --- | --- | --- |
| 广告系列 | 核对网站购买目标 | 日预算、出价策略、排期 |
| 广告组 | 启用 Advantage+ 受众与自动版位 | 市场边界、语言、像素、归因窗口、明确的设备限制 |
| 翻译 | 开启文案翻译及适用的语音翻译 | 无旁白素材跳过语音项，按市场覆盖 |
| 创意优化 | 开启文案优化、多图转视频 | 其他标准增强子项与 CV transformation 保持原配置 |
| 图片与视频 | 关闭背景生成、图片动画、扩图、亮度与对比度调整、视频裁剪、滤镜和扩展 | 原图、视频、封面及版位专属素材 |
| 网站目的地 | 关闭自动选页、落地页截图、网站附加链接和商品浏览 | 原始 URL、CTA，UTM 按下方规则处理 |
| 展示与关联 | 关闭多广告主广告、商品元数据自动化、隐藏价格 | Related media 独立核实，目标为零项选中 |

### 三个容易误判的细节

- **勾选多个平台和自动版位有区别。** 检查平台、具体版位及设备限制，避免单凭平台数量判断。
- **填写了首页 URL，仍需核对自动选页。** 分别读取原始链接与 `destination_spec.website.optimization.status`。
- **多广告主广告和关联素材是两个设置。** `contextual_multi_ads` 已关闭时，仍需独立确认 Related media。缺失字段保留为未知。

## UTM

网站引流广告使用广告层级的 **URL Parameters**，对应创意字段 `url_tags`。以下模板直接粘贴，不加问号。

```text
utm_source=facebook&utm_medium=paid_social&utm_campaign={{campaign.id}}&utm_term={{adset.id}}&utm_content={{ad.id}}
```

| 参数 | 用途 |
| --- | --- |
| `utm_source`、`utm_medium` | 固定为 `facebook`、`paid_social`，Instagram 也合并统计 |
| `utm_campaign` | 广告系列 ID |
| `utm_term` | 广告组 ID |
| `utm_content` | 广告 ID |

已授权新建的网站广告默认套用模板，含有网站落地页的 Partnership Ads。仅互动、增粉且不跳转网站的 Post Boost 跳过。现有广告先检查，只有明确要求同步 UTM 时才改动。保留其他追踪参数，避免与落地页已有参数重复。

> 使用 $meta-ads-standardize 只检查本次验收通过的网站广告，区分 UTM 缺失、值不符、重复、已符合和无法确认。仅输出差异，不发布。

离线输入用 `has_website` 标注是否跳转网站。明确未填写时传 `"url_tags": ""`。省略字段代表尚未取到。检查器单独输出 `utm.status`，不把未知当作缺失，也不回显额外追踪值。

## 离线示例

[检查脚本](scripts/audit.py) 只依赖 Python 3 标准库。它从标准输入读取创意 JSON 数组，输出字段级差异，不联网、不写入广告账户。以下命令在仓库根目录运行。

```bash
python3 scripts/audit.py <<'JSON'
[
  {
    "alias": "demo-video",
    "has_website": true,
    "url_tags": "",
    "has_voice": true,
    "contextual_multi_ads": {"enroll_status": "OPT_IN"},
    "degrees_of_freedom_spec": {
      "creative_features_spec": {
        "translate_voiceover": {"enroll_status": "OPT_IN"},
        "image_animation": {"enroll_status": "OPT_IN"}
      }
    }
  }
]
JSON
```

这条虚构广告的语音翻译已开启，另有两项创意设置需要调整，并且缺少 UTM。

| 输出 | 示例结果 |
| --- | --- |
| `utm.status` | `missing`，网站广告未填写 URL Parameters |
| `matched` | 1 项符合，语音翻译无需修改 |
| `changes` | 2 项差异，多广告主广告和图片动画均建议从 `OPT_IN` 改为 `OPT_OUT` |
| `verify` | 列出未提供的字段和需要独立核对的关联素材 |

每条输入可添加 `alias` 作为本地代号。用 `has_voice: true` 标记有旁白的视频，`false` 跳过语音检查，省略时提示人工确认。这个兼容入口只检查创意。三层检查和变更计划请使用 [review.py](scripts/review.py)。

## 发布与回读

1. **确认范围**　按账户和系列 ID 定位，只处理投放期内符合条件的对象。单列暂停、处理和审核中的广告。
2. **记录原值**　在私有环境保存原创意绑定和必要配置。提交前检查是否有人同时编辑。
3. **验证样本**　每种素材先检查一条。需要替换创意时，先确认身份、原素材、文案、链接和追踪参数均可保留。无法无损处理的广告单独列出。
4. **核对结果**　从原广告重新读取绑定的创意。区分已提交、处理中、审核中和正常投放。写入超时时先查询实际状态，再决定是否重试。

> **数据安全**　请勿把令牌、真实广告导出、账户截图或回滚记录提交到公开仓库。提交 Issue 时请使用虚构代号和最小化示例。

 调用语法和 CLI 命令仅适用于 Codex。其他 Agent 使用自己的技能入口、MCP 配置与 OAuth 回调。格式兼容不代表已取得广告账户权限。

## English

**Meta Ads Standardize** is a Codex skill for teams managing website purchase campaigns across markets. Compare creative settings against a shared policy while preserving local targeting, copy, media, destination URLs and tracking parameters.

Start with a read-only audit. With an authorized Meta connection, Codex can apply scoped changes and verify the resulting creative bindings. Version 2 audits campaigns, ad sets and ads offline. Compare snapshots, prepare scoped changes, verify the results and flag rollback conflicts. Live edits require a separately authorized connection.

[Skill instructions](SKILL.md) · [Offline checker](scripts/audit.py) · [Codex interface](agents/openai.yaml)
