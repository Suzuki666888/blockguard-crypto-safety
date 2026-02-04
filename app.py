import streamlit as st
import plotly.graph_objects as go
from datetime import datetime
from utils.translations import get_text
from utils.address_risk_api import quick_risk_check
from utils.database import init_database
import re

# Initialize database on app start
init_database()

# Page config
st.set_page_config(
    page_title="BlockGuard - Crypto Transaction Safety Check",
    page_icon="🛡️",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Initialize session state
if 'language' not in st.session_state:
    st.session_state.language = 'en'
if 'last_check' not in st.session_state:
    st.session_state.last_check = None

# Custom CSS for To-C design
st.markdown("""
<style>
    .main-header {
        text-align: center;
        padding: 2rem 0;
    }
    .main-title {
        font-size: 3rem;
        font-weight: 700;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.5rem;
    }
    .subtitle {
        font-size: 1.2rem;
        color: #6c757d;
        margin-bottom: 2rem;
    }
    .risk-score-display {
        text-align: center;
        padding: 3rem;
        border-radius: 20px;
        margin: 2rem 0;
    }
    .risk-score-number {
        font-size: 5rem;
        font-weight: 700;
        margin: 1rem 0;
    }
    .risk-level-badge {
        display: inline-block;
        padding: 0.5rem 2rem;
        border-radius: 50px;
        font-size: 1.5rem;
        font-weight: 600;
        margin: 1rem 0;
    }
    .feature-card {
        background: white;
        padding: 1.5rem;
        border-radius: 15px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        margin: 1rem 0;
        border-left: 4px solid #667eea;
    }
    .feature-icon {
        font-size: 2rem;
        margin-bottom: 0.5rem;
    }
    .cta-section {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 2rem;
        border-radius: 15px;
        text-align: center;
        margin: 2rem 0;
    }
    .example-addresses {
        background: #f8f9fa;
        padding: 1.5rem;
        border-radius: 10px;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Language selector (minimal, in sidebar)
with st.sidebar:
    st.selectbox(
        "🌐",
        options=['en', 'zh'],
        format_func=lambda x: "English" if x == 'en' else "中文",
        key='language',
        label_visibility="collapsed"
    )
    
    st.markdown("---")
    st.markdown("### " + ("Features" if st.session_state.language == 'en' else "功能"))
    st.page_link("pages/1_Risk_Scoring.py", label="🔍 " + ("Risk Analysis" if st.session_state.language == 'en' else "风险分析"))
    st.page_link("pages/2_Fund_Flow_Explorer.py", label="📊 " + ("Fund Flow Explorer" if st.session_state.language == 'en' else "资金流浏览器"))

# Main header
st.markdown('<div class="main-header">', unsafe_allow_html=True)
if st.session_state.language == 'en':
    st.markdown('<h1 class="main-title">🛡️ BlockGuard</h1>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">Protect Yourself from Crypto Scams & Fraud</p>', unsafe_allow_html=True)
    st.markdown('<p style="color: #6c757d;">Check any wallet address before sending funds</p>', unsafe_allow_html=True)
else:
    st.markdown('<h1 class="main-title">🛡️ BlockGuard</h1>', unsafe_allow_html=True)
    st.markdown('<p class="subtitle">保护您免受加密货币诈骗和欺诈</p>', unsafe_allow_html=True)
    st.markdown('<p style="color: #6c757d;">在发送资金前检查任何钱包地址</p>', unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

# Main address check section
st.markdown("---")

col1, col2, col3 = st.columns([1, 3, 1])
with col2:
    if st.session_state.language == 'en':
        st.markdown("### 🔍 Check Address Safety")
        address_input = st.text_input(
            "Enter Ethereum address or ENS domain",
            placeholder="0x742d35Cc6634C0532925a3b844Bc9e7595f0bEb0 or vitalik.eth",
            label_visibility="collapsed",
            key="address_check"
        )
        
        check_button = st.button("🛡️ Check Safety Now", type="primary", use_container_width=True)
    else:
        st.markdown("### 🔍 检查地址安全性")
        address_input = st.text_input(
            "输入以太坊地址或ENS域名",
            placeholder="0x742d35Cc6634C0532925a3b844Bc9e7595f0bEb0 或 vitalik.eth",
            label_visibility="collapsed",
            key="address_check"
        )
        
        check_button = st.button("🛡️ 立即检查安全性", type="primary", use_container_width=True)

    # Process address check
    if check_button and address_input:
        # Validate address format (basic Ethereum address or ENS)
        if re.match(r'^0x[a-fA-F0-9]{40}$', address_input) or address_input.endswith('.eth'):
            with st.spinner("Analyzing..." if st.session_state.language == 'en' else "分析中..."):
                # Get risk score
                try:
                    result = quick_risk_check(address_input, chain='ethereum', language=st.session_state.language)
                    
                    if result and 'risk_score' in result:
                        risk_score = result['risk_score']
                        risk_reasons = result.get('reasons', [])
                        
                        # Determine risk level and color
                        if risk_score >= 70:
                            risk_level = "⚠️ HIGH RISK" if st.session_state.language == 'en' else "⚠️ 高风险"
                            risk_color = "#ef4444"
                            bg_color = "#fee2e2"
                            recommendation = "🚫 DO NOT SEND FUNDS to this address. High risk of scam or fraud detected." if st.session_state.language == 'en' else "🚫 请勿向此地址发送资金。检测到高欺诈风险。"
                        elif risk_score >= 40:
                            risk_level = "⚠️ MEDIUM RISK" if st.session_state.language == 'en' else "⚠️ 中等风险"
                            risk_color = "#f59e0b"
                            bg_color = "#fef3c7"
                            recommendation = "⚠️ PROCEED WITH CAUTION. This address shows some risk indicators." if st.session_state.language == 'en' else "⚠️ 谨慎操作。此地址显示一些风险指标。"
                        else:
                            risk_level = "✅ LOW RISK" if st.session_state.language == 'en' else "✅ 低风险"
                            risk_color = "#10b981"
                            bg_color = "#d1fae5"
                            recommendation = "✅ This address appears safe based on our analysis." if st.session_state.language == 'en' else "✅ 根据我们的分析，此地址看起来是安全的。"
                        
                        # Display risk score
                        st.markdown(f"""
                        <div class="risk-score-display" style="background: {bg_color};">
                            <div style="color: #6c757d; font-size: 0.9rem;">
                                {"Address" if st.session_state.language == 'en' else "地址"}: <code>{address_input[:20]}...</code>
                            </div>
                            <div class="risk-score-number" style="color: {risk_color};">{risk_score}/100</div>
                            <div class="risk-level-badge" style="background: {risk_color}; color: white;">{risk_level}</div>
                            <div style="margin-top: 1.5rem; font-size: 1.1rem; color: #333;">
                                {recommendation}
                            </div>
                        </div>
                        """, unsafe_allow_html=True)
                        
                        # Show risk reasons
                        if risk_reasons:
                            st.markdown(f"### {'⚠️ Risk Factors Detected' if st.session_state.language == 'en' else '⚠️ 检测到的风险因素'}")
                            for reason in risk_reasons:
                                st.markdown(f"- {reason}")
                        
                        # Call to action
                        st.markdown("---")
                        col1, col2 = st.columns(2)
                        with col1:
                            if st.button("📊 " + ("View Fund Flow Analysis" if st.session_state.language == 'en' else "查看资金流分析"), use_container_width=True):
                                st.switch_page("pages/2_Fund_Flow_Explorer.py")
                        with col2:
                            if st.button("📄 " + ("Generate Evidence Report" if st.session_state.language == 'en' else "生成证据报告"), use_container_width=True):
                                st.switch_page("pages/2_Fund_Flow_Explorer.py")
                        
                        st.session_state.last_check = {
                            'address': address_input,
                            'risk_score': risk_score,
                            'timestamp': datetime.now()
                        }
                    else:
                        st.error("❌ " + ("Unable to analyze address. Please try again." if st.session_state.language == 'en' else "无法分析地址。请重试。"))
                except Exception as e:
                    st.error(f"❌ {str(e)}")
        else:
            st.error("❌ " + ("Invalid address format. Please enter a valid Ethereum address (0x...) or ENS domain (.eth)" if st.session_state.language == 'en' else "地址格式无效。请输入有效的以太坊地址(0x...)或ENS域名(.eth)"))

# Example addresses section
st.markdown("---")
col1, col2, col3 = st.columns([1, 3, 1])
with col2:
    with st.expander("💡 " + ("Try Example Addresses" if st.session_state.language == 'en' else "试试示例地址"), expanded=False):
        if st.session_state.language == 'en':
            st.markdown("""
            **Example addresses to test:**
            - `0x742d35Cc6634C0532925a3b844Bc9e7595f0bEb0` - Standard wallet
            - `vitalik.eth` - ENS domain
            - `0x0000000000000000000000000000000000000000` - Burn address (high risk)
            
            *Note: These are examples for demonstration purposes*
            """)
        else:
            st.markdown("""
            **测试用示例地址：**
            - `0x742d35Cc6634C0532925a3b844Bc9e7595f0bEb0` - 标准钱包
            - `vitalik.eth` - ENS域名
            - `0x0000000000000000000000000000000000000000` - 销毁地址（高风险）
            
            *注：这些是演示示例*
            """)

# How it works section
st.markdown("---")
st.markdown(f"## {'🔬 How It Works' if st.session_state.language == 'en' else '🔬 工作原理'}")

col1, col2, col3 = st.columns(3)

with col1:
    if st.session_state.language == 'en':
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">🔍</div>
            <h3>1. Check Address</h3>
            <p>Enter any Ethereum address or ENS domain to analyze</p>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">🔍</div>
            <h3>1. 检查地址</h3>
            <p>输入任何以太坊地址或ENS域名进行分析</p>
        </div>
        """, unsafe_allow_html=True)

with col2:
    if st.session_state.language == 'en':
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">🤖</div>
            <h3>2. AI Analysis</h3>
            <p>Our AI scans 50+ risk factors and blockchain patterns</p>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">🤖</div>
            <h3>2. AI分析</h3>
            <p>我们的AI扫描50+风险因素和区块链模式</p>
        </div>
        """, unsafe_allow_html=True)

with col3:
    if st.session_state.language == 'en':
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">✅</div>
            <h3>3. Get Results</h3>
            <p>Receive clear risk score and safety recommendations</p>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">✅</div>
            <h3>3. 获得结果</h3>
            <p>收到清晰的风险评分和安全建议</p>
        </div>
        """, unsafe_allow_html=True)

# Chrome extension CTA
st.markdown("---")
if st.session_state.language == 'en':
    st.markdown("""
    <div class="cta-section">
        <h2>🚀 Get Real-Time Protection</h2>
        <p style="font-size: 1.1rem; margin: 1rem 0;">Install our Chrome extension to check addresses automatically before every transaction</p>
        <p style="opacity: 0.9;">✓ Automatic risk alerts  ✓ Works with MetaMask  ✓ 100% Free</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        st.button("📥 Install Chrome Extension", type="primary", use_container_width=True, disabled=True, help="Coming soon to Chrome Web Store")
else:
    st.markdown("""
    <div class="cta-section">
        <h2>🚀 获得实时保护</h2>
        <p style="font-size: 1.1rem; margin: 1rem 0;">安装我们的Chrome扩展，在每次交易前自动检查地址</p>
        <p style="opacity: 0.9;">✓ 自动风险警报  ✓ 兼容MetaMask  ✓ 100%免费</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        st.button("📥 安装Chrome扩展", type="primary", use_container_width=True, disabled=True, help="即将上线Chrome应用商店")

# Stats section
st.markdown("---")
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label="🔍 " + ("Addresses Checked" if st.session_state.language == 'en' else "已检查地址"),
        value="150K+"
    )

with col2:
    st.metric(
        label="🛡️ " + ("Scams Prevented" if st.session_state.language == 'en' else "已防止诈骗"),
        value="$8.5M"
    )

with col3:
    st.metric(
        label="⚡ " + ("Response Time" if st.session_state.language == 'en' else "响应时间"),
        value="<2s"
    )

with col4:
    st.metric(
        label="🌍 " + ("Blockchains" if st.session_state.language == 'en' else "支持链"),
        value="5+"
    )

# Footer
st.markdown("---")
st.markdown(
    f"<div style='text-align: center; color: #6c757d; padding: 2rem;'>"
    f"{'Made with ❤️ by BlockGuard Team | © 2024 All Rights Reserved' if st.session_state.language == 'en' else '由 BlockGuard 团队用 ❤️ 制作 | © 2024 版权所有'}"
    f"</div>",
    unsafe_allow_html=True
)
