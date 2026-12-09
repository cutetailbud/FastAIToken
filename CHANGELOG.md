# Changelog

本文件记录所有值得注意的变更，格式遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/)，版本号遵循 [语义化版本](https://semver.org/lang/zh-CN/)。
All notable changes are documented here, following Keep a Changelog and Semantic Versioning.

## [Unreleased]

### Changed

- Gemini 分组倍率由 **0.3x 改为 0.8x**；`gemini-4-argon` 标价翻倍为 $4.00 / $20.00 / $0.20
- `deepseek-v4-pro` 改为平价 $6.30 / $18.90 / $6.30 / $0.21（对外价目未标峰谷即无峰谷），不再计入高峰 ×2，并补上同价快照 `deepseek-v4-pro-ga-260813`
- 「相当于官方价」区间两端改用与单行相同的格式（现为「约 5 折 – 105%」），因为 `minimax-m4` 标价为官方价的 105%
- DeepSeek 的官方价参照改为「与我方标价同一时段」：flash 行按标价所在的空闲时段取官方空闲价，`deepseek-v4-pro` 为平价故取官方标准价（即高峰价 ¥9.00 / ¥27.00 / ¥0.30，厂商把空闲价定义为高峰价的一半），两行均为 7 折
- 移除 `deepseek-v4-flash`：DeepSeek 已下线该模型，旧名请求由 V4.1-Flash-1017 承接并按 Flash 价计费，与 `deepseek-v4-1-flash-261017` 实为同一模型
- 所有折扣数值改为加粗：分组汇总、OpenAI / Claude 分组表、国模与视频各表的「相当于官方价」列
- 视频两张表新增「相当于官方价」列，并修正分组汇总：此前按 1 ÷ 汇率显示「约 1.50 折」是错的（视频厂商按人民币计价，1 元 = 1 美元额度，应与官方价直接对比），现为「约 5.5 折 – 原价」。31 行中 15 行有官方价可比：可灵 4 行与 HappyWan 2 行为原价、万相 5.5 / 6.5 折、MAGI-2 9.37 折、Seedance 按 token 6 行 9 折至原价；其余 16 行标「—」
- 新增 `OFFICIAL_VIDEO_SEC` / `OFFICIAL_VIDEO_TOK`（逐个核对厂商价格页，2026-12）。人民币计价的厂商直接相除；美元计价的上游（Sand AI $0.08/秒）先按汇率折算 —— 否则 MAGI-2 会被算成 625% 而不是 9.37 折
- `pricing.json` 视频模型新增 `vs_official`，`video` 分组新增 `vs_official_price_range`
- 「相当于官方价」在标价不低于官方价时显示「原价」（`minimax-m4`），高出一成以上仍显示真实百分比
- `pricing.json` 国模厂商字段修正：MiniMax / 阶跃 / 混元 此前会被一律标成 `tencent`
- 核对视频价目：按秒计费表补齐至 25 行（共 33 个模型），`Wan 3.0 Video` 价格修正为 $0.165 / $0.33 / $0.66（原记作 $0.30 / $0.60 / $1.30，接近 Prime 档）；按 token 计费的 6 个模型全部核对无误
- 核对国模对外价目：移除 `glm-5.1`（两档）与 `glm-5.2`（已不在对外价目内）；DeepSeek flash 主名改为 `deepseek-v4-1-flash-261017`，原 `deepseek-v4.1-flash` 降为同价别名
- 核对 OpenAI 官方价目：`gpt-6.1-sol` 的 >272K 输出标价修正为 $15.00（原误记为 $20.00）；`gpt-6.2-sol` 作为 `gpt-6.1-sol` 的同价模型列出，OpenAI 分组共 12 个模型
- 核对 Claude Max 官方价目：`claude-fable-5-1`、`claude-sonnet-5-5` 不再作为同价模型，各自独立成行（两者缓存读取标价为 $0.25、$0.10，与基础型号的 $1.00、$0.20 不同），Claude 分组共 15 个模型
- 汇率假设由 1 美元 ≈ 7.1 元改为 6.67 元，各分组「相当于官方价」随之调整（Claude Max 1.5x 约 2.25 折，OpenAI Pro 0.3x 约 0.45 折）
- 缓存写入说明改为通用规则：表中「缓存写入」为 5 分钟缓存，1 小时缓存写入为输入价 × 2 且全部模型适用，不再只列举两个模型
- `pricing.json` 的 `same_price` 展开为完整模型名（此前 `claude-opus-4-7 / 4-8 / 5` 被拆成 `4-8`、`5`）
- 国产模型按人民币计价，不再按汇率估算折扣：改为逐个模型用「标价 ÷ 厂商官方人民币价」计算「相当于官方价」（各表新增该列，分组汇总显示约 5–10 折）；`pricing.json` 中国模新增 `official_cny`、`vs_official`，`cn-models` 分组改用 `vs_official_price_range`
- 国产模型价格更新：新增 `hy4`；DeepSeek、GLM 5.3 / 5.3 Flash、Kimi K3、豆包补充缓存写入价；豆包 Seed 2.1 Pro 调整为 $5.40 / $27.00 / $1.08
- 示例（`examples/`、README、Wiki）默认模型由 `gpt-5.5` 改为 `gpt-6-astra`

### Added

- Gemini 新增 `gemini-4-carbon`、`gemini-4-hydrogen`、`gemini-4-neon`（共 5 个模型）
- 国模新增 `minimax-m4`、`step-5`、`glm-5.4`，以及通义千问表 `qwen3.8-flash` / `qwen3.8-max` / `qwen4-max`；官方人民币价逐个核对厂商价格页（MiniMax 5/20/0.3、阶跃 7/20/0.7、GLM-5.4 8/28/2、Qwen 0.8/2.7/0.1、12/36/1.5、10/30/未公布）
- 视频新增 HappyWan / HappyWan Prime、Kling 2.5 / 3.0 / 3.0 有声 / 4.0、MAGI-2、MH-Seedance 2.0 Mini / 2.0 Fast / 2.0 / 2.5 Flash / 2.5、MZ-Seedance 2.0 Mini / 2.0 Fast、Wan 3.0 Video Prime
- OpenAI 新增 `gpt-6.2-astra`：≤272K 标价输入 $8.00、输出 $40.00、缓存写入 $10.00、缓存读取 $0.40；>272K 为 $16.00 / $60.00 / $20.00 / $0.80
- Claude 新增 `claude-fable-5-2`：标价输入 $8.00、输出 $40.00、缓存写入 $10.00、缓存读取 $0.20
- 中英双语 GitHub Wiki：首页、快速开始、计费说明、模型与价格、pricing.json 说明、发票与企业合作、常见问题、参与贡献（由 `scripts/readme/wiki.py` 生成于 `wiki/`）
- `Wiki` 工作流：合并到 `master` 后自动将 `wiki/` 同步到 GitHub Wiki

## [1.0.0] - 2026-11-10

### Added

- 10 种语言的 README：简体中文、English、日本語、한국어、Русский、Қазақша、Tiếng Việt、ภาษาไทย、Bahasa Indonesia、Bahasa Melayu
- OpenAI、Claude、Gemini、DeepSeek、GLM、Kimi、豆包及视频模型价格表，含各分组相当于官方价的折扣
- 机器可读的价格数据 `pricing.json`
- Python / Node.js / curl 调用示例（`examples/`）
- README 生成脚本、单元测试与 CI（检查生成文件是否最新、价格是否等于标价 × 倍率）
- 社区文件：LICENSE、SECURITY、CONTRIBUTING、CODE_OF_CONDUCT、SUPPORT、Issue / PR 模板
- 面向 AI 的项目说明：`llms.txt`、`AGENTS.md`

[Unreleased]: https://github.com/cutetailbud/FastAIToken/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/cutetailbud/FastAIToken/releases/tag/v1.0.0
