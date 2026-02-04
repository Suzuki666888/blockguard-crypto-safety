import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from utils.translations import get_text
from utils.db_operations import (
    create_case, get_all_cases, update_case_status,
    update_case_evidence_count, log_audit_event, get_next_case_id
)

st.set_page_config(
    page_title="Case Management - BlockGuard",
    page_icon="📁",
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

st.title(get_text("case_management_title", st.session_state.language))
st.markdown(get_text("case_management_subtitle", st.session_state.language))

# Case management dashboard
st.subheader(get_text("case_dashboard", st.session_state.language))

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label=get_text("active_cases", st.session_state.language),
        value="24",
        delta="3"
    )

with col2:
    st.metric(
        label=get_text("cases_closed_today", st.session_state.language),
        value="7",
        delta="2"
    )

with col3:
    st.metric(
        label=get_text("avg_case_resolution", st.session_state.language),
        value="3.2 days",
        delta="-0.5 days",
        delta_color="inverse"
    )

with col4:
    st.metric(
        label=get_text("evidence_items_collected", st.session_state.language),
        value="186",
        delta="23"
    )

# Load cases from database
@st.cache_data(ttl=60)
def load_cases_from_db():
    """Load cases from database with caching."""
    cases = get_all_cases()
    
    # Initialize with sample data if database is empty
    if not cases:
        case_types = ["money_laundering", "fraud_investigation", "sanctions_violation", 
                      "terrorist_financing", "cybercrime", "regulatory_compliance"]
        statuses = ["Open", "Under Investigation", "Pending Review", "Closed", "On Hold"]
        priorities = ["Critical", "High", "Medium", "Low"]
        investigators = ["Alice Johnson", "Bob Smith", "Carol Davis", "David Wilson", "Eva Martinez"]
        
        for i in range(10):
            case_data = {
                'case_id': get_next_case_id(),
                'title': f"{np.random.choice(case_types).replace('_', ' ').title()} Investigation",
                'case_type': np.random.choice(case_types),
                'status': np.random.choice(statuses, p=[0.3, 0.25, 0.15, 0.25, 0.05]),
                'priority': np.random.choice(priorities, p=[0.1, 0.3, 0.4, 0.2]),
                'investigator': np.random.choice(investigators),
                'created_date': datetime.now() - timedelta(days=np.random.randint(0, 90)),
                'due_date': datetime.now() + timedelta(days=np.random.randint(1, 30)),
                'amount_involved': float(np.random.randint(10000, 10000000)),
                'addresses_count': np.random.randint(1, 50),
                'evidence_count': np.random.randint(0, 20),
                'description': f"Investigation case for {np.random.choice(case_types).replace('_', ' ')}",
                'last_updated': datetime.now() - timedelta(hours=np.random.randint(1, 168))
            }
            create_case(case_data)
        cases = get_all_cases()
    
    return cases

# Load cases
cases_data = load_cases_from_db()

# Case creation form
st.subheader(get_text("create_new_case", st.session_state.language))

with st.expander(get_text("new_case_form", st.session_state.language)):
    with st.form("new_case_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            case_title = st.text_input(get_text("case_title", st.session_state.language))
            case_type = st.selectbox(
                get_text("case_type", st.session_state.language),
                options=["money_laundering", "fraud_investigation", "sanctions_violation", 
                        "terrorist_financing", "cybercrime", "regulatory_compliance"],
                format_func=lambda x: get_text(x, st.session_state.language)
            )
            priority = st.selectbox(
                get_text("priority", st.session_state.language),
                options=["Critical", "High", "Medium", "Low"]
            )
        
        with col2:
            investigator = st.selectbox(
                get_text("assigned_investigator", st.session_state.language),
                options=["Alice Johnson", "Bob Smith", "Carol Davis", "David Wilson", "Eva Martinez"]
            )
            due_date = st.date_input(
                get_text("due_date", st.session_state.language),
                value=datetime.now().date() + timedelta(days=14)
            )
            initial_amount = st.number_input(
                get_text("initial_amount_involved", st.session_state.language),
                min_value=0.0,
                value=0.0,
                step=1000.0
            )
        
        case_description = st.text_area(
            get_text("case_description", st.session_state.language),
            height=100
        )
        
        initial_addresses = st.text_area(
            get_text("initial_addresses", st.session_state.language),
            placeholder="0x742d35cc..., 0x8b5c987e...",
            height=80
        )
        
        if st.form_submit_button(get_text("create_case", st.session_state.language), type="primary"):
            if case_title:
                try:
                    case_id = get_next_case_id()
                    new_case_data = {
                        'case_id': case_id,
                        'title': case_title,
                        'case_type': case_type,
                        'status': "Open",
                        'priority': priority,
                        'investigator': investigator,
                        'created_date': datetime.now(),
                        'due_date': datetime.combine(due_date, datetime.min.time()),
                        'amount_involved': float(initial_amount),
                        'addresses_count': len([addr.strip() for addr in initial_addresses.split(',') if addr.strip()]),
                        'evidence_count': 0,
                        'description': case_description,
                        'last_updated': datetime.now()
                    }
                    create_case(new_case_data)
                    log_audit_event("System User", "case_created", f"Created case: {case_id}")
                    st.success(f"{get_text('case_created', st.session_state.language)}: {case_id}")
                    load_cases_from_db.clear()
                    st.rerun()
                except Exception as e:
                    st.error(f"Failed to create case: {str(e)}")

# Case filters and search
st.subheader(get_text("case_management", st.session_state.language))

col1, col2, col3, col4 = st.columns(4)

with col1:
    status_filter = st.multiselect(
        get_text("filter_by_status", st.session_state.language),
        options=["Open", "Under Investigation", "Pending Review", "Closed", "On Hold"],
        default=["Open", "Under Investigation", "Pending Review"]
    )

with col2:
    priority_filter = st.multiselect(
        get_text("filter_by_priority", st.session_state.language),
        options=["Critical", "High", "Medium", "Low"],
        default=["Critical", "High", "Medium", "Low"]
    )

with col3:
    investigator_filter = st.selectbox(
        get_text("filter_by_investigator", st.session_state.language),
        options=["All"] + list(set([case['investigator'] for case in cases_data]))
    )

with col4:
    search_term = st.text_input(
        get_text("search_cases", st.session_state.language),
        placeholder=get_text("search_placeholder", st.session_state.language)
    )

# Apply filters
filtered_cases = []
for case in cases_data:
    if (case['status'] in status_filter and 
        case['priority'] in priority_filter and
        (investigator_filter == "All" or case['investigator'] == investigator_filter) and
        (not search_term or search_term.lower() in case['title'].lower() or search_term.lower() in case['case_id'].lower())):
        filtered_cases.append(case)

# Sort cases
sort_options = ["created_date", "due_date", "priority", "last_updated"]
sort_by = st.selectbox(
    get_text("sort_by", st.session_state.language),
    options=sort_options,
    format_func=lambda x: get_text(f"sort_{x}", st.session_state.language)
)

sort_order = st.radio(
    get_text("sort_order", st.session_state.language),
    options=["desc", "asc"],
    format_func=lambda x: get_text(f"sort_{x}", st.session_state.language),
    horizontal=True
)

# Sort the filtered cases
if sort_by in ["created_date", "due_date", "last_updated"]:
    filtered_cases.sort(key=lambda x: x[sort_by], reverse=(sort_order == "desc"))
elif sort_by == "priority":
    priority_order = {"Critical": 4, "High": 3, "Medium": 2, "Low": 1}
    filtered_cases.sort(key=lambda x: priority_order.get(x[sort_by], 0), reverse=(sort_order == "desc"))

# Cases display
st.subheader(f"{get_text('cases_list', st.session_state.language)} ({len(filtered_cases)})")

for i, case in enumerate(filtered_cases[:10]):  # Show top 10 cases
    priority_colors = {
        "Critical": "🔴",
        "High": "🟠",
        "Medium": "🟡", 
        "Low": "🟢"
    }
    
    status_colors = {
        "Open": "🟦",
        "Under Investigation": "🟨",
        "Pending Review": "🟧",
        "Closed": "🟩",
        "On Hold": "⚫"
    }
    
    priority_icon = priority_colors.get(case['priority'], "⚪")
    status_icon = status_colors.get(case['status'], "⚪")
    
    with st.container():
        col1, col2, col3, col4 = st.columns([1, 3, 2, 1])
        
        with col1:
            st.markdown(f"### {priority_icon} {status_icon}")
            st.markdown(f"**{case['case_id']}**")
        
        with col2:
            st.markdown(f"**{case['title']}**")
            st.markdown(f"Type: {get_text(case['type'], st.session_state.language)}")
            st.markdown(f"Investigator: {case['investigator']}")
        
        with col3:
            st.markdown(f"**Status:** {case['status']}")
            st.markdown(f"**Priority:** {case['priority']}")
            st.markdown(f"**Amount:** ${case['amount_involved']:,}")
            st.markdown(f"**Evidence Items:** {case['evidence_count']}")
        
        with col4:
            st.markdown(f"**Created:** {case['created_date'].strftime('%Y-%m-%d')}")
            st.markdown(f"**Due:** {case['due_date'].strftime('%Y-%m-%d')}")
            
            # Calculate days until due
            days_until_due = (case['due_date'] - datetime.now()).days
            if days_until_due < 0:
                st.markdown(f"🔴 **{abs(days_until_due)} {get_text('days_overdue', st.session_state.language)}**")
            elif days_until_due <= 3:
                st.markdown(f"🟡 **{days_until_due} {get_text('days_remaining', st.session_state.language)}**")
            else:
                st.markdown(f"🟢 **{days_until_due} {get_text('days_remaining', st.session_state.language)}**")
            
            if st.button(get_text("view_details", st.session_state.language), key=f"view_{i}"):
                st.session_state.selected_case = case
                st.rerun()
        
        if i < len(filtered_cases[:10]) - 1:
            st.divider()

# Case details modal
if 'selected_case' in st.session_state:
    case = st.session_state.selected_case
    
    st.markdown("---")
    st.subheader(f"{get_text('case_details', st.session_state.language)}: {case['case_id']}")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Case information tabs
        tab1, tab2, tab3, tab4 = st.tabs([
            get_text("overview", st.session_state.language),
            get_text("evidence", st.session_state.language),
            get_text("timeline", st.session_state.language),
            get_text("notes", st.session_state.language)
        ])
        
        with tab1:
            st.markdown(f"**{get_text('case_title', st.session_state.language)}:** {case['title']}")
            st.markdown(f"**{get_text('case_type', st.session_state.language)}:** {get_text(case['type'], st.session_state.language)}")
            st.markdown(f"**{get_text('status', st.session_state.language)}:** {case['status']}")
            st.markdown(f"**{get_text('priority', st.session_state.language)}:** {case['priority']}")
            st.markdown(f"**{get_text('investigator', st.session_state.language)}:** {case['investigator']}")
            st.markdown(f"**{get_text('amount_involved', st.session_state.language)}:** ${case['amount_involved']:,}")
            st.markdown(f"**{get_text('addresses_involved', st.session_state.language)}:** {case['addresses_count']}")
            
            # Update case form
            st.markdown(f"**{get_text('update_case', st.session_state.language)}:**")
            
            new_status = st.selectbox(
                get_text("update_status", st.session_state.language),
                options=["Open", "Under Investigation", "Pending Review", "Closed", "On Hold"],
                index=["Open", "Under Investigation", "Pending Review", "Closed", "On Hold"].index(case['status'])
            )
            
            if st.button(get_text("update_status", st.session_state.language)):
                try:
                    update_case_status(case['case_id'], new_status)
                    log_audit_event("System User", "status_update", f"Updated case {case['case_id']} to {new_status}")
                    load_cases_from_db.clear()
                    st.success(get_text("status_updated", st.session_state.language))
                    st.rerun()
                except Exception as e:
                    st.error(f"Failed to update status: {str(e)}")
        
        with tab2:
            st.markdown(f"**{get_text('evidence_items', st.session_state.language)}:**")
            
            # Mock evidence items
            evidence_items = [
                {
                    'type': 'Transaction Record',
                    'description': 'Suspicious transaction from 0x742d35cc... to 0x8b5c987e...',
                    'amount': '$250,000',
                    'timestamp': datetime.now() - timedelta(hours=24),
                    'hash': '0x1a2b3c4d5e6f7890abcdef1234567890abcdef1234567890abcdef1234567890'
                },
                {
                    'type': 'Address Analysis',
                    'description': 'Risk score analysis for subject address',
                    'amount': 'N/A',
                    'timestamp': datetime.now() - timedelta(hours=12),
                    'hash': 'Analysis-001'
                },
                {
                    'type': 'OSINT Report',
                    'description': 'Social media and public records investigation',
                    'amount': 'N/A',
                    'timestamp': datetime.now() - timedelta(hours=6),
                    'hash': 'OSINT-001'
                }
            ]
            
            for evidence in evidence_items:
                with st.expander(f"{evidence['type']} - {evidence['timestamp'].strftime('%Y-%m-%d %H:%M')}"):
                    st.markdown(f"**Description:** {evidence['description']}")
                    st.markdown(f"**Amount:** {evidence['amount']}")
                    st.markdown(f"**Hash/ID:** `{evidence['hash']}`")
                    
                    col_a, col_b = st.columns(2)
                    with col_a:
                        st.button(get_text("download", st.session_state.language), key=f"download_{evidence['hash']}")
                    with col_b:
                        st.button(get_text("verify", st.session_state.language), key=f"verify_{evidence['hash']}")
            
            # Add evidence form
            st.markdown(f"**{get_text('add_evidence', st.session_state.language)}:**")
            
            with st.form("add_evidence_form"):
                evidence_type = st.selectbox(
                    get_text("evidence_type", st.session_state.language),
                    options=["Transaction Record", "Address Analysis", "OSINT Report", "Legal Document", "Other"]
                )
                
                evidence_description = st.text_area(
                    get_text("evidence_description", st.session_state.language),
                    height=80
                )
                
                evidence_file = st.file_uploader(
                    get_text("upload_evidence", st.session_state.language),
                    type=['pdf', 'txt', 'doc', 'docx', 'jpg', 'png']
                )
                
                if st.form_submit_button(get_text("add_evidence", st.session_state.language)):
                    if evidence_description:
                        try:
                            new_count = case['evidence_count'] + 1
                            update_case_evidence_count(case['case_id'], new_count)
                            log_audit_event("System User", "evidence_added", f"Added evidence to case {case['case_id']}")
                            load_cases_from_db.clear()
                            st.success(get_text("evidence_added", st.session_state.language))
                            st.rerun()
                        except Exception as e:
                            st.error(f"Failed to add evidence: {str(e)}")
        
        with tab3:
            st.markdown(f"**{get_text('case_timeline', st.session_state.language)}:**")
            
            # Mock timeline events
            timeline_events = [
                {
                    'timestamp': case['created_date'],
                    'event': get_text('case_created', st.session_state.language),
                    'user': 'System',
                    'details': f"Case created by {case['investigator']}"
                },
                {
                    'timestamp': case['created_date'] + timedelta(hours=2),
                    'event': get_text('initial_analysis', st.session_state.language),
                    'user': case['investigator'],
                    'details': 'Preliminary risk assessment completed'
                },
                {
                    'timestamp': case['last_updated'],
                    'event': get_text('status_update', st.session_state.language),
                    'user': case['investigator'],
                    'details': f"Status updated to {case['status']}"
                }
            ]
            
            for event in timeline_events:
                with st.container():
                    col_a, col_b = st.columns([1, 4])
                    
                    with col_a:
                        st.markdown(f"**{event['timestamp'].strftime('%Y-%m-%d %H:%M')}**")
                    
                    with col_b:
                        st.markdown(f"**{event['event']}** by {event['user']}")
                        st.markdown(event['details'])
                    
                    st.divider()
        
        with tab4:
            st.markdown(f"**{get_text('investigation_notes', st.session_state.language)}:**")
            
            # Display existing notes
            existing_notes = [
                {
                    'timestamp': datetime.now() - timedelta(hours=24),
                    'user': case['investigator'],
                    'note': 'Initial investigation reveals pattern consistent with layering phase of money laundering.'
                },
                {
                    'timestamp': datetime.now() - timedelta(hours=12), 
                    'user': 'Carol Davis',
                    'note': 'Cross-referenced with known mixer addresses. Found 3 connections with high confidence.'
                }
            ]
            
            for note in existing_notes:
                with st.container():
                    st.markdown(f"**{note['user']}** - *{note['timestamp'].strftime('%Y-%m-%d %H:%M')}*")
                    st.markdown(note['note'])
                    st.divider()
            
            # Add new note
            new_note = st.text_area(
                get_text("add_note", st.session_state.language),
                height=100
            )
            
            if st.button(get_text("save_note", st.session_state.language)):
                if new_note:
                    st.success(get_text("note_saved", st.session_state.language))
    
    with col2:
        # Case actions
        st.markdown(f"**{get_text('case_actions', st.session_state.language)}:**")
        
        if st.button(get_text("generate_report", st.session_state.language), use_container_width=True):
            st.info(get_text("report_generated", st.session_state.language))
        
        if st.button(get_text("export_evidence", st.session_state.language), use_container_width=True):
            st.info(get_text("evidence_exported", st.session_state.language))
        
        if st.button(get_text("create_sar", st.session_state.language), use_container_width=True):
            st.info(get_text("sar_created", st.session_state.language))
        
        if st.button(get_text("notify_law_enforcement", st.session_state.language), use_container_width=True):
            st.warning(get_text("law_enforcement_notified", st.session_state.language))
        
        if st.button(get_text("close_case", st.session_state.language), use_container_width=True, type="primary"):
            try:
                update_case_status(case['case_id'], 'Closed')
                log_audit_event("System User", "case_closed", f"Closed case {case['case_id']}")
                load_cases_from_db.clear()
                st.success(get_text("case_closed", st.session_state.language))
                del st.session_state.selected_case
                st.rerun()
            except Exception as e:
                st.error(f"Failed to close case: {str(e)}")
        
        if st.button(get_text("back_to_list", st.session_state.language), use_container_width=True):
            del st.session_state.selected_case
            st.rerun()

# Case analytics
if 'selected_case' not in st.session_state:
    st.markdown("---")
    st.subheader(get_text("case_analytics", st.session_state.language))
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Cases by status
        status_counts = pd.Series([case['status'] for case in cases_data]).value_counts()
        
        fig_status = px.pie(
            values=status_counts.values,
            names=status_counts.index,
            title=get_text("cases_by_status", st.session_state.language),
            color_discrete_sequence=px.colors.qualitative.Set3
        )
        st.plotly_chart(fig_status, use_container_width=True)
    
    with col2:
        # Cases by investigator
        investigator_counts = pd.Series([case['investigator'] for case in cases_data]).value_counts()
        
        fig_investigators = px.bar(
            x=investigator_counts.values,
            y=investigator_counts.index,
            orientation='h',
            title=get_text("cases_by_investigator", st.session_state.language),
            labels={'x': get_text('case_count', st.session_state.language), 'y': get_text('investigator', st.session_state.language)}
        )
        st.plotly_chart(fig_investigators, use_container_width=True)
    
    # Case resolution timeline
    col1, col2 = st.columns(2)
    
    with col1:
        # Priority distribution
        priority_counts = pd.Series([case['priority'] for case in cases_data]).value_counts()
        
        fig_priority = px.bar(
            x=priority_counts.index,
            y=priority_counts.values,
            title=get_text("cases_by_priority", st.session_state.language),
            labels={'x': get_text('priority', st.session_state.language), 'y': get_text('count', st.session_state.language)},
            color=priority_counts.index,
            color_discrete_map={
                "Critical": "#FF4B4B",
                "High": "#FF8C00",
                "Medium": "#FFD700", 
                "Low": "#32CD32"
            }
        )
        st.plotly_chart(fig_priority, use_container_width=True)
    
    with col2:
        # Case types distribution
        type_counts = pd.Series([case['type'] for case in cases_data]).value_counts()
        
        fig_types = px.bar(
            x=type_counts.values,
            y=[get_text(case_type, st.session_state.language) for case_type in type_counts.index],
            orientation='h',
            title=get_text("cases_by_type", st.session_state.language),
            labels={'x': get_text('count', st.session_state.language), 'y': get_text('case_type', st.session_state.language)}
        )
        st.plotly_chart(fig_types, use_container_width=True)
