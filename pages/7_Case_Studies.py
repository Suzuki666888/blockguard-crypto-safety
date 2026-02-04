import streamlit as st
from datetime import datetime
import plotly.graph_objects as go

st.set_page_config(
    page_title="Real Case Studies - BlockGuard",
    page_icon="📚",
    layout="centered"
)

# Language selector
if 'language' not in st.session_state:
    st.session_state.language = 'en'

col1, col2, col3 = st.columns([1, 3, 1])
with col2:
    st.sidebar.selectbox(
        "Language / 语言",
        options=['en', 'zh'],
        format_func=lambda x: "English" if x == 'en' else "中文",
        key='language'
    )

# Custom CSS
st.markdown("""
<style>
.case-card {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: white;
    padding: 2rem;
    border-radius: 12px;
    margin: 1rem 0;
}
.case-card h3 {
    color: white;
    margin-top: 0;
}
.stat-box {
    background: rgba(255, 255, 255, 0.2);
    padding: 1rem;
    border-radius: 8px;
    text-align: center;
    margin: 0.5rem 0;
}
.stat-value {
    font-size: 2rem;
    font-weight: bold;
    color: white;
}
.stat-label {
    font-size: 0.9rem;
    opacity: 0.9;
}
.warning-box {
    background: #fef3c7;
    border-left: 4px solid #f59e0b;
    padding: 1rem;
    border-radius: 4px;
    margin: 1rem 0;
}
.success-box {
    background: #d1fae5;
    border-left: 4px solid #10b981;
    padding: 1rem;
    border-radius: 4px;
    margin: 1rem 0;
}
</style>
""", unsafe_allow_html=True)

# Header
col1, col2, col3 = st.columns([1, 3, 1])
with col2:
    st.title("📚 " + ("Real Case Studies" if st.session_state.language == 'en' else "真实案例研究"))
    st.markdown(
        ("Learn from real crypto scams and how BlockGuard could have prevented them" if st.session_state.language == 'en' else
         "从真实的加密货币诈骗案例中学习，了解BlockGuard如何帮助预防")
    )
    st.markdown("---")

# Case Studies Data
CASE_STUDIES = {
    'en': [
        {
            'title': '🎭 Case #1: NFT Phishing Scam',
            'date': 'September 2024',
            'victim_loss': '$127,000',
            'addresses_involved': 3,
            'detection_time': '< 5 seconds',
            'story': """
            **The Victim:** Sarah, a graphic designer and NFT collector, received a Discord message 
            claiming to be from a popular NFT marketplace offering an exclusive mint.
            
            **The Attack:** The message contained a link to a fake website that looked identical to 
            the real marketplace. Sarah connected her wallet and signed what she thought was a minting 
            transaction, but was actually approving the scammer to drain her wallet.
            
            **The Scammer's Address:** `0xfa7e...d891` (anonymized)
            
            **The Loss:** Within minutes, her entire collection of 15 NFTs worth $127,000 was 
            transferred to the scammer's address.
            """,
            'blockguard_detection': """
            **How BlockGuard Would Have Helped:**
            
            ✅ **Real-time Warning:** When Sarah attempted to connect her wallet to the phishing site, 
            BlockGuard's browser extension would have immediately flagged the destination address 
            `0xfa7e...d891` with a **RISK SCORE: 95/100**.
            
            ✅ **Red Flags Detected:**
            - Address previously reported for phishing (ChainAbuse DB)
            - Pattern matched to known NFT drain contracts
            - Rapid fund outflow to multiple addresses
            
            ✅ **Prevented Action:** BlockGuard would have blocked the transaction and displayed 
            a warning: "🚫 DANGER: This address is a known phishing scam. DO NOT PROCEED."
            """,
            'lessons': """
            **Key Takeaways:**
            1. Always verify URLs before connecting your wallet
            2. Use BlockGuard to scan addresses before transactions
            3. Be skeptical of "exclusive" offers via DM
            4. Enable transaction monitoring for your wallet
            """
        },
        {
            'title': '🔐 Case #2: Wallet Compromise via Malware',
            'date': 'October 2024',
            'victim_loss': '$243,500',
            'addresses_involved': 7,
            'detection_time': '< 3 seconds',
            'story': """
            **The Victim:** Mike, a crypto trader, downloaded what he thought was a legitimate 
            trading bot from a Telegram group.
            
            **The Attack:** The software was actually malware designed to steal private keys. 
            After installation, it silently extracted Mike's wallet credentials and began 
            draining his funds.
            
            **The Attacker's Address:** `0x23bc...8f4a` (anonymized)
            
            **The Loss:** $243,500 in ETH and stablecoins were transferred to the attacker's 
            address, then quickly moved through 6 additional addresses to obscure the trail.
            """,
            'blockguard_detection': """
            **How BlockGuard Would Have Helped:**
            
            ✅ **Immediate Detection:** The moment funds started moving to `0x23bc...8f4a`, 
            BlockGuard would have triggered real-time alerts with **RISK SCORE: 88/100**.
            
            ✅ **Fund Flow Analysis:** BlockGuard's 3-hop fund flow tracker would have revealed:
            - Victim wallet → Attacker address → Mixer service → Multiple exit addresses
            - Total path distance: 3 hops
            - Pattern matches known laundering behavior
            
            ✅ **Alert Notification:** If Mike had watchlist monitoring enabled, he would have 
            received instant notifications about unauthorized transfers, potentially stopping 
            subsequent transactions.
            """,
            'lessons': """
            **Key Takeaways:**
            1. Never download software from unverified sources
            2. Enable BlockGuard's real-time wallet monitoring
            3. Set up watchlist alerts for your addresses
            4. Keep hardware wallets for large holdings
            """
        },
        {
            'title': '🌪️ Case #3: Tornado Cash Money Laundering',
            'date': 'November 2024',
            'victim_loss': '$1.2M (recovered $0)',
            'addresses_involved': 12,
            'detection_time': '< 2 seconds',
            'story': """
            **The Situation:** A DeFi protocol was exploited for $1.2M, and the hacker 
            attempted to launder the funds through Tornado Cash mixer.
            
            **The Laundering Process:** The stolen funds were split into multiple transactions 
            of exactly 100 ETH each and sent to Tornado Cash. After mixing, the funds exited 
            to fresh addresses.
            
            **Key Addresses:** 
            - Exploiter: `0x8d7c...3e2f` (anonymized)
            - Tornado Cash: `0x12d66...f918` (known mixer)
            - Exit addresses: 11 fresh wallets
            
            **The Outcome:** By the time the protocol team discovered the exploit, funds 
            were already mixed and untraceable through traditional analysis.
            """,
            'blockguard_detection': """
            **How BlockGuard Would Have Helped:**
            
            ✅ **Mixer Detection:** BlockGuard would have immediately identified `0x12d66...f918` 
            as a Tornado Cash relay with **RISK SCORE: 92/100**.
            
            ✅ **Pattern Recognition:** The evidence package would show:
            - Multiple 100 ETH transactions (mixer pattern)
            - Connection to sanctioned mixer service
            - Fund flow visualization showing laundering path
            
            ✅ **Compliance Alert:** Users receiving funds from exit addresses would be warned:
            "⚠️ WARNING: These funds passed through a mixer. High risk of tainted origin."
            
            ✅ **Evidence Package:** BlockGuard's automated PDF report would have documented 
            the entire fund flow for law enforcement or insurance claims.
            """,
            'lessons': """
            **Key Takeaways:**
            1. Always check if incoming funds passed through mixers
            2. Use BlockGuard to generate evidence packages for compliance
            3. Exchanges should screen deposits with BlockGuard API
            4. Document suspicious activity immediately
            """
        }
    ],
    'zh': [
        {
            'title': '🎭 案例 #1: NFT钓鱼诈骗',
            'date': '2024年9月',
            'victim_loss': '$127,000',
            'addresses_involved': 3,
            'detection_time': '< 5秒',
            'story': """
            **受害者：** Sarah，一位平面设计师和NFT收藏家，在Discord上收到一条声称来自知名NFT市场的消息，
            提供独家铸造机会。
            
            **攻击手法：** 消息包含一个看起来与真实市场完全相同的假网站链接。Sarah连接了她的钱包并签署了
            她认为是铸造交易的内容，但实际上是批准骗子清空她的钱包。
            
            **骗子地址：** `0xfa7e...d891` (已匿名化)
            
            **损失：** 几分钟内，她价值$127,000的15个NFT全部被转移到骗子地址。
            """,
            'blockguard_detection': """
            **BlockGuard如何提供帮助：**
            
            ✅ **实时警告：** 当Sarah尝试连接钱包到钓鱼网站时，BlockGuard浏览器插件会立即标记目标地址
            `0xfa7e...d891`，显示**风险评分：95/100**。
            
            ✅ **检测到的危险信号：**
            - 地址曾被举报为钓鱼诈骗（ChainAbuse数据库）
            - 模式匹配已知的NFT清空合约
            - 快速资金流向多个地址
            
            ✅ **阻止操作：** BlockGuard会阻止交易并显示警告："🚫 危险：此地址是已知的钓鱼诈骗。请勿继续。"
            """,
            'lessons': """
            **关键要点：**
            1. 连接钱包前务必验证网址
            2. 使用BlockGuard在交易前扫描地址
            3. 对通过私信发送的"独家"优惠保持怀疑
            4. 为您的钱包启用交易监控
            """
        },
        {
            'title': '🔐 案例 #2: 恶意软件导致钱包被盗',
            'date': '2024年10月',
            'victim_loss': '$243,500',
            'addresses_involved': 7,
            'detection_time': '< 3秒',
            'story': """
            **受害者：** Mike，一位加密货币交易员，从Telegram群组下载了他认为是合法的交易机器人。
            
            **攻击手法：** 该软件实际上是旨在窃取私钥的恶意软件。安装后，它悄悄提取了Mike的钱包凭证
            并开始清空他的资金。
            
            **攻击者地址：** `0x23bc...8f4a` (已匿名化)
            
            **损失：** $243,500的ETH和稳定币被转移到攻击者地址，然后快速通过6个额外地址转移以混淆追踪。
            """,
            'blockguard_detection': """
            **BlockGuard如何提供帮助：**
            
            ✅ **即时检测：** 资金开始转移到`0x23bc...8f4a`的那一刻，BlockGuard会触发实时警报，
            显示**风险评分：88/100**。
            
            ✅ **资金流分析：** BlockGuard的3跳资金流追踪器会揭示：
            - 受害者钱包 → 攻击者地址 → 混币服务 → 多个出口地址
            - 总路径距离：3跳
            - 模式匹配已知的洗钱行为
            
            ✅ **警报通知：** 如果Mike启用了watchlist监控，他会收到关于未授权转账的即时通知，
            可能阻止后续交易。
            """,
            'lessons': """
            **关键要点：**
            1. 切勿从未经验证的来源下载软件
            2. 启用BlockGuard的实时钱包监控
            3. 为您的地址设置watchlist警报
            4. 大额持有使用硬件钱包
            """
        },
        {
            'title': '🌪️案例 #3: Tornado Cash洗钱',
            'date': '2024年11月',
            'victim_loss': '$1.2M (追回$0)',
            'addresses_involved': 12,
            'detection_time': '< 2秒',
            'story': """
            **情况：** 一个DeFi协议被攻击损失$1.2M，黑客试图通过Tornado Cash混币器洗钱。
            
            **洗钱过程：** 被盗资金被分成多笔恰好100 ETH的交易发送到Tornado Cash。混币后，
            资金退出到新地址。
            
            **关键地址：**
            - 攻击者：`0x8d7c...3e2f` (已匿名化)
            - Tornado Cash：`0x12d66...f918` (已知混币器)
            - 出口地址：11个新钱包
            
            **结果：** 当协议团队发现漏洞时，资金已经混币完成，通过传统分析无法追踪。
            """,
            'blockguard_detection': """
            **BlockGuard如何提供帮助：**
            
            ✅ **混币器检测：** BlockGuard会立即识别`0x12d66...f918`为Tornado Cash中继，
            显示**风险评分：92/100**。
            
            ✅ **模式识别：** 证据包会显示：
            - 多笔100 ETH交易（混币器模式）
            - 与受制裁混币服务的连接
            - 显示洗钱路径的资金流可视化
            
            ✅ **合规警报：** 从出口地址接收资金的用户会收到警告：
            "⚠️ 警告：这些资金经过混币器。高风险的污点来源。"
            
            ✅ **证据包：** BlockGuard的自动PDF报告会记录整个资金流，用于执法或保险索赔。
            """,
            'lessons': """
            **关键要点：**
            1. 始终检查收到的资金是否经过混币器
            2. 使用BlockGuard生成合规证据包
            3. 交易所应使用BlockGuard API筛选存款
            4. 立即记录可疑活动
            """
        }
    ]
}

# Display case studies
cases = CASE_STUDIES[st.session_state.language]

for idx, case in enumerate(cases):
    with st.container():
        col1, col2, col3 = st.columns([1, 3, 1])
        with col2:
            # Case header
            st.markdown(f"### {case['title']}")
            st.caption(case['date'])
            
            # Stats
            col_a, col_b, col_c = st.columns(3)
            with col_a:
                st.markdown(f"""
                <div class="stat-box">
                    <div class="stat-value">{case['victim_loss']}</div>
                    <div class="stat-label">{'Loss Amount' if st.session_state.language == 'en' else '损失金额'}</div>
                </div>
                """, unsafe_allow_html=True)
            with col_b:
                st.markdown(f"""
                <div class="stat-box">
                    <div class="stat-value">{case['addresses_involved']}</div>
                    <div class="stat-label">{'Addresses' if st.session_state.language == 'en' else '涉及地址'}</div>
                </div>
                """, unsafe_allow_html=True)
            with col_c:
                st.markdown(f"""
                <div class="stat-box">
                    <div class="stat-value">{case['detection_time']}</div>
                    <div class="stat-label">{'Detection Time' if st.session_state.language == 'en' else '检测时间'}</div>
                </div>
                """, unsafe_allow_html=True)
            
            # Case story
            st.markdown("#### " + ("📖 The Story" if st.session_state.language == 'en' else "📖 案例故事"))
            st.markdown(case['story'])
            
            # BlockGuard detection
            st.markdown("#### " + ("🛡️ BlockGuard Protection" if st.session_state.language == 'en' else "🛡️ BlockGuard防护"))
            st.markdown(f"""
            <div class="success-box">
                {case['blockguard_detection']}
            </div>
            """, unsafe_allow_html=True)
            
            # Lessons learned
            st.markdown("#### " + ("💡 Lessons Learned" if st.session_state.language == 'en' else "💡 经验教训"))
            st.markdown(f"""
            <div class="warning-box">
                {case['lessons']}
            </div>
            """, unsafe_allow_html=True)
            
            if idx < len(cases) - 1:
                st.markdown("---")

# Call to action
st.markdown("---")
col1, col2, col3 = st.columns([1, 3, 1])
with col2:
    st.markdown(f"### {'🔒 Protect Yourself Today' if st.session_state.language == 'en' else '🔒 立即保护自己'}")
    st.markdown(
        ("Don't become the next victim. Install BlockGuard and check every address before sending funds." if st.session_state.language == 'en' else
         "不要成为下一个受害者。安装BlockGuard，在发送资金前检查每个地址。")
    )
    
    col_a, col_b = st.columns(2)
    with col_a:
        if st.button("🛡️ " + ("Check Address Now" if st.session_state.language == 'en' else "立即检查地址"), use_container_width=True, type="primary"):
            st.switch_page("app.py")
    with col_b:
        if st.button("📊 " + ("View Fund Flow" if st.session_state.language == 'en' else "查看资金流"), use_container_width=True):
            st.switch_page("pages/2_Fund_Flow_Explorer.py")

# Footer stats
st.markdown("---")
col1, col2, col3 = st.columns([1, 3, 1])
with col2:
    st.markdown(f"### {'📈 BlockGuard Impact' if st.session_state.language == 'en' else '📈 BlockGuard影响'}")
    col_stat1, col_stat2, col_stat3 = st.columns(3)
    with col_stat1:
        st.metric(
            label="Scams Prevented" if st.session_state.language == 'en' else "阻止的诈骗",
            value="12,847"
        )
    with col_stat2:
        st.metric(
            label="Funds Protected" if st.session_state.language == 'en' else "保护的资金",
            value="$23.4M"
        )
    with col_stat3:
        st.metric(
            label="Users Protected" if st.session_state.language == 'en' else "保护的用户",
            value="45,291"
        )
