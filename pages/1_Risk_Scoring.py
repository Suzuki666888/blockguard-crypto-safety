import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from utils.translations import get_text
from utils.risk_engine import RiskEngine

st.set_page_config(
    page_title="Risk Scoring - BlockGuard",
    page_icon="⚠️",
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

st.title(get_text("risk_scoring_title", st.session_state.language))
st.markdown(get_text("risk_scoring_subtitle", st.session_state.language))

# Address input section
col1, col2 = st.columns([3, 1])

with col1:
    address_input = st.text_input(
        get_text("enter_address", st.session_state.language),
        placeholder="0x742d35cc6639c5532fea3ad7f3a8b9c1e3c41234",
        help=get_text("address_help", st.session_state.language)
    )

with col2:
    st.markdown("<br>", unsafe_allow_html=True)
    analyze_button = st.button(get_text("analyze", st.session_state.language), type="primary")

if address_input and analyze_button:
    # Initialize risk engine
    risk_engine = RiskEngine()
    
    # Generate risk analysis
    risk_data = risk_engine.analyze_address(address_input)
    
    # Risk Score Display
    st.subheader(get_text("risk_assessment", st.session_state.language))
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        # Risk score gauge
        fig_gauge = go.Figure(go.Indicator(
            mode="gauge+number+delta",
            value=risk_data['risk_score'],
            domain={'x': [0, 1], 'y': [0, 1]},
            title={'text': get_text("risk_score", st.session_state.language)},
            delta={'reference': 50},
            gauge={
                'axis': {'range': [None, 100]},
                'bar': {'color': "darkblue"},
                'steps': [
                    {'range': [0, 40], 'color': "lightgreen"},
                    {'range': [40, 70], 'color': "yellow"},
                    {'range': [70, 100], 'color': "red"}
                ],
                'threshold': {
                    'line': {'color': "red", 'width': 4},
                    'thickness': 0.75,
                    'value': 90
                }
            }
        ))
        fig_gauge.update_layout(height=300)
        st.plotly_chart(fig_gauge, use_container_width=True)
    
    with col2:
        risk_level = get_text("high_risk", st.session_state.language) if risk_data['risk_score'] >= 70 else \
                    get_text("medium_risk", st.session_state.language) if risk_data['risk_score'] >= 40 else \
                    get_text("low_risk", st.session_state.language)
        
        risk_color = "🔴" if risk_data['risk_score'] >= 70 else "🟡" if risk_data['risk_score'] >= 40 else "🟢"
        
        st.markdown(f"### {risk_color} {risk_level}")
        st.markdown(f"**{get_text('confidence', st.session_state.language)}:** {risk_data['confidence']:.1f}%")
        st.markdown(f"**{get_text('last_activity', st.session_state.language)}:** {risk_data['last_activity']}")
        st.markdown(f"**{get_text('transaction_count', st.session_state.language)}:** {risk_data['transaction_count']:,}")
        st.markdown(f"**{get_text('total_volume', st.session_state.language)}:** ${risk_data['total_volume']:,.2f}")
    
    with col3:
        # Risk factors breakdown
        st.markdown(f"**{get_text('risk_factors', st.session_state.language)}:**")
        for factor, score in risk_data['risk_factors'].items():
            factor_text = get_text(factor, st.session_state.language)
            bar_color = "🔴" if score >= 70 else "🟡" if score >= 40 else "🟢"
            st.markdown(f"{bar_color} {factor_text}: {score}")
    
    # Detailed Risk Analysis
    st.subheader(get_text("detailed_analysis", st.session_state.language))
    
    # Risk factor details
    risk_factors_df = pd.DataFrame([
        {
            'factor': get_text('mixing_pattern', st.session_state.language),
            'score': risk_data['risk_factors']['mixing_pattern'],
            'evidence': get_text('mixing_evidence', st.session_state.language),
            'severity': get_text('high', st.session_state.language) if risk_data['risk_factors']['mixing_pattern'] >= 70 else get_text('medium', st.session_state.language) if risk_data['risk_factors']['mixing_pattern'] >= 40 else get_text('low', st.session_state.language)
        },
        {
            'factor': get_text('blacklist_connection', st.session_state.language),
            'score': risk_data['risk_factors']['blacklist_connection'],
            'evidence': get_text('blacklist_evidence', st.session_state.language),
            'severity': get_text('high', st.session_state.language) if risk_data['risk_factors']['blacklist_connection'] >= 70 else get_text('medium', st.session_state.language) if risk_data['risk_factors']['blacklist_connection'] >= 40 else get_text('low', st.session_state.language)
        },
        {
            'factor': get_text('velocity_anomaly', st.session_state.language),
            'score': risk_data['risk_factors']['velocity_anomaly'],
            'evidence': get_text('velocity_evidence', st.session_state.language),
            'severity': get_text('high', st.session_state.language) if risk_data['risk_factors']['velocity_anomaly'] >= 70 else get_text('medium', st.session_state.language) if risk_data['risk_factors']['velocity_anomaly'] >= 40 else get_text('low', st.session_state.language)
        },
        {
            'factor': get_text('geographic_risk', st.session_state.language),
            'score': risk_data['risk_factors']['geographic_risk'],
            'evidence': get_text('geographic_evidence', st.session_state.language),
            'severity': get_text('high', st.session_state.language) if risk_data['risk_factors']['geographic_risk'] >= 70 else get_text('medium', st.session_state.language) if risk_data['risk_factors']['geographic_risk'] >= 40 else get_text('low', st.session_state.language)
        }
    ])
    
    # Color code the dataframe
    def color_severity(val):
        if val == get_text('high', st.session_state.language):
            return 'background-color: #ffebee'
        elif val == get_text('medium', st.session_state.language):
            return 'background-color: #fff9c4'
        else:
            return 'background-color: #e8f5e8'
    
    styled_df = risk_factors_df.style.applymap(color_severity, subset=['severity'])
    st.dataframe(styled_df, use_container_width=True)
    
    # Transaction Pattern Analysis
    st.subheader(get_text("transaction_patterns", st.session_state.language))
    
    # Generate sample transaction data
    dates = pd.date_range(start=datetime.now()-timedelta(days=30), end=datetime.now(), freq='D')
    transaction_data = []
    
    for date in dates:
        transaction_data.append({
            'date': date,
            'transactions': np.random.poisson(10),
            'volume': np.random.lognormal(8, 1),
            'risk_score': np.random.beta(2, 5) * 100
        })
    
    tx_df = pd.DataFrame(transaction_data)
    
    col1, col2 = st.columns(2)
    
    with col1:
        fig_volume = px.line(
            tx_df, 
            x='date', 
            y='volume',
            title=get_text('daily_volume', st.session_state.language),
            labels={'volume': get_text('volume_usd', st.session_state.language), 'date': get_text('date', st.session_state.language)}
        )
        st.plotly_chart(fig_volume, use_container_width=True)
    
    with col2:
        fig_risk = px.line(
            tx_df, 
            x='date', 
            y='risk_score',
            title=get_text('daily_risk_trend', st.session_state.language),
            labels={'risk_score': get_text('risk_score', st.session_state.language), 'date': get_text('date', st.session_state.language)}
        )
        fig_risk.add_hline(y=70, line_dash="dash", line_color="red", annotation_text=get_text('high_risk_threshold', st.session_state.language))
        fig_risk.add_hline(y=40, line_dash="dash", line_color="orange", annotation_text=get_text('medium_risk_threshold', st.session_state.language))
        st.plotly_chart(fig_risk, use_container_width=True)
    
    # Compliance Actions
    st.subheader(get_text("recommended_actions", st.session_state.language))
    
    if risk_data['risk_score'] >= 70:
        st.error(get_text("high_risk_action", st.session_state.language))
        st.markdown("- " + get_text("freeze_recommendation", st.session_state.language))
        st.markdown("- " + get_text("investigation_recommendation", st.session_state.language))
        st.markdown("- " + get_text("sar_recommendation", st.session_state.language))
    elif risk_data['risk_score'] >= 40:
        st.warning(get_text("medium_risk_action", st.session_state.language))
        st.markdown("- " + get_text("enhanced_monitoring", st.session_state.language))
        st.markdown("- " + get_text("additional_verification", st.session_state.language))
    else:
        st.success(get_text("low_risk_action", st.session_state.language))
        st.markdown("- " + get_text("normal_processing", st.session_state.language))

# Batch Analysis Section
st.markdown("---")
st.subheader(get_text("batch_analysis", st.session_state.language))

uploaded_file = st.file_uploader(
    get_text("upload_addresses", st.session_state.language),
    type=['csv', 'txt'],
    help=get_text("upload_help", st.session_state.language)
)

if uploaded_file is not None:
    if uploaded_file.type == "text/csv":
        addresses_df = pd.read_csv(uploaded_file)
    else:
        content = uploaded_file.read().decode('utf-8')
        addresses = [addr.strip() for addr in content.split('\n') if addr.strip()]
        addresses_df = pd.DataFrame({'address': addresses})
    
    if st.button(get_text("analyze_batch", st.session_state.language)):
        # Simulate batch analysis
        risk_engine = RiskEngine()
        batch_results = []
        
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        for i, address in enumerate(addresses_df['address'].head(100)):  # Limit to 100 for demo
            risk_data = risk_engine.analyze_address(address)
            batch_results.append({
                'address': f"{address[:10]}...{address[-8:]}" if len(address) > 18 else address,
                'risk_score': risk_data['risk_score'],
                'risk_level': get_text("high_risk", st.session_state.language) if risk_data['risk_score'] >= 70 else get_text("medium_risk", st.session_state.language) if risk_data['risk_score'] >= 40 else get_text("low_risk", st.session_state.language),
                'confidence': risk_data['confidence']
            })
            
            progress_bar.progress((i + 1) / min(len(addresses_df), 100))
            status_text.text(f"{get_text('processing', st.session_state.language)} {i+1}/{min(len(addresses_df), 100)}")
        
        status_text.text(get_text("analysis_complete", st.session_state.language))
        
        batch_df = pd.DataFrame(batch_results)
        
        # Display results
        col1, col2, col3 = st.columns(3)
        
        with col1:
            high_risk_count = len(batch_df[batch_df['risk_score'] >= 70])
            st.metric(get_text("high_risk_addresses", st.session_state.language), high_risk_count)
        
        with col2:
            medium_risk_count = len(batch_df[(batch_df['risk_score'] >= 40) & (batch_df['risk_score'] < 70)])
            st.metric(get_text("medium_risk_addresses", st.session_state.language), medium_risk_count)
        
        with col3:
            low_risk_count = len(batch_df[batch_df['risk_score'] < 40])
            st.metric(get_text("low_risk_addresses", st.session_state.language), low_risk_count)
        
        st.dataframe(batch_df, use_container_width=True)
