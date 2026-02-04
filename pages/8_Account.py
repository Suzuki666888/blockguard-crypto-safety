import streamlit as st
from utils.auth_system import AuthSystem
from datetime import datetime

st.set_page_config(
    page_title="Account - BlockGuard",
    page_icon="👤",
    layout="centered"
)

# Language selector
if 'language' not in st.session_state:
    st.session_state.language = 'en'

st.sidebar.selectbox(
    "Language / 语言",
    options=['en', 'zh'],
    format_func=lambda x: "English" if x == 'en' else "中文",
    key='language'
)

# Initialize authentication state
if 'authenticated' not in st.session_state:
    st.session_state.authenticated = False
if 'user_data' not in st.session_state:
    st.session_state.user_data = None

# Custom CSS
st.markdown("""
<style>
.auth-container {
    max-width: 400px;
    margin: 2rem auto;
    padding: 2rem;
    background: #f8f9fa;
    border-radius: 12px;
}
.tier-card {
    background: white;
    padding: 1.5rem;
    border-radius: 8px;
    margin: 1rem 0;
    border: 2px solid #e9ecef;
}
.tier-card.active {
    border-color: #667eea;
    background: linear-gradient(135deg, #667eea15 0%, #764ba215 100%);
}
.upgrade-button {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: white;
    padding: 0.75rem 1.5rem;
    border-radius: 8px;
    text-align: center;
    font-weight: bold;
    margin-top: 1rem;
}
</style>
""", unsafe_allow_html=True)

def show_login_form():
    """Display login form"""
    lang = st.session_state.language
    
    st.markdown(f"## {'🔐 Login to BlockGuard' if lang == 'en' else '🔐 登录BlockGuard'}")
    
    # Note: Wallet Connect temporarily disabled - requires signature verification
    # to prevent wallet address spoofing. Will be implemented with proper
    # cryptographic challenge-response in future update.
    
    # tab1, tab2 = st.tabs(["Email Login", "Wallet Connect"])
    # For now, only email/password authentication is available
    
    with st.container():
        with st.form("login_form"):
            email = st.text_input(
                "Email" if lang == 'en' else "邮箱",
                placeholder="user@example.com"
            )
            password = st.text_input(
                "Password" if lang == 'en' else "密码",
                type="password"
            )
            
            col1, col2 = st.columns(2)
            with col1:
                login_button = st.form_submit_button(
                    "Login" if lang == 'en' else "登录",
                    use_container_width=True,
                    type="primary"
                )
            with col2:
                register_link = st.form_submit_button(
                    "Register" if lang == 'en' else "注册",
                    use_container_width=True
                )
            
            if login_button:
                if email and password:
                    result = AuthSystem.login_email(email, password)
                    if result['success']:
                        st.session_state.authenticated = True
                        st.session_state.user_data = result
                        st.success("✅ " + ("Login successful!" if lang == 'en' else "登录成功！"))
                        st.rerun()
                    else:
                        st.error("❌ " + result.get('error', 'Login failed'))
                else:
                    st.error("❌ " + ("Please fill in all fields" if lang == 'en' else "请填写所有字段"))
            
            if register_link:
                st.session_state.show_register = True
                st.rerun()

def show_register_form():
    """Display registration form"""
    lang = st.session_state.language
    
    st.markdown(f"## {'📝 Create Account' if lang == 'en' else '📝 创建账户'}")
    
    with st.form("register_form"):
        username = st.text_input(
            "Username" if lang == 'en' else "用户名",
            placeholder="johndoe"
        )
        email = st.text_input(
            "Email" if lang == 'en' else "邮箱",
            placeholder="user@example.com"
        )
        password = st.text_input(
            "Password" if lang == 'en' else "密码",
            type="password",
            help="At least 8 characters, 1 uppercase, 1 lowercase, 1 number" if lang == 'en' else "至少8个字符，1个大写字母，1个小写字母，1个数字"
        )
        password_confirm = st.text_input(
            "Confirm Password" if lang == 'en' else "确认密码",
            type="password"
        )
        
        col1, col2 = st.columns(2)
        with col1:
            register_button = st.form_submit_button(
                "Create Account" if lang == 'en' else "创建账户",
                use_container_width=True,
                type="primary"
            )
        with col2:
            back_button = st.form_submit_button(
                "Back to Login" if lang == 'en' else "返回登录",
                use_container_width=True
            )
        
        if register_button:
            if not all([username, email, password, password_confirm]):
                st.error("❌ " + ("Please fill in all fields" if lang == 'en' else "请填写所有字段"))
            elif password != password_confirm:
                st.error("❌ " + ("Passwords do not match" if lang == 'en' else "密码不匹配"))
            else:
                result = AuthSystem.register_email(email, password, username)
                if result['success']:
                    st.success("🎉 " + ("Account created successfully! Please login." if lang == 'en' else "账户创建成功！请登录。"))
                    st.session_state.show_register = False
                    st.rerun()
                else:
                    st.error("❌ " + result.get('error', 'Registration failed'))
        
        if back_button:
            st.session_state.show_register = False
            st.rerun()

def show_account_dashboard():
    """Display account dashboard for logged in users"""
    lang = st.session_state.language
    user = st.session_state.user_data
    
    # Get fresh user data
    user_info = AuthSystem.get_user(user['user_id'])
    if not user_info:
        st.error("Error loading user data")
        return
    
    st.markdown(f"## {'👤 My Account' if lang == 'en' else '👤 我的账户'}")
    
    # User info card
    col1, col2 = st.columns([2, 1])
    with col1:
        st.markdown(f"### {user_info['username']}")
        if user_info.get('email'):
            st.markdown(f"📧 {user_info['email']}")
        if user_info.get('wallet_address'):
            st.markdown(f"🦊 {user_info['wallet_address'][:8]}...{user_info['wallet_address'][-6:]}")
    
    with col2:
        if st.button("🚪 " + ("Logout" if lang == 'en' else "退出登录")):
            st.session_state.authenticated = False
            st.session_state.user_data = None
            st.rerun()
    
    st.markdown("---")
    
    # Subscription tier display
    tier = user_info['subscription_tier'].upper()
    st.markdown(f"### {'📊 Subscription' if lang == 'en' else '📊 订阅'}")
    
    tier_colors = {
        'FREE': '#6c757d',
        'PRO': '#667eea',
        'BUSINESS': '#764ba2',
        'ENTERPRISE': '#f59e0b'
    }
    
    st.markdown(f"""
    <div style="background: {tier_colors.get(tier, '#6c757d')}; color: white; padding: 1rem; border-radius: 8px; text-align: center;">
        <h2 style="margin: 0; color: white;">{tier} PLAN</h2>
    </div>
    """, unsafe_allow_html=True)
    
    # Usage stats
    st.markdown(f"### {'📈 Usage This Month' if lang == 'en' else '📈 本月使用情况'}")
    
    quota_result = AuthSystem.check_daily_quota(user['user_id'], 'check')
    if quota_result['success']:
        col1, col2 = st.columns(2)
        with col1:
            st.metric(
                label="Address Checks" if lang == 'en' else "地址检查",
                value=f"{quota_result['used']}/{quota_result['limit'] if quota_result['limit'] != float('inf') else '∞'}"
            )
        
        pkg_quota = AuthSystem.check_daily_quota(user['user_id'], 'evidence_package')
        with col2:
            st.metric(
                label="Evidence Packages" if lang == 'en' else "证据包",
                value=f"{pkg_quota['used']}/{pkg_quota['limit'] if pkg_quota['limit'] != float('inf') else '∞'}"
            )
    
    st.markdown("---")
    
    # Subscription tiers comparison
    if tier == 'FREE':
        st.markdown(f"### {'⬆️ Upgrade Your Plan' if lang == 'en' else '⬆️ 升级您的计划'}")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            <div class="tier-card">
                <h3>💎 PRO - $9.99/mo</h3>
                <ul>
                    <li>✅ Unlimited address checks</li>
                    <li>✅ 5 evidence packages/month</li>
                    <li>✅ Fund flow analysis</li>
                    <li>✅ Watchlist (50 addresses)</li>
                    <li>✅ Priority support</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)
            
            if st.button("🚀 " + ("Upgrade to PRO" if lang == 'en' else "升级到PRO"), use_container_width=True):
                st.info("💳 " + ("Payment integration coming soon! Pro tier will be $9.99/month." if lang == 'en' else "支付集成即将推出！Pro套餐将为$9.99/月。"))
        
        with col2:
            st.markdown("""
            <div class="tier-card">
                <h3>🏢 BUSINESS - $49/mo</h3>
                <ul>
                    <li>✅ Everything in PRO</li>
                    <li>✅ Unlimited evidence packages</li>
                    <li>✅ API access (10K calls/mo)</li>
                    <li>✅ Bulk CSV scanning (1K addresses)</li>
                    <li>✅ Custom integrations</li>
                </ul>
            </div>
            """, unsafe_allow_html=True)
            
            if st.button("🏆 " + ("Upgrade to BUSINESS" if lang == 'en' else "升级到BUSINESS"), use_container_width=True):
                st.info("💳 " + ("Contact sales for Business tier. Email: business@blockguard.io" if lang == 'en' else "联系销售了解Business套餐。邮箱：business@blockguard.io"))
    
    elif tier == 'PRO':
        st.success("✅ " + ("You're on the PRO plan! Enjoying unlimited checks and advanced features." if lang == 'en' else "您正在使用PRO计划！享受无限检查和高级功能。"))
    
    elif tier == 'BUSINESS':
        st.success("🏆 " + ("You're on the BUSINESS plan! Full access to all features." if lang == 'en' else "您正在使用BUSINESS计划！完全访问所有功能。"))
    
    # Note: Link Wallet feature disabled - requires signature verification
    # to prevent wallet address spoofing
    # Future implementation will use Web3 signature challenge-response

# Main logic
if 'show_register' not in st.session_state:
    st.session_state.show_register = False

if st.session_state.authenticated:
    show_account_dashboard()
else:
    if st.session_state.show_register:
        show_register_form()
    else:
        show_login_form()

# Footer
st.markdown("---")
col1, col2, col3 = st.columns([1, 3, 1])
with col2:
    lang = st.session_state.language
    st.markdown(
        f"<center>{'🛡️ Secure authentication powered by BlockGuard' if lang == 'en' else '🛡️ BlockGuard提供安全认证'}</center>",
        unsafe_allow_html=True
    )
