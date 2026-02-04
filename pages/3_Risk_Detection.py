import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from utils.translations import get_text

st.set_page_config(
    page_title="Risk Detection Engine - BlockGuard",
    page_icon="🔍",
    layout="wide"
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

st.title(get_text("risk_detection_title", st.session_state.language))
st.markdown(get_text("risk_detection_subtitle", st.session_state.language))

# Detection engine status
st.subheader(get_text("detection_engine_status", st.session_state.language))

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label=get_text("active_rules", st.session_state.language),
        value="147",
        delta="3"
    )

with col2:
    st.metric(
        label=get_text("ml_models_active", st.session_state.language),
        value="8",
        delta="1"
    )

with col3:
    st.metric(
        label=get_text("detection_accuracy", st.session_state.language),
        value="94.7%",
        delta="0.2%"
    )

with col4:
    st.metric(
        label=get_text("false_positive_rate", st.session_state.language),
        value="2.1%",
        delta="-0.3%",
        delta_color="inverse"
    )

# Detection scenarios
st.subheader(get_text("detection_scenarios", st.session_state.language))

# Scenario selector
scenario_options = ["money_laundering", "flash_loan_attack", "cross_chain_anomaly", "tornado_cash", "mixer_usage", "rug_pull"]
selected_scenario = st.selectbox(
    get_text("select_scenario", st.session_state.language),
    options=scenario_options,
    format_func=lambda x: get_text(x, st.session_state.language)
)

# Scenario demonstration
if st.button(get_text("run_detection", st.session_state.language), type="primary"):
    
    # Generate scenario-specific data
    if selected_scenario == "money_laundering":
        st.subheader(get_text("money_laundering_detection", st.session_state.language))
        
        # Simulated money laundering pattern
        laundering_steps = [
            {
                'step': 1,
                'description': get_text("placement_phase", st.session_state.language),
                'addresses': ['0xA1B2C3...', '0xD4E5F6...', '0x789ABC...'],
                'amount': 100000,
                'risk_indicators': [get_text("large_cash_deposit", st.session_state.language), get_text("structured_transactions", st.session_state.language)],
                'confidence': 85
            },
            {
                'step': 2,
                'description': get_text("layering_phase", st.session_state.language),
                'addresses': ['0x123DEF...', '0x456GHI...', '0x789JKL...', '0xABCMNO...'],
                'amount': 95000,
                'risk_indicators': [get_text("rapid_transfers", st.session_state.language), get_text("mixer_interaction", st.session_state.language), get_text("cross_chain_bridge", st.session_state.language)],
                'confidence': 92
            },
            {
                'step': 3,
                'description': get_text("integration_phase", st.session_state.language),
                'addresses': ['0xPQRST...', '0xUVWXY...'],
                'amount': 88000,
                'risk_indicators': [get_text("defi_interaction", st.session_state.language), get_text("legitimate_exchange", st.session_state.language)],
                'confidence': 78
            }
        ]
        
        for step_data in laundering_steps:
            with st.expander(f"{get_text('step', st.session_state.language)} {step_data['step']}: {step_data['description']}"):
                col1, col2 = st.columns(2)
                
                with col1:
                    st.markdown(f"**{get_text('involved_addresses', st.session_state.language)}:**")
                    for addr in step_data['addresses']:
                        st.code(addr)
                    
                    st.markdown(f"**{get_text('amount_processed', st.session_state.language)}:** ${step_data['amount']:,}")
                    st.markdown(f"**{get_text('confidence_level', st.session_state.language)}:** {step_data['confidence']}%")
                
                with col2:
                    st.markdown(f"**{get_text('risk_indicators', st.session_state.language)}:**")
                    for indicator in step_data['risk_indicators']:
                        st.markdown(f"• {indicator}")
        
        # Overall assessment
        st.error(get_text("money_laundering_detected", st.session_state.language))
        
    elif selected_scenario == "flash_loan_attack":
        st.subheader(get_text("flash_loan_attack_detection", st.session_state.language))
        
        # Flash loan attack timeline
        attack_timeline = pd.DataFrame([
            {'time': '12:34:01', 'action': get_text("flash_loan_borrow", st.session_state.language), 'amount': 10000000, 'protocol': 'Aave'},
            {'time': '12:34:02', 'action': get_text("price_manipulation", st.session_state.language), 'amount': 10000000, 'protocol': 'Uniswap'},
            {'time': '12:34:03', 'action': get_text("arbitrage_execution", st.session_state.language), 'amount': 12500000, 'protocol': 'SushiSwap'},
            {'time': '12:34:04', 'action': get_text("flash_loan_repay", st.session_state.language), 'amount': 10000000, 'protocol': 'Aave'},
            {'time': '12:34:05', 'action': get_text("profit_extraction", st.session_state.language), 'amount': 2500000, 'protocol': 'External'}
        ])
        
        st.dataframe(attack_timeline, use_container_width=True)
        
        # Attack metrics
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric(get_text("attack_duration", st.session_state.language), "4 seconds")
        
        with col2:
            st.metric(get_text("profit_extracted", st.session_state.language), "$2,500,000")
        
        with col3:
            st.metric(get_text("detection_time", st.session_state.language), "1.2 seconds")
        
        st.warning(get_text("flash_loan_attack_detected", st.session_state.language))
        
    elif selected_scenario == "cross_chain_anomaly":
        st.subheader(get_text("cross_chain_anomaly_detection", st.session_state.language))
        
        # Cross-chain flow data
        cross_chain_data = pd.DataFrame([
            {'from_chain': 'Ethereum', 'to_chain': 'BSC', 'amount': 500000, 'bridge': 'Binance Bridge', 'risk_score': 75},
            {'from_chain': 'BSC', 'to_chain': 'Polygon', 'amount': 480000, 'bridge': 'Polygon Bridge', 'risk_score': 82},
            {'from_chain': 'Polygon', 'to_chain': 'Arbitrum', 'amount': 460000, 'bridge': 'Hop Protocol', 'risk_score': 88},
            {'from_chain': 'Arbitrum', 'to_chain': 'Optimism', 'amount': 440000, 'bridge': 'Synapse', 'risk_score': 91}
        ])
        
        # Visualize cross-chain flow
        fig = px.line(
            cross_chain_data, 
            x=range(len(cross_chain_data)), 
            y='amount',
            title=get_text("cross_chain_amount_flow", st.session_state.language),
            labels={'x': get_text("bridge_sequence", st.session_state.language), 'amount': get_text("amount_usd", st.session_state.language)}
        )
        st.plotly_chart(fig, use_container_width=True)
        
        # Risk escalation
        fig_risk = px.line(
            cross_chain_data,
            x=range(len(cross_chain_data)),
            y='risk_score',
            title=get_text("risk_score_escalation", st.session_state.language),
            labels={'x': get_text("bridge_sequence", st.session_state.language), 'risk_score': get_text("risk_score", st.session_state.language)}
        )
        fig_risk.add_hline(y=70, line_dash="dash", line_color="red", annotation_text=get_text("high_risk_threshold", st.session_state.language))
        st.plotly_chart(fig_risk, use_container_width=True)
        
        st.dataframe(cross_chain_data, use_container_width=True)
        st.error(get_text("cross_chain_anomaly_detected", st.session_state.language))

# Machine Learning Models Performance
st.subheader(get_text("ml_models_performance", st.session_state.language))

models_data = pd.DataFrame([
    {'model': get_text("gnn_model", st.session_state.language), 'accuracy': 94.2, 'precision': 91.8, 'recall': 88.5, 'f1_score': 90.1},
    {'model': get_text("transformer_model", st.session_state.language), 'accuracy': 92.7, 'precision': 89.3, 'recall': 91.2, 'f1_score': 90.2},
    {'model': get_text("anomaly_detector", st.session_state.language), 'accuracy': 89.1, 'precision': 86.7, 'recall': 89.8, 'f1_score': 88.2},
    {'model': get_text("pattern_matcher", st.session_state.language), 'accuracy': 96.5, 'precision': 94.1, 'recall': 92.3, 'f1_score': 93.2}
])

fig_models = px.bar(
    models_data.melt(id_vars='model', var_name='metric', value_name='score'),
    x='model',
    y='score',
    color='metric',
    barmode='group',
    title=get_text("model_performance_comparison", st.session_state.language),
    labels={'score': get_text("performance_score", st.session_state.language), 'model': get_text("model_type", st.session_state.language)}
)
st.plotly_chart(fig_models, use_container_width=True)

# Real-time detection feed
st.subheader(get_text("realtime_detection_feed", st.session_state.language))

# Simulate real-time detections
if 'detection_feed' not in st.session_state:
    st.session_state.detection_feed = []

def generate_detection():
    detection_types = ["money_laundering", "flash_loan_attack", "mixer_usage", "rug_pull", "phishing"]
    detection = {
        'timestamp': datetime.now(),
        'type': np.random.choice(detection_types),
        'address': "0x" + "".join([f"{np.random.randint(0, 16):x}" for _ in range(40)]),
        'risk_score': np.random.randint(70, 100),
        'confidence': np.random.randint(80, 99),
        'amount': np.random.randint(10000, 10000000)
    }
    return detection

col1, col2 = st.columns([3, 1])

with col2:
    if st.button(get_text("simulate_detection", st.session_state.language)):
        new_detection = generate_detection()
        st.session_state.detection_feed.insert(0, new_detection)
        if len(st.session_state.detection_feed) > 10:
            st.session_state.detection_feed = st.session_state.detection_feed[:10]

with col1:
    auto_refresh = st.checkbox(get_text("auto_refresh", st.session_state.language))

if auto_refresh:
    import time
    time.sleep(2)  # Simulate auto-refresh
    if np.random.random() > 0.7:  # 30% chance of new detection
        new_detection = generate_detection()
        st.session_state.detection_feed.insert(0, new_detection)
        if len(st.session_state.detection_feed) > 10:
            st.session_state.detection_feed = st.session_state.detection_feed[:10]
        st.rerun()

# Display detection feed
if st.session_state.detection_feed:
    for i, detection in enumerate(st.session_state.detection_feed):
        with st.container():
            severity_icon = "🔴" if detection['risk_score'] >= 90 else "🟡" if detection['risk_score'] >= 70 else "🟢"
            
            col1, col2, col3, col4 = st.columns([1, 3, 2, 2])
            
            with col1:
                st.markdown(f"### {severity_icon}")
            
            with col2:
                st.markdown(f"**{get_text(detection['type'], st.session_state.language)}**")
                st.markdown(f"`{detection['address'][:10]}...{detection['address'][-8:]}`")
            
            with col3:
                st.markdown(f"**{get_text('risk_score', st.session_state.language)}:** {detection['risk_score']}")
                st.markdown(f"**{get_text('confidence', st.session_state.language)}:** {detection['confidence']}%")
            
            with col4:
                st.markdown(f"**${detection['amount']:,}**")
                st.markdown(f"*{detection['timestamp'].strftime('%H:%M:%S')}*")
            
            if i < len(st.session_state.detection_feed) - 1:
                st.divider()
else:
    st.info(get_text("no_recent_detections", st.session_state.language))

# Detection rules configuration
st.subheader(get_text("detection_rules_config", st.session_state.language))

with st.expander(get_text("configure_rules", st.session_state.language)):
    col1, col2 = st.columns(2)
    
    with col1:
        money_laundering_threshold = st.slider(
            get_text("money_laundering_threshold", st.session_state.language),
            min_value=50,
            max_value=100,
            value=75
        )
        
        flash_loan_threshold = st.slider(
            get_text("flash_loan_threshold", st.session_state.language),
            min_value=60,
            max_value=100,
            value=80
        )
        
        mixer_threshold = st.slider(
            get_text("mixer_threshold", st.session_state.language),
            min_value=40,
            max_value=100,
            value=65
        )
    
    with col2:
        min_amount_alert = st.number_input(
            get_text("min_amount_alert", st.session_state.language),
            min_value=1000,
            max_value=1000000,
            value=10000,
            step=1000
        )
        
        time_window_analysis = st.selectbox(
            get_text("analysis_time_window", st.session_state.language),
            options=[5, 15, 30, 60],
            format_func=lambda x: f"{x} {get_text('minutes', st.session_state.language)}"
        )
        
        enable_ml_models = st.checkbox(
            get_text("enable_ml_models", st.session_state.language),
            value=True
        )
    
    if st.button(get_text("save_configuration", st.session_state.language)):
        st.success(get_text("configuration_saved", st.session_state.language))
