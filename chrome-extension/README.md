# BlockGuard Chrome Extension

## 功能特性

### ✅ 已实现
- **转账拦截监控** - 自动检测MetaMask等钱包的转账操作
- **实时风险评分** - 基于多维度数据分析地址风险（0-100分）
- **弹窗风险警告** - 高风险转账时显示全屏警告
- **内联风险提示** - 在输入框旁显示风险提醒
- **ENS域名支持** - 支持vitalik.eth等域名查询
- **监控列表** - 添加地址到watchlist进行持续监控
- **浏览器通知** - 高风险地址触发系统通知

### 🎯 核心能力
1. **Web3调用拦截** - 拦截ethereum.request和web3.eth调用
2. **多钱包支持** - MetaMask, Uniswap, OpenSea等
3. **风险数据库** - 集成恶意地址数据库
4. **区块链分析** - 交易模式和资金流向分析

## 安装方法

### 1. 开发模式安装

1. 打开Chrome浏览器
2. 访问 `chrome://extensions/`
3. 启用右上角的"开发者模式"
4. 点击"加载已解压的扩展程序"
5. 选择 `chrome-extension` 文件夹

### 2. 配置API连接

确保BlockGuard后端服务运行在 `http://localhost:5000`

```bash
# 在项目根目录运行
streamlit run app.py --server.port 5000
```

## 使用指南

### 基础使用
1. **手动检查地址**
   - 点击扩展图标打开popup
   - 输入以太坊地址或ENS域名
   - 点击"检查风险"查看评分

2. **自动拦截转账**
   - 打开MetaMask发起转账
   - BlockGuard自动检测收款地址
   - 高风险地址弹出警告窗口

3. **添加监控**
   - 检查地址后点击"添加到监控"
   - 扩展会定期检查监控地址风险

### 风险等级说明

| 分数 | 等级 | 说明 | 建议 |
|------|------|------|------|
| 0-29 | ✅ 低风险 | 无明显风险标记 | 相对安全，保持警惕 |
| 30-49 | ⚡ 中等风险 | 发现可疑迹象 | 仔细核实，小额测试 |
| 50-69 | ⚠️ 高风险 | 多个风险因素 | 极度谨慎，建议暂停 |
| 70-100 | ⛔ 极高风险 | 已知恶意地址 | 立即停止转账 |

## 技术架构

### 文件结构
```
chrome-extension/
├── manifest.json          # 扩展配置文件
├── popup.html            # 弹窗界面
├── popup.js              # 弹窗逻辑
├── popup.css             # 弹窗样式
├── background.js         # 后台服务worker
├── content.js            # 内容脚本
├── injected.js           # 页面注入脚本
└── icons/                # 图标文件
```

### 工作流程
1. **injected.js** - 注入到页面，拦截Web3调用
2. **content.js** - 检测交易，显示警告UI
3. **background.js** - 调用风险API，管理存储
4. **popup.js** - 用户主动查询界面

## API端点

### POST /api/check-risk
```json
{
  "address": "0x1234...5678"
}
```

响应：
```json
{
  "address": "0x1234...5678",
  "risk_score": 85,
  "risk_level": "critical",
  "reasons": [
    "Known scam address",
    "Phishing attack address",
    "Multiple fraud reports"
  ],
  "recommendation": "STOP immediately. Contact security team."
}
```

## 权限说明

- **activeTab** - 访问当前标签页（检测钱包UI）
- **storage** - 本地存储（监控列表、统计数据）
- **notifications** - 浏览器通知（风险警报）

## 开发调试

### 查看日志
1. 打开扩展管理页面
2. 点击"service worker"查看background日志
3. 在网页按F12查看content script日志

### 测试地址
```
高风险: 0x1234567890123456789012345678901234567890
中风险: 0xabcdef1234567890abcdef1234567890abcdef12
低风险: 0x0000000000000000000000000000000000000001
ENS域名: vitalik.eth
```

## 发布准备

### Chrome Web Store发布清单
- [ ] 创建真实图标（16x16, 48x48, 128x128）
- [ ] 准备宣传图（1280x800, 640x400）
- [ ] 编写详细说明
- [ ] 准备隐私政策
- [ ] 完成安全审查
- [ ] 设置更新服务器

## 后续优化

1. **数据优化**
   - 本地缓存风险数据
   - 离线模式支持
   
2. **功能增强**
   - 支持更多钱包（Coinbase Wallet, Trust Wallet）
   - 批量地址检查
   - 导出风险报告

3. **用户体验**
   - 自定义风险阈值
   - 深色模式
   - 多语言支持（English, 日本語）

## License

MIT License - See LICENSE file for details
