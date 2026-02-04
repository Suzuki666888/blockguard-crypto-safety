import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from utils.translations import get_text
from utils.compliance_tools import ComplianceTools
from utils.db_operations import create_sar, get_all_sars, log_audit_event, get_next_sar_id

st.set_page_config(
    page_title="Compliance Reports - BlockGuard",
    page_icon="📋",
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

st.title(get_text("compliance_reports_title", st.session_state.language))
st.markdown(get_text("compliance_reports_subtitle", st.session_state.language))

# Initialize compliance tools
compliance_tools = ComplianceTools()

# Load SARs from database (define function early for cache clearing)
@st.cache_data(ttl=60)
def load_sars_from_db():
    """Load SARs from database with caching."""
    sars_df = get_all_sars()
    
    # Initialize with sample data if database is empty
    if sars_df.empty:
        for i in range(10):
            sar_id = get_next_sar_id()
            status_options = ["pending", "submitted", "under_review", "closed"]
            priority_options = ["high", "medium", "low"]
            
            sar_data = {
                'sar_id': sar_id,
                'subject_address': "0x" + "".join([f"{np.random.randint(0, 16):x}" for _ in range(40)]),
                'activity_type': np.random.choice(["money_laundering", "fraud", "sanctions_violation"]),
                'amount': float(np.random.randint(10000, 10000000)),
                'status': np.random.choice(status_options),
                'priority': np.random.choice(priority_options),
                'detection_method': 'automated_monitoring',
                'description': 'Suspicious activity detected',
                'incident_date': datetime.now() - timedelta(days=np.random.randint(0, 30)),
                'created_date': datetime.now() - timedelta(days=np.random.randint(0, 30)),
                'due_date': datetime.now() + timedelta(days=np.random.randint(1, 14)),
                'case_id': None,
                'report_content': None
            }
            create_sar(sar_data)
        sars_df = get_all_sars()
    
    return sars_df

# Compliance dashboard metrics
st.subheader(get_text("compliance_dashboard", st.session_state.language))

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label=get_text("pending_sars", st.session_state.language),
        value="12",
        delta="3"
    )

with col2:
    st.metric(
        label=get_text("completed_investigations", st.session_state.language),
        value="47",
        delta="8"
    )

with col3:
    st.metric(
        label=get_text("compliance_score", st.session_state.language),
        value="96.2%",
        delta="1.1%"
    )

with col4:
    st.metric(
        label=get_text("regulatory_filings", st.session_state.language),
        value="23",
        delta="4"
    )

# SAR Generation Section
st.subheader(get_text("sar_generation", st.session_state.language))

# SAR form inputs
with st.form("sar_form"):
    col1, col2 = st.columns(2)
    
    with col1:
        subject_address = st.text_input(
            get_text("subject_address", st.session_state.language),
            placeholder="0x742d35cc6639c5532fea3ad7f3a8b9c1e3c41234"
        )
        
        suspicious_activity = st.selectbox(
            get_text("suspicious_activity_type", st.session_state.language),
            options=[
                "money_laundering",
                "terrorist_financing", 
                "fraud",
                "sanctions_violation",
                "other_suspicious_activity"
            ],
            format_func=lambda x: get_text(x, st.session_state.language)
        )
        
        transaction_amount = st.number_input(
            get_text("transaction_amount", st.session_state.language),
            min_value=0.0,
            value=100000.0,
            step=1000.0
        )
    
    with col2:
        incident_date = st.date_input(
            get_text("incident_date", st.session_state.language),
            value=datetime.now().date()
        )
        
        detection_method = st.selectbox(
            get_text("detection_method", st.session_state.language),
            options=["automated_monitoring", "manual_review", "customer_report", "law_enforcement"],
            format_func=lambda x: get_text(x, st.session_state.language)
        )
        
        priority_level = st.selectbox(
            get_text("priority_level", st.session_state.language),
            options=["high", "medium", "low"],
            format_func=lambda x: get_text(f"priority_{x}", st.session_state.language)
        )
    
    description = st.text_area(
        get_text("incident_description", st.session_state.language),
        height=100,
        placeholder=get_text("description_placeholder", st.session_state.language)
    )
    
    generate_sar = st.form_submit_button(get_text("generate_sar", st.session_state.language), type="primary")

# Display last generated SAR if available
if 'last_sar_report' in st.session_state and 'last_sar_id' in st.session_state:
    st.success(f"{get_text('sar_generated', st.session_state.language)}: {st.session_state.last_sar_id}")
    with st.expander(get_text("view_sar_report", st.session_state.language), expanded=True):
        st.markdown(st.session_state.last_sar_report)
    # Clear after displaying
    del st.session_state.last_sar_report
    del st.session_state.last_sar_id

if generate_sar and subject_address:
    try:
        # Generate SAR ID first
        sar_id = get_next_sar_id()
        
        # Generate SAR report with the ID
        sar_report = compliance_tools.generate_sar_report(
            subject_address, suspicious_activity, transaction_amount, 
            incident_date, detection_method, description, st.session_state.language,
            report_id=sar_id
        )
        
        # Save to database
        sar_data = {
            'sar_id': sar_id,
            'subject_address': subject_address,
            'activity_type': suspicious_activity,
            'amount': float(transaction_amount),
            'status': 'pending',
            'priority': priority_level,
            'detection_method': detection_method,
            'description': description,
            'incident_date': datetime.combine(incident_date, datetime.min.time()),
            'created_date': datetime.now(),
            'due_date': datetime.now() + timedelta(days=14),
            'case_id': None,
            'report_content': sar_report
        }
        create_sar(sar_data)
        log_audit_event("System User", "sar_created", f"Created SAR: {sar_id}")
        load_sars_from_db.clear()
        
        # Store SAR report in session state for display after rerun
        st.session_state.last_sar_report = sar_report
        st.session_state.last_sar_id = sar_id
        st.rerun()
    except Exception as e:
        st.error(f"Failed to generate SAR: {str(e)}")

# Recent SARs table
st.subheader(get_text("recent_sars", st.session_state.language))

# Load SARs data
sars_df = load_sars_from_db()

# Filter options
col1, col2, col3 = st.columns(3)

with col1:
    status_filter = st.selectbox(
        get_text("filter_by_status", st.session_state.language),
        options=["all", "pending", "submitted", "under_review", "closed"],
        format_func=lambda x: get_text(f"status_{x}", st.session_state.language) if x != "all" else get_text("all", st.session_state.language)
    )

with col2:
    priority_filter = st.selectbox(
        get_text("filter_by_priority", st.session_state.language),
        options=["all", "high", "medium", "low"],
        format_func=lambda x: get_text(f"priority_{x}", st.session_state.language) if x != "all" else get_text("all", st.session_state.language)
    )

with col3:
    date_range = st.selectbox(
        get_text("date_range", st.session_state.language),
        options=[7, 30, 90, 365],
        format_func=lambda x: f"{get_text('last', st.session_state.language)} {x} {get_text('days', st.session_state.language)}"
    )

# Apply filters
filtered_sars = sars_df.copy()

if status_filter != "all":
    filtered_sars = filtered_sars[filtered_sars['status'] == status_filter]

if priority_filter != "all":
    filtered_sars = filtered_sars[filtered_sars['priority'] == priority_filter]

date_cutoff = datetime.now() - timedelta(days=date_range)
filtered_sars = filtered_sars[filtered_sars['created_date'] >= date_cutoff]

# Format display
display_sars = filtered_sars.copy()
display_sars['subject_address'] = display_sars['subject_address'].apply(lambda x: f"{x[:10]}...{x[-8:]}")
display_sars['amount'] = display_sars['amount'].apply(lambda x: f"${x:,}")
display_sars['created_date'] = display_sars['created_date'].dt.strftime('%Y-%m-%d')
display_sars['due_date'] = display_sars['due_date'].dt.strftime('%Y-%m-%d')
display_sars['activity_type'] = display_sars['activity_type'].apply(lambda x: get_text(x, st.session_state.language))
display_sars['status'] = display_sars['status'].apply(lambda x: get_text(f"status_{x}", st.session_state.language))
display_sars['priority'] = display_sars['priority'].apply(lambda x: get_text(f"priority_{x}", st.session_state.language))

# Color code by priority and status
def highlight_priority(row):
    if row['priority'] == get_text('priority_high', st.session_state.language):
        return ['background-color: #ffebee'] * len(row)
    elif row['priority'] == get_text('priority_medium', st.session_state.language):
        return ['background-color: #fff9c4'] * len(row)
    else:
        return ['background-color: #e8f5e8'] * len(row)

styled_sars = display_sars.style.apply(highlight_priority, axis=1)
st.dataframe(styled_sars, use_container_width=True)

# Compliance analytics
st.subheader(get_text("compliance_analytics", st.session_state.language))

col1, col2 = st.columns(2)

with col1:
    # SAR status distribution
    status_dist = sars_df['status'].value_counts()
    fig_status = px.pie(
        values=status_dist.values,
        names=[get_text(f"status_{status}", st.session_state.language) for status in status_dist.index],
        title=get_text("sar_status_distribution", st.session_state.language),
        color_discrete_sequence=px.colors.qualitative.Set3
    )
    st.plotly_chart(fig_status, use_container_width=True)

with col2:
    # Activity type distribution  
    activity_dist = sars_df['activity_type'].value_counts()
    fig_activity = px.bar(
        x=[get_text(activity, st.session_state.language) for activity in activity_dist.index],
        y=activity_dist.values,
        title=get_text("suspicious_activity_types", st.session_state.language),
        labels={'x': get_text('activity_type', st.session_state.language), 'y': get_text('count', st.session_state.language)}
    )
    st.plotly_chart(fig_activity, use_container_width=True)

# Monthly SAR trend
st.subheader(get_text("monthly_sar_trend", st.session_state.language))

# Generate monthly data
months = pd.date_range(start='2024-01-01', end='2024-12-31', freq='M')
monthly_sars = pd.DataFrame({
    'month': months,
    'sar_count': np.random.poisson(15, len(months)),
    'amount_total': np.random.lognormal(15, 0.5, len(months))
})

fig_trend = px.line(
    monthly_sars,
    x='month',
    y='sar_count',
    title=get_text("monthly_sar_filings", st.session_state.language),
    labels={'sar_count': get_text('sar_count', st.session_state.language), 'month': get_text('month', st.session_state.language)}
)
st.plotly_chart(fig_trend, use_container_width=True)

# Audit Log Section
st.subheader(get_text("audit_log", st.session_state.language))

# Generate sample audit log
audit_data = []
actions = ["sar_created", "case_updated", "report_generated", "user_login", "configuration_changed"]
users = ["compliance_officer_1", "analyst_2", "manager_3", "auditor_4"]

for i in range(50):
    audit_data.append({
        'timestamp': datetime.now() - timedelta(hours=np.random.randint(0, 168)),
        'user': np.random.choice(users),
        'action': np.random.choice(actions),
        'details': get_text(f"audit_{np.random.choice(actions)}", st.session_state.language),
        'ip_address': f"192.168.{np.random.randint(1, 255)}.{np.random.randint(1, 255)}",
        'status': np.random.choice(["success", "failed", "warning"])
    })

audit_df = pd.DataFrame(audit_data).sort_values('timestamp', ascending=False)

# Audit log filters
col1, col2, col3 = st.columns(3)

with col1:
    audit_user_filter = st.selectbox(
        get_text("filter_by_user", st.session_state.language),
        options=["all"] + users
    )

with col2:
    audit_action_filter = st.selectbox(
        get_text("filter_by_action", st.session_state.language),
        options=["all"] + actions,
        format_func=lambda x: get_text(f"audit_{x}", st.session_state.language) if x != "all" else get_text("all", st.session_state.language)
    )

with col3:
    audit_hours = st.selectbox(
        get_text("time_range", st.session_state.language),
        options=[24, 168, 720, 8760],
        format_func=lambda x: f"{get_text('last', st.session_state.language)} {x} {get_text('hours', st.session_state.language)}"
    )

# Apply audit filters
filtered_audit = audit_df.copy()

if audit_user_filter != "all":
    filtered_audit = filtered_audit[filtered_audit['user'] == audit_user_filter]

if audit_action_filter != "all":
    filtered_audit = filtered_audit[filtered_audit['action'] == audit_action_filter]

audit_time_cutoff = datetime.now() - timedelta(hours=audit_hours)
filtered_audit = filtered_audit[filtered_audit['timestamp'] >= audit_time_cutoff]

# Format audit display
display_audit = filtered_audit.head(20).copy()
display_audit['timestamp'] = display_audit['timestamp'].dt.strftime('%Y-%m-%d %H:%M:%S')
display_audit['action'] = display_audit['action'].apply(lambda x: get_text(f"audit_{x}", st.session_state.language))

st.dataframe(display_audit, use_container_width=True)

# Export functionality
st.subheader(get_text("export_reports", st.session_state.language))

col1, col2, col3, col4 = st.columns(4)

with col1:
    if st.button(get_text("export_sars", st.session_state.language)):
        csv = filtered_sars.to_csv(index=False)
        st.download_button(
            label=get_text("download_csv", st.session_state.language),
            data=csv,
            file_name=f"sars_report_{datetime.now().strftime('%Y%m%d')}.csv",
            mime="text/csv"
        )

with col2:
    if st.button(get_text("export_audit_log", st.session_state.language)):
        csv = filtered_audit.to_csv(index=False)
        st.download_button(
            label=get_text("download_csv", st.session_state.language),
            data=csv,
            file_name=f"audit_log_{datetime.now().strftime('%Y%m%d')}.csv",
            mime="text/csv"
        )

with col3:
    if st.button(get_text("generate_compliance_summary", st.session_state.language)):
        summary = compliance_tools.generate_compliance_summary(sars_df, st.session_state.language)
        st.download_button(
            label=get_text("download_summary", st.session_state.language),
            data=summary,
            file_name=f"compliance_summary_{datetime.now().strftime('%Y%m%d')}.txt",
            mime="text/plain"
        )

with col4:
    if st.button(get_text("schedule_report", st.session_state.language)):
        st.info(get_text("report_scheduled", st.session_state.language))
