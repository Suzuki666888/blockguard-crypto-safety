# 🛡️ BlockGuard — 加密货币交易安全与合规平台

<div align="center">

**在您发送资金之前，检查任何钱包地址。用 AI 驱动的风险引擎，守护每一笔链上交易。**

[English](#english) | 中文

[功能特性](#-功能特性) • [快速开始](#-快速开始) • [项目结构](#-项目结构) • [API 文档](#-api-接口) • [浏览器扩展](#-chrome-扩展)

</div>

---

## 📖 项目简介

**BlockGuard** 是一个面向**普通用户**的加密货币安全与合规平台，在您向某个地址转账的**关键时刻**提供实时风险检测与建议，从而降低钓鱼、诈骗、混币和制裁相关地址带来的资金损失。

### 要解决的问题

- 据行业数据，**2024 年加密货币诈骗造成用户损失约 56 亿美元**，多数受害者在转账前无法判断地址是否安全。
- 现有链上分析工具多为**企业级**产品，价格高、集成复杂，普通用户难以使用。
- 区块链数据庞杂，非技术用户难以自行分析交易对手风险。
- 缺少在**交易发生瞬间**的实时防护，往往事后才发现被骗。

**BlockGuard** 提供：**输入地址 → 数秒内获得 0–100 风险分与简明原因 → 据此决定是否继续转账**，并配套资金流可视化、证据包导出、合规报告与 Chrome 扩展，实现「交易前一刻」的防护。

---

## ✨ 功能特性

### 🔍 地址风险分析（Risk Scoring）

- **0–100 风险评分**：综合混币模式、黑名单关联、交易速度异常、地域风险、合约交互等多维因子。
- **可解释的风险因素**：展示具体风险类别（诈骗、钓鱼、被盗资金、混币器、制裁、高周转、跨链异常、新地址等）。
- **置信度与活动概览**：最近活动时间、交易笔数、总交易量等辅助判断。
- 支持 **以太坊地址** 与 **ENS 域名**（如 `vitalik.eth`）。

### 📊 资金流浏览器（Fund Flow Explorer）

- **多跳资金路径**：从根地址出发，可配置探索深度（1–5 跳）、最小交易金额。
- **交互式图可视化**：基于 NetworkX + Plotly 的节点-边图，展示地址间资金流向与金额。
- **混币与可疑模式识别**：在图中标注混币服务、高风险节点，辅助反洗钱与尽职调查。
- 适用于：付款前尽职调查、收到来路不明资金时的追溯、合规与调查支持。

### ⚠️ 风险检测（Risk Detection）

- 基于 **恶意地址库** 与 **风险引擎** 的实时检测。
- 与风险分析、资金流、证据包等功能打通，形成「检测 → 分析 → 取证」闭环。

### 📋 合规报告（Compliance Reports）

- **可疑活动报告（SAR）** 管理：创建、提交、状态跟踪（待处理 / 已提交 / 审核中 / 已关闭）。
- **审计日志**：记录合规相关操作，便于内审与监管检查。
- 与 **证据包** 结合，为监管报送与法律程序提供结构化数据与报告。

### 🔔 告警与监控（Alert Monitoring）

- 对关注地址进行持续监控与告警配置。
- 与 **Chrome 扩展** 的监控列表配合，在浏览器端也可收到风险提醒。

### 📁 案件管理（Case Management）

- 将地址、风险结果、资金流、证据包整合为「案件」维度管理。
- 支持案件状态、备注与时间线，便于调查与协作。

### 📚 案例研究（Case Studies）

- 基于真实（匿名化）案例：如 NFT 钓鱼、钱包入侵、混币洗钱等。
- 说明 BlockGuard 如何在各场景下帮助用户在转账前识别风险，兼具**用户教育**与**产品价值展示**。

### 📄 证据包（Evidence Package）

- **一键生成证据包**：包含交易数据、资金流图、时间线、风险评估与 LLM 生成的**自然语言摘要**。
- **多格式导出**：PDF 报告、ZIP 打包（含图表、CSV、摘要），适用于保险理赔、执法与合规留档。
- 使用 ReportLab 生成 PDF，Plotly + Kaleido 导出高清图，便于打印与归档。

### 👤 账户与配额（Account）

- 用户注册/登录、配额与用量管理（如每日地址检查次数）。
- 与 **API 与 Chrome 扩展** 共用同一套账户与配额逻辑，支持后续 Freemium（免费/Pro/企业）变现。

### 🌐 多语言

- 界面与文案支持 **英文（en）** 与 **中文（zh）**，通过 `utils/translations` 统一维护。

---

## 🖥️ 技术架构

| 层级       | 技术选型 |
|------------|----------|
| 前端 Web   | **Streamlit**（多页面：首页、风险评分、资金流、合规报告、告警、案件、案例研究、账户） |
| API 服务   | **Flask** + **Flask-CORS**（供 Chrome 扩展与第三方调用） |
| 区块链与数据 | **Web3 / RPC**、Etherscan 类数据、本地恶意地址库与交易缓存 |
| 风险与合规 | 自研 **RiskEngine**、**AddressRiskScorer**、**ComplianceTools**、恶意地址库查询 |
| 可视化     | **Plotly**、**NetworkX**（资金流图）、**Pandas** |
| 文档与证据 | **ReportLab**（PDF）、**LLM 摘要**（utils/llm_summary）、**Kaleido**（图导出） |
| 数据持久化 | **SQLAlchemy** + **PostgreSQL**（或兼容数据库），用户、SAR、审计、缓存等 |
| 依赖与环境 | **uv** / **pyproject.toml**，Python ≥ 3.11 |

---

## 📁 项目结构

```
.
├── app.py                  # Streamlit 主入口（首页、地址安全检查、多语言、导航）
├── api_server.py           # Flask API（/api/check-risk、监控列表、配额等）
├── pyproject.toml          # 项目依赖（streamlit, flask, plotly, pandas, reportlab, sqlalchemy 等）
├── uv.lock                 # 依赖锁文件
├── pages/                  # Streamlit 多页面
│   ├── 1_Risk_Scoring.py       # 风险评分
│   ├── 2_Fund_Flow_Explorer.py # 资金流浏览器
│   ├── 3_Risk_Detection.py     # 风险检测
│   ├── 4_Compliance_Reports.py # 合规报告（SAR）
│   ├── 5_Alert_Monitoring.py   # 告警监控
│   ├── 6_Case_Management.py    # 案件管理
│   ├── 7_Case_Studies.py       # 案例研究
│   └── 8_Account.py            # 账户与配额
├── utils/                  # 核心逻辑与工具
│   ├── address_risk_api.py     # 地址风险 API（0–100 分 + 原因）
│   ├── risk_engine.py          # 风险因子与综合评分引擎
│   ├── graph_generator.py      # 资金流图生成
│   ├── compliance_tools.py     # 合规与 SAR 工具
│   ├── evidence_package.py     # 证据包（PDF/ZIP + LLM 摘要）
│   ├── llm_summary.py          # LLM 摘要生成
│   ├── database.py             # 数据库初始化
│   ├── db_operations.py        # 通用 DB 操作（SAR、审计等）
│   ├── toc_db_operations.py    # ToC 相关 DB（用户、监控、缓存、恶意库）
│   ├── quota_manager.py        # 配额与限流
│   ├── auth_system.py          # 认证
│   ├── blockchain_rpc.py       # 链上 RPC
│   ├── malicious_data_import.py # 恶意地址数据导入
│   ├── translations.py         # 多语言文案
│   └── ...
├── chrome-extension/       # BlockGuard Chrome 扩展
│   ├── manifest.json
│   ├── popup.html / popup.js / popup.css
│   ├── background.js       # 调用 API、存储、通知
│   ├── content.js          # 页面内检测与警告 UI
│   ├── injected.js         # 拦截 Web3/钱包请求
│   └── README.md           # 扩展安装与使用说明
├── .streamlit/
│   └── config.toml         # Streamlit 配置
├── BLOCKGUARD_1PAGER.md    # 产品一页纸（问题、方案、功能、商业模式等）
└── DEMO_VIDEO_SCRIPT.md    # 演示视频脚本
```

---

## 🚀 快速开始

### 环境要求

- **Python** ≥ 3.11  
- 可选：**PostgreSQL**（若使用完整 DB 功能；也可先使用 SQLite 等适配）

### 1. 克隆与依赖

```bash
git clone https://github.com/YOUR_USERNAME/blockguard.git
cd blockguard
```

使用 **uv**（推荐）：

```bash
uv sync
```

或使用 pip：

```bash
pip install -e .
# 或根据 pyproject.toml 中的 dependencies 安装
pip install streamlit flask flask-cors plotly pandas networkx reportlab sqlalchemy kaleido
```

### 2. 配置环境（可选）

- 数据库：在 `utils/database.py` 或环境变量中配置连接串（若使用 PostgreSQL）。
- 恶意地址库 / 外部 API：在 `utils/address_risk_api.py`、`utils/toc_db_operations.py` 等处配置数据源与 API Key（如有）。
- LLM 摘要：在 `utils/llm_summary.py` 中配置 OpenAI 或兼容 API（用于证据包摘要）。

### 3. 启动 Web 应用

```bash
streamlit run app.py
```

浏览器访问默认地址（如 `http://localhost:8501`），即可使用首页地址检查、风险评分、资金流、合规报告等所有页面。

### 4. 启动 API 服务（供 Chrome 扩展使用）

```bash
python api_server.py
# 或：flask --app api_server run
```

默认通常为 `http://localhost:5000`。Chrome 扩展需与此 API 基地址一致（在扩展中配置）。

### 5. 安装 Chrome 扩展

1. 打开 Chrome → `chrome://extensions/`
2. 开启「开发者模式」
3. 「加载已解压的扩展程序」→ 选择项目内 `chrome-extension` 目录
4. 确保 API 服务已运行，扩展即可进行地址检查与监控列表等功能

详细说明见 [chrome-extension/README.md](chrome-extension/README.md)。

---

## 🔌 API 接口

API 由 `api_server.py` 提供，主要供 Chrome 扩展与第三方集成使用。

### POST `/api/check-risk`

检查地址风险分数与建议。

**请求体示例：**

```json
{
  "address": "0x742d35Cc6634C0532925a3b844Bc9e7595f0bEb0",
  "user_id": 0
}
```

**响应示例：**

```json
{
  "address": "0x742d35Cc...",
  "risk_score": 25,
  "risk_level": "low",
  "reasons": ["Low velocity", "No mixer history"],
  "recommendation": "This address appears safe based on our analysis."
}
```

- 未登录用户（如 `user_id: 0`）可能受 IP 或访客频率限制；注册用户受配额限制，具体见 `quota_manager` 与 API 实现。

其他端点可包括：监控列表的增删查、用户注册/登录、配额查询等，具体以 `api_server.py` 中路由为准。

---

## 🧩 Chrome 扩展

- **转账前拦截**：在 MetaMask 等钱包发起转账时，对收款地址调用 BlockGuard API，高风险时弹窗/内联警告。
- **手动检查**：在 popup 中输入地址或 ENS，查看风险分与建议。
- **监控列表**：将地址加入 watchlist，便于持续关注。
- **风险等级**：0–29 低风险、30–49 中风险、50–69 高风险、70–100 极高风险，与 Web 端一致。

安装与权限说明见 [chrome-extension/README.md](chrome-extension/README.md)。

---

## 📊 产品与商业概览

- **定位**：面向**普通用户**的链上交易前风险检查与合规辅助工具，与 Chainalysis/Elliptic 等企业级产品形成差异化。
- **商业模式**：Freemium（每日免费检查次数 + Pro/企业订阅）、证据包与 API 调用量等，详见 [BLOCKGUARD_1PAGER.md](BLOCKGUARD_1PAGER.md)。
- **路线图**：Product Hunt 发布、Chrome Web Store 上架、钱包/DeFi 合作、移动端等，可参考一页纸与项目规划文档。

---

## 🤝 贡献与开发

欢迎提交 Issue 与 Pull Request。开发时请：

- 保持与现有 `utils` 模块的接口一致（尤其是风险 API 与 DB 操作）。
- 新增页面放在 `pages/` 并遵循现有多语言与 session_state 约定。
- 扩展修改请同步更新 `chrome-extension/README.md` 与 `manifest.json` 版本说明。

---

## 📜 许可证

请以项目根目录下 `LICENSE` 文件为准。若未单独声明，可默认视为 MIT 或与仓库所有者约定一致。

---

## 📬 联系

- **产品与商业**：参见 [BLOCKGUARD_1PAGER.md](BLOCKGUARD_1PAGER.md) 中的联系与网站信息。
- **技术问题**：可通过 GitHub Issues 反馈。

---

<div align="center">

**用 BlockGuard，在发送前看清风险，守护每一笔链上交易。** 🛡️

*Made with ❤️ by BlockGuard Team*

</div>

---

## English

**BlockGuard** is a consumer-focused crypto safety platform. It provides **real-time risk scoring (0–100)** for any Ethereum address or ENS name before you send funds, plus **fund flow visualization**, **evidence packages** (PDF/ZIP with LLM summaries), **compliance reports (SAR)**, and a **Chrome extension** for point-of-transaction protection. The stack includes Streamlit (web UI), Flask (API), SQLAlchemy/PostgreSQL, Plotly/NetworkX (graphs), ReportLab (PDF), and a risk engine backed by malicious-address DB and transaction patterns. See above sections for features, project structure, quick start, API, and extension setup.
