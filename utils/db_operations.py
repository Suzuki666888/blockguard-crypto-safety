"""
Database operations for BlockGuard application.
CRUD operations for cases, SARs, alerts, and risk assessments.
"""

from datetime import datetime
from typing import List, Dict, Optional
from utils.database import execute_query, fetch_all, fetch_one
import pandas as pd
import uuid
import random
import string

# Case operations
def create_case(case_data: Dict) -> str:
    """Create a new case in database."""
    query = """
        INSERT INTO cases (
            case_id, title, case_type, status, priority, investigator,
            amount_involved, addresses_count, evidence_count, description,
            created_date, due_date, last_updated
        ) VALUES (
            :case_id, :title, :case_type, :status, :priority, :investigator,
            :amount_involved, :addresses_count, :evidence_count, :description,
            :created_date, :due_date, :last_updated
        )
    """
    execute_query(query, case_data)
    return case_data['case_id']

def get_all_cases() -> List[Dict]:
    """Get all cases from database."""
    query = """
        SELECT case_id, title, case_type as type, status, priority, investigator,
               amount_involved, addresses_count, evidence_count, description,
               created_date, due_date, last_updated
        FROM cases
        ORDER BY created_date DESC
    """
    rows = fetch_all(query)
    cases = []
    for row in rows:
        cases.append({
            'case_id': row[0],
            'title': row[1],
            'type': row[2],
            'status': row[3],
            'priority': row[4],
            'investigator': row[5],
            'amount_involved': float(row[6]) if row[6] else 0,
            'addresses_count': row[7] or 0,
            'evidence_count': row[8] or 0,
            'description': row[9],
            'created_date': row[10],
            'due_date': row[11],
            'last_updated': row[12]
        })
    return cases

def update_case_status(case_id: str, status: str) -> None:
    """Update case status."""
    query = """
        UPDATE cases 
        SET status = :status, last_updated = :last_updated
        WHERE case_id = :case_id
    """
    execute_query(query, {
        'case_id': case_id,
        'status': status,
        'last_updated': datetime.now()
    })

def update_case_evidence_count(case_id: str, count: int) -> None:
    """Update evidence count for a case."""
    query = """
        UPDATE cases 
        SET evidence_count = :count, last_updated = :last_updated
        WHERE case_id = :case_id
    """
    execute_query(query, {
        'case_id': case_id,
        'count': count,
        'last_updated': datetime.now()
    })

# SAR operations
def create_sar(sar_data: Dict) -> str:
    """Create a new SAR in database."""
    query = """
        INSERT INTO sars (
            sar_id, subject_address, activity_type, amount, status, priority,
            detection_method, description, incident_date, created_date,
            due_date, case_id, report_content
        ) VALUES (
            :sar_id, :subject_address, :activity_type, :amount, :status, :priority,
            :detection_method, :description, :incident_date, :created_date,
            :due_date, :case_id, :report_content
        )
    """
    execute_query(query, sar_data)
    return sar_data['sar_id']

def get_all_sars() -> pd.DataFrame:
    """Get all SARs from database as DataFrame."""
    query = """
        SELECT sar_id, subject_address, activity_type, amount, status, priority,
               detection_method, description, incident_date, created_date, due_date
        FROM sars
        ORDER BY created_date DESC
    """
    rows = fetch_all(query)
    
    sars_data = []
    for row in rows:
        sars_data.append({
            'sar_id': row[0],
            'subject_address': row[1],
            'activity_type': row[2],
            'amount': float(row[3]) if row[3] else 0,
            'status': row[4],
            'priority': row[5],
            'detection_method': row[6],
            'description': row[7],
            'incident_date': row[8],
            'created_date': row[9],
            'due_date': row[10]
        })
    
    return pd.DataFrame(sars_data) if sars_data else pd.DataFrame()

# Alert operations
def create_alert(alert_data: Dict) -> str:
    """Create a new alert in database."""
    query = """
        INSERT INTO alerts (
            alert_id, alert_type, severity, address, amount, risk_score,
            status, description, chain, timestamp
        ) VALUES (
            :alert_id, :alert_type, :severity, :address, :amount, :risk_score,
            :status, :description, :chain, :timestamp
        )
    """
    execute_query(query, alert_data)
    return alert_data['alert_id']

def get_all_alerts() -> List[Dict]:
    """Get all alerts from database."""
    query = """
        SELECT alert_id, alert_type as type, severity, address, amount, risk_score,
               status, description, chain, timestamp
        FROM alerts
        ORDER BY timestamp DESC
    """
    rows = fetch_all(query)
    
    alerts = []
    for row in rows:
        alerts.append({
            'id': row[0],
            'type': row[1],
            'severity': row[2],
            'address': row[3],
            'amount': float(row[4]) if row[4] else 0,
            'risk_score': row[5] or 0,
            'status': row[6],
            'description': row[7],
            'chain': row[8],
            'timestamp': row[9]
        })
    return alerts

def update_alert_status(alert_id: str, status: str) -> None:
    """Update alert status."""
    query = """
        UPDATE alerts 
        SET status = :status, resolved_at = :resolved_at
        WHERE alert_id = :alert_id
    """
    execute_query(query, {
        'alert_id': alert_id,
        'status': status,
        'resolved_at': datetime.now() if status == 'Resolved' else None
    })

def delete_resolved_alerts() -> None:
    """Delete all resolved alerts."""
    query = "DELETE FROM alerts WHERE status = 'Resolved'"
    execute_query(query)

def get_next_alert_id() -> str:
    """Generate a unique alert ID using full UUID4 (collision-proof)."""
    return f"ALT-{uuid.uuid4().hex.upper()}"

def get_next_case_id() -> str:
    """Generate a unique case ID using full UUID4 (collision-proof)."""
    return f"CASE-{uuid.uuid4().hex.upper()}"

def get_next_sar_id() -> str:
    """Generate a unique SAR ID using full UUID4 (collision-proof)."""
    return f"SAR-{uuid.uuid4().hex.upper()}"

# Risk assessment operations
def save_risk_assessment(assessment_data: Dict) -> None:
    """Save a risk assessment to database."""
    query = """
        INSERT INTO risk_assessments (
            address, risk_score, confidence, mixing_pattern, blacklist_connection,
            velocity_anomaly, geographic_risk, contract_interaction,
            transaction_count, total_volume, last_activity, chain
        ) VALUES (
            :address, :risk_score, :confidence, :mixing_pattern, :blacklist_connection,
            :velocity_anomaly, :geographic_risk, :contract_interaction,
            :transaction_count, :total_volume, :last_activity, :chain
        )
    """
    execute_query(query, assessment_data)

def get_recent_risk_assessments(limit: int = 20) -> pd.DataFrame:
    """Get recent risk assessments."""
    query = """
        SELECT address, risk_score, confidence, transaction_count, total_volume,
               last_activity, chain, assessed_at
        FROM risk_assessments
        ORDER BY assessed_at DESC
        LIMIT :limit
    """
    rows = fetch_all(query, {'limit': limit})
    
    assessments = []
    for row in rows:
        assessments.append({
            'address': row[0],
            'risk_score': row[1],
            'confidence': float(row[2]) if row[2] else 0,
            'transaction_count': row[3],
            'total_volume': float(row[4]) if row[4] else 0,
            'last_activity': row[5],
            'chain': row[6],
            'assessed_at': row[7]
        })
    
    return pd.DataFrame(assessments) if assessments else pd.DataFrame()

# Audit log operations
def log_audit_event(user_name: str, action: str, details: str, ip_address: str = None, status: str = 'success') -> None:
    """Log an audit event."""
    query = """
        INSERT INTO audit_logs (user_name, action, details, ip_address, status)
        VALUES (:user_name, :action, :details, :ip_address, :status)
    """
    execute_query(query, {
        'user_name': user_name,
        'action': action,
        'details': details,
        'ip_address': ip_address,
        'status': status
    })

def get_audit_logs(limit: int = 50) -> pd.DataFrame:
    """Get recent audit logs."""
    query = """
        SELECT user_name, action, details, ip_address, status, created_at
        FROM audit_logs
        ORDER BY created_at DESC
        LIMIT :limit
    """
    rows = fetch_all(query, {'limit': limit})
    
    logs = []
    for row in rows:
        logs.append({
            'user': row[0],
            'action': row[1],
            'details': row[2],
            'ip_address': row[3],
            'status': row[4],
            'timestamp': row[5]
        })
    
    return pd.DataFrame(logs) if logs else pd.DataFrame()
