import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np
import json
from datetime import datetime, timedelta
from utils.translations import get_text
from utils.db_operations import (
    create_alert, get_all_alerts, update_alert_status,
    delete_resolved_alerts, log_audit_event, get_next_alert_id
)

st.set_page_config(
    page_title="Alert Monitoring - BlockGuard",
    page_icon="🚨",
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

st.title(get_text("alert_monitoring_title", st.session_state.language))
st.markdown(get_text("alert_monitoring_subtitle", st.session_state.language))

# Alert system status
st.subheader(get_text("alert_system_status", st.session_state.language))

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label=get_text("active_alerts", st.session_state.language),
        value="37",
        delta="5"
    )

with col2:
    st.metric(
        label=get_text("resolved_today", st.session_state.language),
        value="23",
        delta="8"
    )

with col3:
    st.metric(
        label=get_text("avg_response_time", st.session_state.language),
        value="4.2 min",
        delta="-0.8 min",
        delta_color="inverse"
    )

with col4:
    st.metric(
        label=get_text("escalated_alerts", st.session_state.language),
        value="3",
        delta="-2",
        delta_color="inverse"
    )

# Real-time alerts dashboard
st.subheader(get_text("realtime_alerts_dashboard", st.session_state.language))

# Load alerts from database
@st.cache_data(ttl=30)
def load_alerts_from_db():
    """Load alerts from database with caching."""
    alerts = get_all_alerts()
    
    # Initialize with sample data if database is empty
    if not alerts:
        alert_types = ["high_risk_transaction", "money_laundering_pattern", "flash_loan_attack", 
                       "cross_chain_anomaly", "mixer_usage", "sanctions_violation"]
        severities = ["Critical", "High", "Medium", "Low"]
        statuses = ["New", "Investigating", "Resolved", "False Positive"]
        
        for i in range(15):
            alert_data = {
                'alert_id': get_next_alert_id(),
                'alert_type': np.random.choice(alert_types),
                'severity': np.random.choice(severities, p=[0.1, 0.3, 0.4, 0.2]),
                'address': "0x" + "".join([f"{np.random.randint(0, 16):x}" for _ in range(40)]),
                'amount': float(np.random.randint(1000, 10000000)),
                'risk_score': np.random.randint(70, 100),
                'status': np.random.choice(statuses, p=[0.4, 0.3, 0.2, 0.1]),
                'description': 'Suspicious activity detected',
                'chain': np.random.choice(['Ethereum', 'BSC', 'Arbitrum', 'Polygon', 'Solana']),
                'timestamp': datetime.now() - timedelta(hours=np.random.randint(0, 24))
            }
            create_alert(alert_data)
        alerts = get_all_alerts()
    
    return alerts

# Generate new alert function
def generate_and_save_alert():
    alert_types = ["high_risk_transaction", "money_laundering_pattern", "flash_loan_attack", 
                   "cross_chain_anomaly", "mixer_usage", "sanctions_violation"]
    severities = ["Critical", "High", "Medium", "Low"]
    
    try:
        alert_id = get_next_alert_id()
        alert_data = {
            'alert_id': alert_id,
            'alert_type': np.random.choice(alert_types),
            'severity': np.random.choice(severities, p=[0.1, 0.3, 0.4, 0.2]),
            'address': "0x" + "".join([f"{np.random.randint(0, 16):x}" for _ in range(40)]),
            'amount': float(np.random.randint(1000, 10000000)),
            'risk_score': np.random.randint(70, 100),
            'status': 'New',
            'description': 'Suspicious activity detected',
            'chain': np.random.choice(['Ethereum', 'BSC', 'Arbitrum', 'Polygon', 'Solana']),
            'timestamp': datetime.now()
        }
        create_alert(alert_data)
        log_audit_event("System", "alert_generated", f"Generated alert: {alert_id}")
        return alert_data
    except Exception as e:
        st.error(f"Failed to generate alert: {str(e)}")
        return None

# Load alerts
alerts_data = load_alerts_from_db()

# Alert controls
col1, col2, col3 = st.columns([2, 1, 1])

with col1:
    auto_refresh = st.checkbox(get_text("auto_refresh", st.session_state.language), value=True)

with col2:
    if st.button(get_text("simulate_alert", st.session_state.language)):
        generate_and_save_alert()
        load_alerts_from_db.clear()
        st.rerun()

with col3:
    clear_alerts = st.button(get_text("clear_resolved", st.session_state.language))
    if clear_alerts:
        delete_resolved_alerts()
        load_alerts_from_db.clear()
        st.rerun()

# Alert filters
st.subheader(get_text("alert_filters", st.session_state.language))

col1, col2, col3, col4 = st.columns(4)

with col1:
    severity_filter = st.multiselect(
        get_text("filter_severity", st.session_state.language),
        options=["Critical", "High", "Medium", "Low"],
        default=["Critical", "High", "Medium", "Low"]
    )

with col2:
    status_filter = st.multiselect(
        get_text("filter_status", st.session_state.language),
        options=["New", "Investigating", "Resolved", "False Positive"],
        default=["New", "Investigating"]
    )

with col3:
    chain_filter = st.multiselect(
        get_text("filter_chain", st.session_state.language),
        options=["Ethereum", "BSC", "Arbitrum", "Polygon", "Solana"],
        default=["Ethereum", "BSC", "Arbitrum", "Polygon", "Solana"]
    )

with col4:
    time_filter = st.selectbox(
        get_text("time_range", st.session_state.language),
        options=[1, 6, 24, 168],
        format_func=lambda x: f"{get_text('last', st.session_state.language)} {x} {get_text('hours', st.session_state.language)}"
    )

# Apply filters
filtered_alerts = []
time_cutoff = datetime.now() - timedelta(hours=time_filter)

for alert in alerts_data:
    if (alert['severity'] in severity_filter and 
        alert['status'] in status_filter and 
        alert['chain'] in chain_filter and 
        alert['timestamp'] >= time_cutoff):
        filtered_alerts.append(alert)

# Active alerts display
st.subheader(f"{get_text('active_alerts', st.session_state.language)} ({len(filtered_alerts)})")

for i, alert in enumerate(filtered_alerts[:10]):  # Show top 10 alerts
    severity_colors = {
        "Critical": "🔴",
        "High": "🟠", 
        "Medium": "🟡",
        "Low": "🟢"
    }
    
    severity_icon = severity_colors.get(alert['severity'], "⚪")
    
    with st.container():
        col1, col2, col3, col4, col5 = st.columns([1, 2, 2, 1, 1])
        
        with col1:
            st.markdown(f"### {severity_icon}")
            st.markdown(f"**{alert['id']}**")
        
        with col2:
            st.markdown(f"**{get_text(alert['type'], st.session_state.language)}**")
            st.markdown(f"Address: `{alert['address'][:10]}...{alert['address'][-8:]}`")
            st.markdown(f"Chain: {alert['chain']}")
        
        with col3:
            st.markdown(f"**Amount:** ${alert['amount']:,}")
            st.markdown(f"**Risk Score:** {alert['risk_score']}")
            st.markdown(f"**Status:** {alert['status']}")
        
        with col4:
            st.markdown(f"*{alert['timestamp'].strftime('%H:%M:%S')}*")
            st.markdown(f"*{alert['timestamp'].strftime('%Y-%m-%d')}*")
        
        with col5:
            if st.button(get_text("investigate", st.session_state.language), key=f"investigate_{i}"):
                try:
                    update_alert_status(alert['id'], "Investigating")
                    load_alerts_from_db.clear()
                    st.rerun()
                except Exception as e:
                    st.error(f"Failed to update alert: {str(e)}")
            
            if st.button(get_text("resolve", st.session_state.language), key=f"resolve_{i}"):
                try:
                    update_alert_status(alert['id'], "Resolved")
                    log_audit_event("System User", "alert_resolved", f"Resolved alert: {alert['id']}")
                    load_alerts_from_db.clear()
                    st.rerun()
                except Exception as e:
                    st.error(f"Failed to resolve alert: {str(e)}")
        
        if i < len(filtered_alerts[:10]) - 1:
            st.divider()

# Alert analytics
st.subheader(get_text("alert_analytics", st.session_state.language))

col1, col2 = st.columns(2)

with col1:
    # Severity distribution
    severity_counts = pd.Series([alert['severity'] for alert in filtered_alerts]).value_counts()
    
    fig_severity = px.pie(
        values=severity_counts.values,
        names=severity_counts.index,
        title=get_text("alerts_by_severity", st.session_state.language),
        color_discrete_map={
            "Critical": "#FF4B4B",
            "High": "#FF8C00", 
            "Medium": "#FFD700",
            "Low": "#32CD32"
        }
    )
    st.plotly_chart(fig_severity, use_container_width=True)

with col2:
    # Alert types distribution
    type_counts = pd.Series([alert['type'] for alert in filtered_alerts]).value_counts()
    
    fig_types = px.bar(
        x=type_counts.values,
        y=[get_text(alert_type, st.session_state.language) for alert_type in type_counts.index],
        orientation='h',
        title=get_text("alerts_by_type", st.session_state.language),
        labels={'x': get_text('count', st.session_state.language), 'y': get_text('alert_type', st.session_state.language)}
    )
    st.plotly_chart(fig_types, use_container_width=True)

# Alert timeline
st.subheader(get_text("alert_timeline", st.session_state.language))

# Create hourly alert counts
alert_times = [alert['timestamp'] for alert in alerts_data]
alert_df = pd.DataFrame({'timestamp': alert_times})
alert_df['hour'] = alert_df['timestamp'].dt.floor('H')
hourly_counts = alert_df['hour'].value_counts().sort_index()

fig_timeline = px.line(
    x=hourly_counts.index,
    y=hourly_counts.values,
    title=get_text("alerts_over_time", st.session_state.language),
    labels={'x': get_text('time', st.session_state.language), 'y': get_text('alert_count', st.session_state.language)}
)
st.plotly_chart(fig_timeline, use_container_width=True)

# Webhook configuration
st.subheader(get_text("webhook_configuration", st.session_state.language))

with st.expander(get_text("configure_webhooks", st.session_state.language)):
    
    # Webhook endpoints
    st.markdown(f"**{get_text('webhook_endpoints', st.session_state.language)}:**")
    
    col1, col2 = st.columns(2)
    
    with col1:
        slack_webhook = st.text_input(
            "Slack Webhook URL",
            placeholder="Paste your Slack Incoming Webhook URL (from Slack App settings)"
        )
        
        teams_webhook = st.text_input(
            "Microsoft Teams Webhook URL", 
            placeholder="https://outlook.office.com/webhook/..."
        )
        
        discord_webhook = st.text_input(
            "Discord Webhook URL",
            placeholder="https://discord.com/api/webhooks/..."
        )
    
    with col2:
        email_recipients = st.text_area(
            get_text("email_recipients", st.session_state.language),
            placeholder="security@company.com, compliance@company.com",
            height=100
        )
        
        sms_numbers = st.text_area(
            get_text("sms_numbers", st.session_state.language),
            placeholder="+1234567890, +1234567891",
            height=100
        )
    
    # Alert conditions
    st.markdown(f"**{get_text('alert_conditions', st.session_state.language)}:**")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        notify_critical = st.checkbox(get_text("notify_critical", st.session_state.language), value=True)
        notify_high = st.checkbox(get_text("notify_high", st.session_state.language), value=True)
    
    with col2:
        notify_medium = st.checkbox(get_text("notify_medium", st.session_state.language), value=False)
        notify_low = st.checkbox(get_text("notify_low", st.session_state.language), value=False)
    
    with col3:
        min_amount_threshold = st.number_input(
            get_text("min_amount_threshold", st.session_state.language),
            min_value=0,
            value=10000,
            step=1000
        )
    
    # Test webhook
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button(get_text("test_webhook", st.session_state.language)):
            # Simulate webhook test
            test_payload = {
                "alert_id": "ALT-TEST-001",
                "timestamp": datetime.now().isoformat(),
                "severity": "High",
                "type": "test_alert",
                "address": "0x742d35cc6639c5532fea3ad7f3a8b9c1e3c41234",
                "amount": 50000,
                "risk_score": 85,
                "message": get_text("test_alert_message", st.session_state.language)
            }
            
            st.code(json.dumps(test_payload, indent=2), language="json")
            st.success(get_text("webhook_test_sent", st.session_state.language))
    
    with col2:
        if st.button(get_text("save_webhook_config", st.session_state.language)):
            st.success(get_text("webhook_config_saved", st.session_state.language))

# SIEM Integration
st.subheader(get_text("siem_integration", st.session_state.language))

col1, col2 = st.columns(2)

with col1:
    st.markdown(f"**{get_text('supported_siem', st.session_state.language)}:**")
    siem_systems = ["Splunk", "IBM QRadar", "ArcSight", "LogRhythm", "Elastic SIEM"]
    
    for siem in siem_systems:
        col_a, col_b = st.columns([3, 1])
        with col_a:
            st.markdown(f"• {siem}")
        with col_b:
            st.checkbox("", key=f"siem_{siem.lower().replace(' ', '_')}")

with col2:
    st.markdown(f"**{get_text('integration_settings', st.session_state.language)}:**")
    
    siem_endpoint = st.text_input(
        get_text("siem_endpoint", st.session_state.language),
        placeholder="https://your-siem.company.com/api/events"
    )
    
    api_key = st.text_input(
        get_text("api_key", st.session_state.language),
        type="password",
        placeholder="your-api-key-here"
    )
    
    log_format = st.selectbox(
        get_text("log_format", st.session_state.language),
        options=["JSON", "CEF", "LEEF", "Syslog"]
    )

# Alert escalation rules
st.subheader(get_text("escalation_rules", st.session_state.language))

with st.expander(get_text("configure_escalation", st.session_state.language)):
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown(f"**{get_text('escalation_triggers', st.session_state.language)}:**")
        
        escalate_unresolved = st.checkbox(
            get_text("escalate_unresolved", st.session_state.language),
            value=True
        )
        
        unresolved_time = st.slider(
            get_text("unresolved_time_minutes", st.session_state.language),
            min_value=5,
            max_value=120,
            value=30
        )
        
        escalate_critical = st.checkbox(
            get_text("escalate_critical_immediately", st.session_state.language),
            value=True
        )
        
        escalate_volume = st.checkbox(
            get_text("escalate_high_volume", st.session_state.language),
            value=True
        )
        
        volume_threshold = st.number_input(
            get_text("volume_threshold", st.session_state.language),
            min_value=1000000,
            value=5000000,
            step=100000
        )
    
    with col2:
        st.markdown(f"**{get_text('escalation_contacts', st.session_state.language)}:**")
        
        level1_contacts = st.text_area(
            get_text("level1_contacts", st.session_state.language),
            placeholder="analyst1@company.com, analyst2@company.com"
        )
        
        level2_contacts = st.text_area(
            get_text("level2_contacts", st.session_state.language), 
            placeholder="manager@company.com, supervisor@company.com"
        )
        
        level3_contacts = st.text_area(
            get_text("level3_contacts", st.session_state.language),
            placeholder="cso@company.com, ceo@company.com"
        )
    
    if st.button(get_text("save_escalation_rules", st.session_state.language)):
        st.success(get_text("escalation_rules_saved", st.session_state.language))

# Performance metrics
st.subheader(get_text("performance_metrics", st.session_state.language))

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label=get_text("total_alerts_24h", st.session_state.language),
        value="156",
        delta="23"
    )

with col2:
    st.metric(
        label=get_text("false_positive_rate", st.session_state.language),
        value="3.2%",
        delta="-0.8%",
        delta_color="inverse"
    )

with col3:
    st.metric(
        label=get_text("avg_investigation_time", st.session_state.language),
        value="12 min",
        delta="-3 min",
        delta_color="inverse"
    )

with col4:
    st.metric(
        label=get_text("escalation_rate", st.session_state.language),
        value="8.1%",
        delta="+1.2%"
    )
