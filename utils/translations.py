"""
Translation utilities for BlockGuard blockchain risk monitoring application.
Provides bilingual support for English and Chinese text.
"""

# Translation dictionary mapping keys to English and Chinese text
TRANSLATIONS = {
    # Main application
    "main_title": {
        "en": "🛡️ BlockGuard - Blockchain Risk Monitoring Platform",
        "zh": "🛡️ 区块卫士 - 区块链风险监控平台"
    },
    "main_subtitle": {
        "en": "Real-time blockchain risk monitoring and anomaly detection for crypto exchanges and institutional investors",
        "zh": "为加密交易所和机构投资者提供实时区块链风险监控和异常检测"
    },
    
    # Dashboard metrics
    "active_addresses": {
        "en": "Active Addresses",
        "zh": "活跃地址"
    },
    "high_risk_alerts": {
        "en": "High Risk Alerts",
        "zh": "高风险警报"
    },
    "blocked_transactions": {
        "en": "Blocked Transactions", 
        "zh": "已阻止交易"
    },
    "compliance_cases": {
        "en": "Compliance Cases",
        "zh": "合规案例"
    },
    
    # Real-time monitoring
    "realtime_monitoring": {
        "en": "Real-time Risk Monitoring Dashboard",
        "zh": "实时风险监控仪表板"
    },
    "risk_distribution": {
        "en": "Risk Level Distribution",
        "zh": "风险等级分布"
    },
    "chain_distribution": {
        "en": "Blockchain Distribution",
        "zh": "区块链分布"
    },
    "address_count": {
        "en": "Address Count",
        "zh": "地址数量"
    },
    "blockchain": {
        "en": "Blockchain",
        "zh": "区块链"
    },
    "recent_high_risk": {
        "en": "Recent High-Risk Addresses",
        "zh": "最近高风险地址"
    },
    "address": {
        "en": "Address",
        "zh": "地址"
    },
    "risk_score": {
        "en": "Risk Score",
        "zh": "风险评分"
    },
    "timestamp": {
        "en": "Timestamp",
        "zh": "时间戳"
    },
    "volume": {
        "en": "Volume",
        "zh": "交易量"
    },
    "no_high_risk": {
        "en": "No high-risk addresses detected in the current time window.",
        "zh": "当前时间窗口内未检测到高风险地址。"
    },
    "realtime_alerts": {
        "en": "Real-time Security Alerts",
        "zh": "实时安全警报"
    },
    "system_status": {
        "en": "System Status",
        "zh": "系统状态"
    },
    "system_uptime": {
        "en": "System Uptime",
        "zh": "系统运行时间"
    },
    "avg_response_time": {
        "en": "Avg Response Time",
        "zh": "平均响应时间"
    },
    "data_processed": {
        "en": "Data Processed (24h)",
        "zh": "数据处理量(24小时)"
    },
    "footer_text": {
        "en": "BlockGuard © 2024 - Professional Blockchain Risk Monitoring Solution",
        "zh": "区块卫士 © 2024 - 专业区块链风险监控解决方案"
    },
    
    # Risk levels
    "high_risk": {
        "en": "High Risk",
        "zh": "高风险"
    },
    "medium_risk": {
        "en": "Medium Risk", 
        "zh": "中风险"
    },
    "low_risk": {
        "en": "Low Risk",
        "zh": "低风险"
    },
    
    # Risk scoring page
    "risk_scoring_title": {
        "en": "⚠️ Address Risk Scoring & Analysis",
        "zh": "⚠️ 地址风险评分与分析"
    },
    "risk_scoring_subtitle": {
        "en": "Comprehensive blockchain address risk assessment with explainable AI",
        "zh": "基于可解释AI的综合区块链地址风险评估"
    },
    "enter_address": {
        "en": "Enter blockchain address to analyze",
        "zh": "输入要分析的区块链地址"
    },
    "address_help": {
        "en": "Enter a valid blockchain address (Ethereum, BSC, etc.)",
        "zh": "输入有效的区块链地址（以太坊、BSC等）"
    },
    "analyze": {
        "en": "Analyze",
        "zh": "分析"
    },
    "risk_assessment": {
        "en": "Risk Assessment Results",
        "zh": "风险评估结果"
    },
    "confidence": {
        "en": "Confidence",
        "zh": "置信度"
    },
    "last_activity": {
        "en": "Last Activity",
        "zh": "最后活动"
    },
    "transaction_count": {
        "en": "Transaction Count",
        "zh": "交易数量"
    },
    "total_volume": {
        "en": "Total Volume",
        "zh": "总交易量"
    },
    "risk_factors": {
        "en": "Risk Factors",
        "zh": "风险因素"
    },
    "detailed_analysis": {
        "en": "Detailed Risk Analysis",
        "zh": "详细风险分析"
    },
    
    # Risk factors
    "mixing_pattern": {
        "en": "Mixing Pattern",
        "zh": "混币模式"
    },
    "blacklist_connection": {
        "en": "Blacklist Connection",
        "zh": "黑名单关联"
    },
    "velocity_anomaly": {
        "en": "Velocity Anomaly", 
        "zh": "速度异常"
    },
    "geographic_risk": {
        "en": "Geographic Risk",
        "zh": "地理风险"
    },
    "mixing_evidence": {
        "en": "Multiple rapid transfers detected across known mixing services",
        "zh": "检测到通过已知混币服务的多次快速转账"
    },
    "blacklist_evidence": {
        "en": "Address linked to sanctioned entities within 2 hops",
        "zh": "地址在2跳内关联到制裁实体"
    },
    "velocity_evidence": {
        "en": "Transaction velocity 340% above normal patterns",
        "zh": "交易速度比正常模式高340%"
    },
    "geographic_evidence": {
        "en": "Activity detected from high-risk jurisdictions",
        "zh": "检测到来自高风险司法管辖区的活动"
    },
    "high": {
        "en": "High",
        "zh": "高"
    },
    "medium": {
        "en": "Medium",
        "zh": "中"
    },
    "low": {
        "en": "Low",
        "zh": "低"
    },
    "transaction_patterns": {
        "en": "Transaction Pattern Analysis",
        "zh": "交易模式分析"
    },
    "daily_volume": {
        "en": "Daily Transaction Volume",
        "zh": "日交易量"
    },
    "volume_usd": {
        "en": "Volume (USD)",
        "zh": "交易量(美元)"
    },
    "date": {
        "en": "Date",
        "zh": "日期"
    },
    "daily_risk_trend": {
        "en": "Daily Risk Score Trend",
        "zh": "日风险评分趋势"
    },
    "high_risk_threshold": {
        "en": "High Risk Threshold",
        "zh": "高风险阈值"
    },
    "medium_risk_threshold": {
        "en": "Medium Risk Threshold", 
        "zh": "中风险阈值"
    },
    "recommended_actions": {
        "en": "Recommended Compliance Actions",
        "zh": "推荐合规行动"
    },
    "high_risk_action": {
        "en": "🔴 HIGH RISK DETECTED - Immediate action required",
        "zh": "🔴 检测到高风险 - 需要立即行动"
    },
    "medium_risk_action": {
        "en": "🟡 MEDIUM RISK - Enhanced monitoring recommended",
        "zh": "🟡 中等风险 - 建议加强监控"
    },
    "low_risk_action": {
        "en": "🟢 LOW RISK - Standard processing allowed",
        "zh": "🟢 低风险 - 允许标准处理"
    },
    "freeze_recommendation": {
        "en": "Consider freezing account pending investigation",
        "zh": "考虑冻结账户等待调查"
    },
    "investigation_recommendation": {
        "en": "Initiate comprehensive investigation",
        "zh": "启动全面调查"
    },
    "sar_recommendation": {
        "en": "File Suspicious Activity Report (SAR)",
        "zh": "提交可疑活动报告(SAR)"
    },
    "enhanced_monitoring": {
        "en": "Apply enhanced transaction monitoring",
        "zh": "应用加强交易监控"
    },
    "additional_verification": {
        "en": "Request additional customer verification",
        "zh": "要求额外的客户验证"
    },
    "normal_processing": {
        "en": "Proceed with normal transaction processing",
        "zh": "继续正常交易处理"
    },
    "batch_analysis": {
        "en": "Batch Address Analysis",
        "zh": "批量地址分析"
    },
    "upload_addresses": {
        "en": "Upload address list (CSV or TXT)",
        "zh": "上传地址列表(CSV或TXT)"
    },
    "upload_help": {
        "en": "Upload a file containing blockchain addresses, one per line",
        "zh": "上传包含区块链地址的文件，每行一个地址"
    },
    "analyze_batch": {
        "en": "Analyze Batch",
        "zh": "批量分析"
    },
    "processing": {
        "en": "Processing",
        "zh": "处理中"
    },
    "analysis_complete": {
        "en": "Analysis Complete",
        "zh": "分析完成"
    },
    "high_risk_addresses": {
        "en": "High Risk Addresses",
        "zh": "高风险地址"
    },
    "medium_risk_addresses": {
        "en": "Medium Risk Addresses",
        "zh": "中风险地址"
    },
    "low_risk_addresses": {
        "en": "Low Risk Addresses",
        "zh": "低风险地址"
    },
    
    # Fund flow explorer
    "fund_flow_title": {
        "en": "🔍 Fund Flow Explorer",
        "zh": "🔍 资金流向浏览器"
    },
    "fund_flow_subtitle": {
        "en": "Interactive blockchain transaction graph analysis and fund tracing",
        "zh": "交互式区块链交易图分析和资金追踪"
    },
    "graph_controls": {
        "en": "Graph Analysis Controls",
        "zh": "图分析控制"
    },
    "root_address": {
        "en": "Root Address",
        "zh": "根地址"
    },
    "root_address_help": {
        "en": "Starting address for fund flow analysis",
        "zh": "资金流向分析的起始地址"
    },
    "exploration_depth": {
        "en": "Exploration Depth",
        "zh": "探索深度"
    },
    "depth_help": {
        "en": "Number of transaction hops to analyze",
        "zh": "要分析的交易跳数"
    },
    "min_transaction_amount": {
        "en": "Min Transaction Amount ($)",
        "zh": "最小交易金额($)"
    },
    "min_amount_help": {
        "en": "Filter transactions below this amount",
        "zh": "过滤低于此金额的交易"
    },
    "time_window": {
        "en": "Time Window",
        "zh": "时间窗口"
    },
    "days": {
        "en": "days",
        "zh": "天"
    },
    "analysis_type": {
        "en": "Analysis Type",
        "zh": "分析类型"
    },
    "forward_trace": {
        "en": "Forward Trace",
        "zh": "正向追踪"
    },
    "backward_trace": {
        "en": "Backward Trace",
        "zh": "反向追踪"
    },
    "bidirectional": {
        "en": "Bidirectional",
        "zh": "双向"
    },
    "generate_graph": {
        "en": "Generate Graph",
        "zh": "生成图表"
    },
    "generating_graph": {
        "en": "Generating fund flow graph...",
        "zh": "生成资金流图中..."
    },
    "total_addresses": {
        "en": "Total Addresses",
        "zh": "总地址数"
    },
    "total_transactions": {
        "en": "Total Transactions",
        "zh": "总交易数"
    },
    "high_risk_nodes": {
        "en": "High Risk Nodes",
        "zh": "高风险节点"
    },
    "fund_flow_visualization": {
        "en": "Fund Flow Visualization",
        "zh": "资金流向可视化"
    },
    "interactive_fund_flow": {
        "en": "Interactive Fund Flow Graph",
        "zh": "交互式资金流图"
    },
    "graph_description": {
        "en": "Hover over nodes and edges for detailed information. Red nodes indicate high risk.",
        "zh": "悬停在节点和边缘上查看详细信息。红色节点表示高风险。"
    },
    "transaction_details": {
        "en": "Transaction Details",
        "zh": "交易详情"
    },
    "filter_by_risk": {
        "en": "Filter by Risk",
        "zh": "按风险筛选"
    },
    "filter_all": {
        "en": "All",
        "zh": "全部"
    },
    "filter_high": {
        "en": "High Risk Only",
        "zh": "仅高风险"
    },
    "filter_medium": {
        "en": "Medium Risk Only",
        "zh": "仅中风险"
    },
    "filter_low": {
        "en": "Low Risk Only",
        "zh": "仅低风险"
    },
    "filter_by_chain": {
        "en": "Filter by Chain",
        "zh": "按链筛选"
    },
    "min_amount_filter": {
        "en": "Minimum Amount Filter",
        "zh": "最小金额过滤器"
    },
    "risk_analysis_summary": {
        "en": "Risk Analysis Summary",
        "zh": "风险分析摘要"
    },
    "transaction_risk_distribution": {
        "en": "Transaction Risk Distribution",
        "zh": "交易风险分布"
    },
    "volume_by_risk_level": {
        "en": "Volume by Risk Level",
        "zh": "按风险等级的交易量"
    },
    "risk_level": {
        "en": "Risk Level",
        "zh": "风险等级"
    },
    "path_analysis": {
        "en": "Suspicious Path Analysis",
        "zh": "可疑路径分析"
    },
    "no_suspicious_paths": {
        "en": "No suspicious paths detected in current analysis",
        "zh": "当前分析中未检测到可疑路径"
    },
    "three_step_path_analysis": {
        "en": "3-Step Fund Flow Path Analysis",
        "zh": "3步资金流路径分析"
    },
    "no_three_step_paths": {
        "en": "No 3-step paths detected in current graph",
        "zh": "当前图中未检测到3步路径"
    },
    "export_format": {
        "en": "Export Format",
        "zh": "导出格式"
    },
    "download_html": {
        "en": "Download Interactive HTML",
        "zh": "下载交互式HTML"
    },
    "evidence_package_title": {
        "en": "📦 Evidence Package Generation",
        "zh": "📦 证据包生成"
    },
    "evidence_package_description": {
        "en": "Generate a comprehensive evidence package including transaction data, graphs, and timeline for appeals or compliance reporting.",
        "zh": "生成包含交易数据、图表和时间线的综合证据包，用于申诉或合规报告。"
    },
    "generate_evidence_package": {
        "en": "Generate Evidence Package",
        "zh": "生成证据包"
    },
    "download_evidence_package": {
        "en": "Download Evidence Package (ZIP)",
        "zh": "下载证据包(ZIP)"
    },
    "evidence_package_ready": {
        "en": "✅ Evidence package generated successfully! Click the download button above.",
        "zh": "✅ 证据包生成成功！点击上方下载按钮。"
    },
    "high_volume_detected": {
        "en": "High transaction volume detected",
        "zh": "检测到高交易量"
    },
    "high_risk_nodes_detected": {
        "en": "High-risk nodes detected in transaction path",
        "zh": "交易路径中检测到高风险节点"
    },
    "suspicious_patterns": {
        "en": "Suspicious transaction patterns identified",
        "zh": "识别到可疑交易模式"
    },
    "normal_activity": {
        "en": "Normal transaction activity",
        "zh": "正常交易活动"
    },
    "predefined_scenarios": {
        "en": "Pre-defined Analysis Scenarios",
        "zh": "预定义分析场景"
    },
    "money_laundering_scenario": {
        "en": "Money Laundering Pattern",
        "zh": "洗钱模式"
    },
    "flash_loan_scenario": {
        "en": "Flash Loan Attack",
        "zh": "闪电贷攻击"
    },
    "cross_chain_scenario": {
        "en": "Cross-chain Anomaly",
        "zh": "跨链异常"
    },
    "money_laundering_description": {
        "en": "Analyzing typical money laundering patterns including placement, layering, and integration phases.",
        "zh": "分析典型洗钱模式，包括放置、分层和整合阶段。"
    },
    "flash_loan_description": {
        "en": "Detecting flash loan attack patterns with rapid borrowing and manipulation schemes.",
        "zh": "检测闪电贷攻击模式，包括快速借贷和操纵方案。"
    },
    "cross_chain_description": {
        "en": "Identifying suspicious cross-chain bridge activities and fund movements.",
        "zh": "识别可疑的跨链桥活动和资金流动。"
    },
    
    # Risk detection engine
    "risk_detection_title": {
        "en": "🔍 Risk Detection Engine",
        "zh": "🔍 风险检测引擎"
    },
    "risk_detection_subtitle": {
        "en": "Advanced ML-powered detection of money laundering, flash loan attacks, and cross-chain anomalies",
        "zh": "基于先进机器学习的洗钱、闪电贷攻击和跨链异常检测"
    },
    "detection_engine_status": {
        "en": "Detection Engine Status",
        "zh": "检测引擎状态"
    },
    "active_rules": {
        "en": "Active Rules",
        "zh": "活跃规则"
    },
    "ml_models_active": {
        "en": "ML Models Active",
        "zh": "活跃ML模型"
    },
    "detection_accuracy": {
        "en": "Detection Accuracy",
        "zh": "检测准确率"
    },
    "false_positive_rate": {
        "en": "False Positive Rate",
        "zh": "误报率"
    },
    "detection_scenarios": {
        "en": "Detection Scenarios",
        "zh": "检测场景"
    },
    "select_scenario": {
        "en": "Select Detection Scenario",
        "zh": "选择检测场景"
    },
    "run_detection": {
        "en": "Run Detection",
        "zh": "运行检测"
    },
    "money_laundering": {
        "en": "Money Laundering",
        "zh": "洗钱"
    },
    "flash_loan_attack": {
        "en": "Flash Loan Attack",
        "zh": "闪电贷攻击"
    },
    "cross_chain_anomaly": {
        "en": "Cross-chain Anomaly",
        "zh": "跨链异常"
    },
    "tornado_cash": {
        "en": "Tornado Cash Usage",
        "zh": "龙卷风现金使用"
    },
    "mixer_usage": {
        "en": "Mixer Usage",
        "zh": "混币器使用"
    },
    "rug_pull": {
        "en": "Rug Pull",
        "zh": "跑路"
    },
    "money_laundering_detection": {
        "en": "Money Laundering Pattern Detection",
        "zh": "洗钱模式检测"
    },
    "placement_phase": {
        "en": "Placement Phase",
        "zh": "放置阶段"
    },
    "layering_phase": {
        "en": "Layering Phase",
        "zh": "分层阶段"
    },
    "integration_phase": {
        "en": "Integration Phase",
        "zh": "整合阶段"
    },
    "large_cash_deposit": {
        "en": "Large cash deposit detected",
        "zh": "检测到大额现金存款"
    },
    "structured_transactions": {
        "en": "Structured transactions to avoid reporting",
        "zh": "结构化交易以避免报告"
    },
    "rapid_transfers": {
        "en": "Rapid transfers through multiple addresses",
        "zh": "通过多个地址快速转账"
    },
    "mixer_interaction": {
        "en": "Interaction with mixing services",
        "zh": "与混币服务交互"
    },
    "cross_chain_bridge": {
        "en": "Cross-chain bridge usage",
        "zh": "跨链桥使用"
    },
    "defi_interaction": {
        "en": "DeFi protocol interaction",
        "zh": "DeFi协议交互"
    },
    "legitimate_exchange": {
        "en": "Legitimate exchange deposit",
        "zh": "合法交易所存款"
    },
    "step": {
        "en": "Step",
        "zh": "步骤"
    },
    "involved_addresses": {
        "en": "Involved Addresses",
        "zh": "涉及地址"
    },
    "amount_processed": {
        "en": "Amount Processed",
        "zh": "处理金额"
    },
    "confidence_level": {
        "en": "Confidence Level",
        "zh": "置信度"
    },
    "money_laundering_detected": {
        "en": "🚨 MONEY LAUNDERING PATTERN DETECTED - High confidence multi-phase laundering scheme identified",
        "zh": "🚨 检测到洗钱模式 - 识别出高置信度多阶段洗钱方案"
    },
    "flash_loan_attack_detection": {
        "en": "Flash Loan Attack Detection",
        "zh": "闪电贷攻击检测"
    },
    "flash_loan_borrow": {
        "en": "Flash loan borrowed from Aave",
        "zh": "从Aave借入闪电贷"
    },
    "price_manipulation": {
        "en": "Price manipulation on DEX",
        "zh": "DEX价格操纵"
    },
    "arbitrage_execution": {
        "en": "Arbitrage execution",
        "zh": "套利执行"
    },
    "flash_loan_repay": {
        "en": "Flash loan repayment",
        "zh": "闪电贷偿还"
    },
    "profit_extraction": {
        "en": "Profit extraction to external wallet",
        "zh": "利润提取到外部钱包"
    },
    "attack_duration": {
        "en": "Attack Duration",
        "zh": "攻击持续时间"
    },
    "profit_extracted": {
        "en": "Profit Extracted",
        "zh": "提取利润"
    },
    "detection_time": {
        "en": "Detection Time",
        "zh": "检测时间"
    },
    "flash_loan_attack_detected": {
        "en": "⚠️ FLASH LOAN ATTACK DETECTED - Sophisticated price manipulation attack identified",
        "zh": "⚠️ 检测到闪电贷攻击 - 识别出复杂的价格操纵攻击"
    },
    "cross_chain_anomaly_detection": {
        "en": "Cross-chain Anomaly Detection",
        "zh": "跨链异常检测"
    },
    "cross_chain_amount_flow": {
        "en": "Cross-chain Amount Flow",
        "zh": "跨链金额流动"
    },
    "bridge_sequence": {
        "en": "Bridge Sequence",
        "zh": "桥序列"
    },
    "amount_usd": {
        "en": "Amount (USD)",
        "zh": "金额(美元)"
    },
    "risk_score_escalation": {
        "en": "Risk Score Escalation",
        "zh": "风险评分升级"
    },
    "cross_chain_anomaly_detected": {
        "en": "🚨 CROSS-CHAIN ANOMALY DETECTED - Suspicious rapid cross-chain fund movement identified",
        "zh": "🚨 检测到跨链异常 - 识别出可疑的快速跨链资金流动"
    },
    "ml_models_performance": {
        "en": "Machine Learning Models Performance",
        "zh": "机器学习模型性能"
    },
    "gnn_model": {
        "en": "Graph Neural Network",
        "zh": "图神经网络"
    },
    "transformer_model": {
        "en": "Transformer Model",
        "zh": "Transformer模型"
    },
    "anomaly_detector": {
        "en": "Anomaly Detector",
        "zh": "异常检测器"
    },
    "pattern_matcher": {
        "en": "Pattern Matcher",
        "zh": "模式匹配器"
    },
    "model_performance_comparison": {
        "en": "Model Performance Comparison",
        "zh": "模型性能比较"
    },
    "performance_score": {
        "en": "Performance Score (%)",
        "zh": "性能得分(%)"
    },
    "model_type": {
        "en": "Model Type",
        "zh": "模型类型"
    },
    "realtime_detection_feed": {
        "en": "Real-time Detection Feed",
        "zh": "实时检测推送"
    },
    "simulate_detection": {
        "en": "Simulate Detection",
        "zh": "模拟检测"
    },
    "auto_refresh": {
        "en": "Auto Refresh",
        "zh": "自动刷新"
    },
    "no_recent_detections": {
        "en": "No recent detections. Click 'Simulate Detection' to generate sample alerts.",
        "zh": "无最近检测。点击'模拟检测'生成示例警报。"
    },
    "detection_rules_config": {
        "en": "Detection Rules Configuration",
        "zh": "检测规则配置"
    },
    "configure_rules": {
        "en": "Configure Detection Rules",
        "zh": "配置检测规则"
    },
    "money_laundering_threshold": {
        "en": "Money Laundering Threshold",
        "zh": "洗钱阈值"
    },
    "flash_loan_threshold": {
        "en": "Flash Loan Attack Threshold",
        "zh": "闪电贷攻击阈值"
    },
    "mixer_threshold": {
        "en": "Mixer Usage Threshold",
        "zh": "混币器使用阈值"
    },
    "min_amount_alert": {
        "en": "Minimum Amount for Alert",
        "zh": "警报最小金额"
    },
    "analysis_time_window": {
        "en": "Analysis Time Window",
        "zh": "分析时间窗口"
    },
    "minutes": {
        "en": "minutes",
        "zh": "分钟"
    },
    "enable_ml_models": {
        "en": "Enable ML Models",
        "zh": "启用ML模型"
    },
    "save_configuration": {
        "en": "Save Configuration",
        "zh": "保存配置"
    },
    "configuration_saved": {
        "en": "Configuration saved successfully!",
        "zh": "配置保存成功！"
    },
    "phishing": {
        "en": "Phishing Attack",
        "zh": "钓鱼攻击"
    },
    
    # Compliance reports
    "compliance_reports_title": {
        "en": "📋 Compliance Reports & SAR Generation",
        "zh": "📋 合规报告与SAR生成"
    },
    "compliance_reports_subtitle": {
        "en": "Automated compliance reporting, SAR generation, and regulatory audit trails",
        "zh": "自动合规报告、SAR生成和监管审计跟踪"
    },
    "compliance_dashboard": {
        "en": "Compliance Dashboard",
        "zh": "合规仪表板"
    },
    "pending_sars": {
        "en": "Pending SARs",
        "zh": "待处理SAR"
    },
    "completed_investigations": {
        "en": "Completed Investigations",
        "zh": "已完成调查"
    },
    "compliance_score": {
        "en": "Compliance Score",
        "zh": "合规评分"
    },
    "regulatory_filings": {
        "en": "Regulatory Filings",
        "zh": "监管申报"
    },
    "sar_generation": {
        "en": "SAR Generation",
        "zh": "SAR生成"
    },
    "subject_address": {
        "en": "Subject Address",
        "zh": "主题地址"
    },
    "suspicious_activity_type": {
        "en": "Suspicious Activity Type",
        "zh": "可疑活动类型"
    },
    "terrorist_financing": {
        "en": "Terrorist Financing",
        "zh": "恐怖主义融资"
    },
    "fraud": {
        "en": "Fraud",
        "zh": "欺诈"
    },
    "sanctions_violation": {
        "en": "Sanctions Violation",
        "zh": "制裁违规"
    },
    "other_suspicious_activity": {
        "en": "Other Suspicious Activity",
        "zh": "其他可疑活动"
    },
    "transaction_amount": {
        "en": "Transaction Amount",
        "zh": "交易金额"
    },
    "incident_date": {
        "en": "Incident Date",
        "zh": "事件日期"
    },
    "detection_method": {
        "en": "Detection Method",
        "zh": "检测方法"
    },
    "automated_monitoring": {
        "en": "Automated Monitoring",
        "zh": "自动监控"
    },
    "manual_review": {
        "en": "Manual Review",
        "zh": "人工审查"
    },
    "customer_report": {
        "en": "Customer Report",
        "zh": "客户报告"
    },
    "law_enforcement": {
        "en": "Law Enforcement",
        "zh": "执法部门"
    },
    "priority_level": {
        "en": "Priority Level",
        "zh": "优先级"
    },
    "priority_high": {
        "en": "High Priority",
        "zh": "高优先级"
    },
    "priority_medium": {
        "en": "Medium Priority",
        "zh": "中优先级"
    },
    "priority_low": {
        "en": "Low Priority",
        "zh": "低优先级"
    },
    "incident_description": {
        "en": "Incident Description",
        "zh": "事件描述"
    },
    "description_placeholder": {
        "en": "Provide detailed description of the suspicious activity...",
        "zh": "提供可疑活动的详细描述..."
    },
    "generate_sar": {
        "en": "Generate SAR",
        "zh": "生成SAR"
    },
    "sar_generated": {
        "en": "SAR report generated successfully!",
        "zh": "SAR报告生成成功！"
    },
    "view_sar_report": {
        "en": "View SAR Report",
        "zh": "查看SAR报告"
    },
    "download_pdf": {
        "en": "Download PDF",
        "zh": "下载PDF"
    },
    "submit_to_fincen": {
        "en": "Submit to FinCEN",
        "zh": "提交至FinCEN"
    },
    "save_to_case": {
        "en": "Save to Case",
        "zh": "保存到案例"
    },
    "sar_submitted": {
        "en": "SAR submitted to regulatory authorities",
        "zh": "SAR已提交至监管机构"
    },
    "sar_saved_to_case": {
        "en": "SAR saved to case management system",
        "zh": "SAR已保存至案例管理系统"
    },
    "recent_sars": {
        "en": "Recent SAR Reports",
        "zh": "最近SAR报告"
    },
    "filter_by_status": {
        "en": "Filter by Status",
        "zh": "按状态筛选"
    },
    "filter_by_priority": {
        "en": "Filter by Priority",
        "zh": "按优先级筛选"
    },
    "date_range": {
        "en": "Date Range",
        "zh": "日期范围"
    },
    "last": {
        "en": "Last",
        "zh": "最近"
    },
    "status_all": {
        "en": "All Status",
        "zh": "所有状态"
    },
    "status_pending": {
        "en": "Pending",
        "zh": "待处理"
    },
    "status_submitted": {
        "en": "Submitted",
        "zh": "已提交"
    },
    "status_under_review": {
        "en": "Under Review",
        "zh": "审查中"
    },
    "status_closed": {
        "en": "Closed",
        "zh": "已关闭"
    },
    "all": {
        "en": "All",
        "zh": "全部"
    },
    "compliance_analytics": {
        "en": "Compliance Analytics",
        "zh": "合规分析"
    },
    "sar_status_distribution": {
        "en": "SAR Status Distribution",
        "zh": "SAR状态分布"
    },
    "suspicious_activity_types": {
        "en": "Suspicious Activity Types",
        "zh": "可疑活动类型"
    },
    "activity_type": {
        "en": "Activity Type",
        "zh": "活动类型"
    },
    "count": {
        "en": "Count",
        "zh": "数量"
    },
    "monthly_sar_trend": {
        "en": "Monthly SAR Filing Trend",
        "zh": "月度SAR申报趋势"
    },
    "monthly_sar_filings": {
        "en": "Monthly SAR Filings",
        "zh": "月度SAR申报"
    },
    "sar_count": {
        "en": "SAR Count",
        "zh": "SAR数量"
    },
    "month": {
        "en": "Month",
        "zh": "月份"
    },
    "audit_log": {
        "en": "Audit Log",
        "zh": "审计日志"
    },
    "filter_by_user": {
        "en": "Filter by User",
        "zh": "按用户筛选"
    },
    "filter_by_action": {
        "en": "Filter by Action",
        "zh": "按操作筛选"
    },
    "time_range": {
        "en": "Time Range",
        "zh": "时间范围"
    },
    "hours": {
        "en": "hours",
        "zh": "小时"
    },
    "audit_sar_created": {
        "en": "SAR report created",
        "zh": "SAR报告已创建"
    },
    "audit_case_updated": {
        "en": "Case information updated",
        "zh": "案例信息已更新"
    },
    "audit_report_generated": {
        "en": "Compliance report generated",
        "zh": "合规报告已生成"
    },
    "audit_user_login": {
        "en": "User logged into system",
        "zh": "用户登录系统"
    },
    "audit_configuration_changed": {
        "en": "System configuration changed",
        "zh": "系统配置已更改"
    },
    "export_reports": {
        "en": "Export Reports",
        "zh": "导出报告"
    },
    "export_sars": {
        "en": "Export SARs",
        "zh": "导出SAR"
    },
    "export_audit_log": {
        "en": "Export Audit Log",
        "zh": "导出审计日志"
    },
    "generate_compliance_summary": {
        "en": "Generate Compliance Summary",
        "zh": "生成合规摘要"
    },
    "schedule_report": {
        "en": "Schedule Report",
        "zh": "计划报告"
    },
    "download_csv": {
        "en": "Download CSV",
        "zh": "下载CSV"
    },
    "download_summary": {
        "en": "Download Summary",
        "zh": "下载摘要"
    },
    "report_scheduled": {
        "en": "Report scheduled successfully",
        "zh": "报告计划成功"
    },
    
    # Alert monitoring
    "alert_monitoring_title": {
        "en": "🚨 Alert Monitoring & Response Center",
        "zh": "🚨 警报监控与响应中心"
    },
    "alert_monitoring_subtitle": {
        "en": "Real-time alert management, webhook integration, and automated response coordination",
        "zh": "实时警报管理、网络钩子集成和自动响应协调"
    },
    "alert_system_status": {
        "en": "Alert System Status",
        "zh": "警报系统状态"
    },
    "active_alerts": {
        "en": "Active Alerts",
        "zh": "活跃警报"
    },
    "resolved_today": {
        "en": "Resolved Today",
        "zh": "今日已解决"
    },
    "escalated_alerts": {
        "en": "Escalated Alerts",
        "zh": "已升级警报"
    },
    "realtime_alerts_dashboard": {
        "en": "Real-time Alerts Dashboard",
        "zh": "实时警报仪表板"
    },
    "simulate_alert": {
        "en": "Simulate Alert",
        "zh": "模拟警报"
    },
    "clear_resolved": {
        "en": "Clear Resolved",
        "zh": "清除已解决"
    },
    "alert_filters": {
        "en": "Alert Filters",
        "zh": "警报过滤器"
    },
    "filter_severity": {
        "en": "Filter by Severity",
        "zh": "按严重性筛选"
    },
    "filter_status": {
        "en": "Filter by Status",
        "zh": "按状态筛选"
    },
    "filter_chain": {
        "en": "Filter by Chain",
        "zh": "按链筛选"
    },
    "investigate": {
        "en": "Investigate",
        "zh": "调查"
    },
    "resolve": {
        "en": "Resolve",
        "zh": "解决"
    },
    "alert_analytics": {
        "en": "Alert Analytics",
        "zh": "警报分析"
    },
    "alerts_by_severity": {
        "en": "Alerts by Severity",
        "zh": "按严重性分类的警报"
    },
    "alerts_by_type": {
        "en": "Alerts by Type",
        "zh": "按类型分类的警报"
    },
    "alert_type": {
        "en": "Alert Type",
        "zh": "警报类型"
    },
    "alert_timeline": {
        "en": "Alert Timeline",
        "zh": "警报时间线"
    },
    "alerts_over_time": {
        "en": "Alerts Over Time",
        "zh": "警报随时间变化"
    },
    "time": {
        "en": "Time",
        "zh": "时间"
    },
    "alert_count": {
        "en": "Alert Count",
        "zh": "警报数量"
    },
    "webhook_configuration": {
        "en": "Webhook Configuration",
        "zh": "网络钩子配置"
    },
    "configure_webhooks": {
        "en": "Configure Webhook Endpoints",
        "zh": "配置网络钩子端点"
    },
    "webhook_endpoints": {
        "en": "Webhook Endpoints",
        "zh": "网络钩子端点"
    },
    "email_recipients": {
        "en": "Email Recipients",
        "zh": "邮件接收者"
    },
    "sms_numbers": {
        "en": "SMS Numbers",
        "zh": "短信号码"
    },
    "alert_conditions": {
        "en": "Alert Conditions",
        "zh": "警报条件"
    },
    "notify_critical": {
        "en": "Notify on Critical",
        "zh": "严重情况时通知"
    },
    "notify_high": {
        "en": "Notify on High",
        "zh": "高级别时通知"
    },
    "notify_medium": {
        "en": "Notify on Medium",
        "zh": "中级别时通知"
    },
    "notify_low": {
        "en": "Notify on Low",
        "zh": "低级别时通知"
    },
    "min_amount_threshold": {
        "en": "Min Amount Threshold",
        "zh": "最小金额阈值"
    },
    "test_webhook": {
        "en": "Test Webhook",
        "zh": "测试网络钩子"
    },
    "save_webhook_config": {
        "en": "Save Webhook Config",
        "zh": "保存网络钩子配置"
    },
    "test_alert_message": {
        "en": "This is a test alert from BlockGuard system",
        "zh": "这是来自区块卫士系统的测试警报"
    },
    "webhook_test_sent": {
        "en": "Test webhook sent successfully!",
        "zh": "测试网络钩子发送成功！"
    },
    "webhook_config_saved": {
        "en": "Webhook configuration saved successfully!",
        "zh": "网络钩子配置保存成功！"
    },
    "siem_integration": {
        "en": "SIEM Integration",
        "zh": "SIEM集成"
    },
    "supported_siem": {
        "en": "Supported SIEM Systems",
        "zh": "支持的SIEM系统"
    },
    "integration_settings": {
        "en": "Integration Settings",
        "zh": "集成设置"
    },
    "siem_endpoint": {
        "en": "SIEM Endpoint URL",
        "zh": "SIEM端点URL"
    },
    "api_key": {
        "en": "API Key",
        "zh": "API密钥"
    },
    "log_format": {
        "en": "Log Format",
        "zh": "日志格式"
    },
    "escalation_rules": {
        "en": "Alert Escalation Rules",
        "zh": "警报升级规则"
    },
    "configure_escalation": {
        "en": "Configure Escalation Rules",
        "zh": "配置升级规则"
    },
    "escalation_triggers": {
        "en": "Escalation Triggers",
        "zh": "升级触发器"
    },
    "escalate_unresolved": {
        "en": "Escalate Unresolved Alerts",
        "zh": "升级未解决的警报"
    },
    "unresolved_time_minutes": {
        "en": "Unresolved Time (minutes)",
        "zh": "未解决时间(分钟)"
    },
    "escalate_critical_immediately": {
        "en": "Escalate Critical Alerts Immediately",
        "zh": "立即升级严重警报"
    },
    "escalate_high_volume": {
        "en": "Escalate High Volume Transactions",
        "zh": "升级高额交易"
    },
    "volume_threshold": {
        "en": "Volume Threshold ($)",
        "zh": "交易额阈值($)"
    },
    "escalation_contacts": {
        "en": "Escalation Contacts",
        "zh": "升级联系人"
    },
    "level1_contacts": {
        "en": "Level 1 Contacts",
        "zh": "一级联系人"
    },
    "level2_contacts": {
        "en": "Level 2 Contacts",
        "zh": "二级联系人"
    },
    "level3_contacts": {
        "en": "Level 3 Contacts",
        "zh": "三级联系人"
    },
    "save_escalation_rules": {
        "en": "Save Escalation Rules",
        "zh": "保存升级规则"
    },
    "escalation_rules_saved": {
        "en": "Escalation rules saved successfully!",
        "zh": "升级规则保存成功！"
    },
    "performance_metrics": {
        "en": "Performance Metrics",
        "zh": "性能指标"
    },
    "total_alerts_24h": {
        "en": "Total Alerts (24h)",
        "zh": "总警报数(24小时)"
    },
    "avg_investigation_time": {
        "en": "Avg Investigation Time",
        "zh": "平均调查时间"
    },
    "escalation_rate": {
        "en": "Escalation Rate",
        "zh": "升级率"
    },
    "high_risk_transaction": {
        "en": "High Risk Transaction",
        "zh": "高风险交易"
    },
    "money_laundering_pattern": {
        "en": "Money Laundering Pattern",
        "zh": "洗钱模式"
    },
    "alert_description": {
        "en": "Suspicious blockchain activity detected requiring immediate investigation",
        "zh": "检测到可疑区块链活动，需要立即调查"
    },
    
    # Case management
    "case_management_title": {
        "en": "📁 Case Management & Investigation Workflows",
        "zh": "📁 案例管理与调查工作流"
    },
    "case_management_subtitle": {
        "en": "Comprehensive case tracking, evidence collection, and investigation workflow management",
        "zh": "综合案例跟踪、证据收集和调查工作流管理"
    },
    "case_dashboard": {
        "en": "Case Management Dashboard",
        "zh": "案例管理仪表板"
    },
    "cases_closed_today": {
        "en": "Cases Closed Today",
        "zh": "今日已关闭案例"
    },
    "avg_case_resolution": {
        "en": "Avg Case Resolution Time",
        "zh": "平均案例解决时间"
    },
    "evidence_items_collected": {
        "en": "Evidence Items Collected",
        "zh": "收集的证据项"
    },
    "create_new_case": {
        "en": "Create New Case",
        "zh": "创建新案例"
    },
    "new_case_form": {
        "en": "New Case Form",
        "zh": "新案例表单"
    },
    "case_title": {
        "en": "Case Title",
        "zh": "案例标题"
    },
    "case_type": {
        "en": "Case Type",
        "zh": "案例类型"
    },
    "fraud_investigation": {
        "en": "Fraud Investigation",
        "zh": "欺诈调查"
    },
    "cybercrime": {
        "en": "Cybercrime",
        "zh": "网络犯罪"
    },
    "regulatory_compliance": {
        "en": "Regulatory Compliance",
        "zh": "监管合规"
    },
    "priority": {
        "en": "Priority",
        "zh": "优先级"
    },
    "assigned_investigator": {
        "en": "Assigned Investigator",
        "zh": "指定调查员"
    },
    "due_date": {
        "en": "Due Date",
        "zh": "截止日期"
    },
    "initial_amount_involved": {
        "en": "Initial Amount Involved",
        "zh": "初始涉及金额"
    },
    "case_description": {
        "en": "Case Description",
        "zh": "案例描述"
    },
    "initial_addresses": {
        "en": "Initial Addresses",
        "zh": "初始地址"
    },
    "create_case": {
        "en": "Create Case",
        "zh": "创建案例"
    },
    "case_created": {
        "en": "Case created successfully",
        "zh": "案例创建成功"
    },
    "case_management": {
        "en": "Case Management",
        "zh": "案例管理"
    },
    "filter_by_investigator": {
        "en": "Filter by Investigator",
        "zh": "按调查员筛选"
    },
    "search_cases": {
        "en": "Search Cases",
        "zh": "搜索案例"
    },
    "search_placeholder": {
        "en": "Search by case ID or title...",
        "zh": "按案例ID或标题搜索..."
    },
    "sort_by": {
        "en": "Sort by",
        "zh": "排序方式"
    },
    "sort_created_date": {
        "en": "Created Date",
        "zh": "创建日期"
    },
    "sort_due_date": {
        "en": "Due Date",
        "zh": "截止日期"
    },
    "sort_priority": {
        "en": "Priority",
        "zh": "优先级"
    },
    "sort_last_updated": {
        "en": "Last Updated",
        "zh": "最后更新"
    },
    "sort_order": {
        "en": "Sort Order",
        "zh": "排序顺序"
    },
    "sort_desc": {
        "en": "Descending",
        "zh": "降序"
    },
    "sort_asc": {
        "en": "Ascending",
        "zh": "升序"
    },
    "cases_list": {
        "en": "Cases List",
        "zh": "案例列表"
    },
    "days_overdue": {
        "en": "days overdue",
        "zh": "天过期"
    },
    "days_remaining": {
        "en": "days remaining",
        "zh": "天剩余"
    },
    "view_details": {
        "en": "View Details",
        "zh": "查看详情"
    },
    "case_details": {
        "en": "Case Details",
        "zh": "案例详情"
    },
    "overview": {
        "en": "Overview",
        "zh": "概览"
    },
    "evidence": {
        "en": "Evidence",
        "zh": "证据"
    },
    "timeline": {
        "en": "Timeline",
        "zh": "时间线"
    },
    "notes": {
        "en": "Notes",
        "zh": "笔记"
    },
    "status": {
        "en": "Status",
        "zh": "状态"
    },
    "investigator": {
        "en": "Investigator",
        "zh": "调查员"
    },
    "amount_involved": {
        "en": "Amount Involved",
        "zh": "涉及金额"
    },
    "addresses_involved": {
        "en": "Addresses Involved",
        "zh": "涉及地址"
    },
    "update_case": {
        "en": "Update Case",
        "zh": "更新案例"
    },
    "update_status": {
        "en": "Update Status",
        "zh": "更新状态"
    },
    "status_updated": {
        "en": "Status updated successfully!",
        "zh": "状态更新成功！"
    },
    "evidence_items": {
        "en": "Evidence Items",
        "zh": "证据项"
    },
    "download": {
        "en": "Download",
        "zh": "下载"
    },
    "verify": {
        "en": "Verify",
        "zh": "验证"
    },
    "add_evidence": {
        "en": "Add Evidence",
        "zh": "添加证据"
    },
    "evidence_type": {
        "en": "Evidence Type",
        "zh": "证据类型"
    },
    "evidence_description": {
        "en": "Evidence Description",
        "zh": "证据描述"
    },
    "upload_evidence": {
        "en": "Upload Evidence File",
        "zh": "上传证据文件"
    },
    "evidence_added": {
        "en": "Evidence added successfully!",
        "zh": "证据添加成功！"
    },
    "case_timeline": {
        "en": "Case Timeline",
        "zh": "案例时间线"
    },
    "initial_analysis": {
        "en": "Initial Analysis Complete",
        "zh": "初步分析完成"
    },
    "status_update": {
        "en": "Status Update",
        "zh": "状态更新"
    },
    "investigation_notes": {
        "en": "Investigation Notes",
        "zh": "调查笔记"
    },
    "add_note": {
        "en": "Add Investigation Note",
        "zh": "添加调查笔记"
    },
    "save_note": {
        "en": "Save Note",
        "zh": "保存笔记"
    },
    "note_saved": {
        "en": "Note saved successfully!",
        "zh": "笔记保存成功！"
    },
    "case_actions": {
        "en": "Case Actions",
        "zh": "案例操作"
    },
    "generate_report": {
        "en": "Generate Report",
        "zh": "生成报告"
    },
    "export_evidence": {
        "en": "Export Evidence",
        "zh": "导出证据"
    },
    "create_sar": {
        "en": "Create SAR",
        "zh": "创建SAR"
    },
    "notify_law_enforcement": {
        "en": "Notify Law Enforcement",
        "zh": "通知执法部门"
    },
    "close_case": {
        "en": "Close Case",
        "zh": "关闭案例"
    },
    "back_to_list": {
        "en": "Back to List",
        "zh": "返回列表"
    },
    "report_generated": {
        "en": "Investigation report generated",
        "zh": "调查报告已生成"
    },
    "evidence_exported": {
        "en": "Evidence package exported",
        "zh": "证据包已导出"
    },
    "sar_created": {
        "en": "SAR report created from case",
        "zh": "从案例创建SAR报告"
    },
    "law_enforcement_notified": {
        "en": "Law enforcement authorities notified",
        "zh": "执法部门已通知"
    },
    "case_closed": {
        "en": "Case closed successfully!",
        "zh": "案例关闭成功！"
    },
    "case_analytics": {
        "en": "Case Analytics",
        "zh": "案例分析"
    },
    "cases_by_status": {
        "en": "Cases by Status",
        "zh": "按状态分类的案例"
    },
    "cases_by_investigator": {
        "en": "Cases by Investigator",
        "zh": "按调查员分类的案例"
    },
    "case_count": {
        "en": "Case Count",
        "zh": "案例数量"
    },
    "cases_by_priority": {
        "en": "Cases by Priority",
        "zh": "按优先级分类的案例"
    },
    "cases_by_type": {
        "en": "Cases by Type",
        "zh": "按类型分类的案例"
    }
}

def get_text(key: str, language: str = 'en') -> str:
    """
    Get translated text for a given key and language.
    
    Args:
        key (str): Translation key
        language (str): Language code ('en' or 'zh')
    
    Returns:
        str: Translated text, fallback to English if key/language not found
    """
    if key not in TRANSLATIONS:
        return f"[{key}]"  # Return key in brackets if not found
    
    translation = TRANSLATIONS[key]
    
    if language in translation:
        return translation[language]
    else:
        # Fallback to English if language not available
        return translation.get('en', f"[{key}]")

def get_available_languages() -> list:
    """
    Get list of available language codes.
    
    Returns:
        list: List of available language codes
    """
    return ['en', 'zh']

def add_translation(key: str, en_text: str, zh_text: str) -> None:
    """
    Add a new translation entry.
    
    Args:
        key (str): Translation key
        en_text (str): English text
        zh_text (str): Chinese text
    """
    TRANSLATIONS[key] = {
        'en': en_text,
        'zh': zh_text
    }

def update_translation(key: str, language: str, text: str) -> None:
    """
    Update an existing translation entry.
    
    Args:
        key (str): Translation key
        language (str): Language code
        text (str): New text
    """
    if key not in TRANSLATIONS:
        TRANSLATIONS[key] = {}
    
    TRANSLATIONS[key][language] = text
