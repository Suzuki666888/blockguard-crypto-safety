"""
To-C Product Database Operations
CRUD operations for users, watchlists, evidence packages, etc.
"""

from datetime import datetime, date
from typing import List, Dict, Optional
from utils.database import execute_query, fetch_all, fetch_one
import uuid

# User Operations
def create_user(email: str = None, wallet_address: str = None, username: str = None) -> int:
    """Create a new user account."""
    query = """
        INSERT INTO users (email, wallet_address, username)
        VALUES (:email, :wallet_address, :username)
        RETURNING id
    """
    result = execute_query(query, {
        'email': email,
        'wallet_address': wallet_address,
        'username': username
    })
    return result.fetchone()[0]

def get_user_by_email(email: str) -> Optional[Dict]:
    """Get user by email."""
    query = "SELECT * FROM users WHERE email = :email"
    row = fetch_one(query, {'email': email})
    if row:
        return {
            'id': row[0], 'email': row[1], 'wallet_address': row[2],
            'username': row[3], 'subscription_tier': row[4],
            'subscription_status': row[5], 'daily_query_count': row[9],
            'daily_export_count': row[10]
        }
    return None

def get_user_by_wallet(wallet_address: str) -> Optional[Dict]:
    """Get user by wallet address."""
    query = "SELECT * FROM users WHERE wallet_address = :wallet"
    row = fetch_one(query, {'wallet': wallet_address})
    if row:
        return {
            'id': row[0], 'email': row[1], 'wallet_address': row[2],
            'username': row[3], 'subscription_tier': row[4],
            'subscription_status': row[5], 'daily_query_count': row[9],
            'daily_export_count': row[10]
        }
    return None

def update_user_subscription(user_id: int, tier: str, status: str) -> None:
    """Update user subscription."""
    query = """
        UPDATE users 
        SET subscription_tier = :tier, 
            subscription_status = :status,
            subscription_start_date = :start_date
        WHERE id = :user_id
    """
    execute_query(query, {
        'user_id': user_id,
        'tier': tier,
        'status': status,
        'start_date': datetime.now()
    })

def increment_user_query_count(user_id: int) -> None:
    """Increment daily query count."""
    query = """
        UPDATE users 
        SET daily_query_count = daily_query_count + 1,
            last_reset_date = CASE 
                WHEN last_reset_date < CURRENT_DATE THEN CURRENT_DATE
                ELSE last_reset_date
            END
        WHERE id = :user_id
    """
    execute_query(query, {'user_id': user_id})

def reset_daily_limits_if_needed(user_id: int) -> None:
    """Reset daily limits if it's a new day."""
    query = """
        UPDATE users 
        SET daily_query_count = 0,
            daily_export_count = 0,
            last_reset_date = CURRENT_DATE
        WHERE id = :user_id AND last_reset_date < CURRENT_DATE
    """
    execute_query(query, {'user_id': user_id})

# Watchlist Operations
def add_to_watchlist(user_id: int, address: str, label: str = None, 
                     risk_threshold: int = 70, notes: str = None) -> None:
    """Add address to user's watchlist."""
    query = """
        INSERT INTO watchlists (user_id, address, label, risk_threshold, notes)
        VALUES (:user_id, :address, :label, :risk_threshold, :notes)
        ON CONFLICT (user_id, address) DO UPDATE
        SET label = :label, risk_threshold = :risk_threshold, notes = :notes
    """
    execute_query(query, {
        'user_id': user_id,
        'address': address,
        'label': label,
        'risk_threshold': risk_threshold,
        'notes': notes
    })

def get_user_watchlist(user_id: int) -> List[Dict]:
    """Get user's watchlist."""
    query = """
        SELECT id, address, label, risk_threshold, alert_enabled, notes, created_at
        FROM watchlists
        WHERE user_id = :user_id
        ORDER BY created_at DESC
    """
    rows = fetch_all(query, {'user_id': user_id})
    return [{
        'id': row[0], 'address': row[1], 'label': row[2],
        'risk_threshold': row[3], 'alert_enabled': row[4],
        'notes': row[5], 'created_at': row[6]
    } for row in rows]

def remove_from_watchlist(user_id: int, address: str) -> None:
    """Remove address from watchlist."""
    query = "DELETE FROM watchlists WHERE user_id = :user_id AND address = :address"
    execute_query(query, {'user_id': user_id, 'address': address})

# Query History Operations
def log_query(user_id: int, address: str, risk_score: int, 
              query_type: str = 'single', result_summary: str = None) -> None:
    """Log a query to history."""
    query = """
        INSERT INTO query_history (user_id, address, risk_score, query_type, result_summary)
        VALUES (:user_id, :address, :risk_score, :query_type, :result_summary)
    """
    execute_query(query, {
        'user_id': user_id,
        'address': address,
        'risk_score': risk_score,
        'query_type': query_type,
        'result_summary': result_summary
    })

def get_user_query_history(user_id: int, limit: int = 50) -> List[Dict]:
    """Get user's query history."""
    query = """
        SELECT address, risk_score, query_type, result_summary, created_at
        FROM query_history
        WHERE user_id = :user_id
        ORDER BY created_at DESC
        LIMIT :limit
    """
    rows = fetch_all(query, {'user_id': user_id, 'limit': limit})
    return [{
        'address': row[0], 'risk_score': row[1], 'query_type': row[2],
        'result_summary': row[3], 'created_at': row[4]
    } for row in rows]

# Evidence Package Operations
def create_evidence_package(user_id: int, subject_address: str, 
                            package_type: str = 'standard',
                            payment_amount: float = 0.0) -> str:
    """Create evidence package record."""
    package_id = f"PKG-{uuid.uuid4().hex.upper()[:12]}"
    query = """
        INSERT INTO evidence_packages (
            package_id, user_id, subject_address, package_type, payment_amount
        ) VALUES (:package_id, :user_id, :subject_address, :package_type, :payment_amount)
        RETURNING package_id
    """
    result = execute_query(query, {
        'package_id': package_id,
        'user_id': user_id,
        'subject_address': subject_address,
        'package_type': package_type,
        'payment_amount': payment_amount
    })
    return result.fetchone()[0]

def get_user_evidence_packages(user_id: int) -> List[Dict]:
    """Get user's evidence packages."""
    query = """
        SELECT package_id, subject_address, package_type, status, 
               payment_status, payment_amount, created_at
        FROM evidence_packages
        WHERE user_id = :user_id
        ORDER BY created_at DESC
    """
    rows = fetch_all(query, {'user_id': user_id})
    return [{
        'package_id': row[0], 'subject_address': row[1], 'package_type': row[2],
        'status': row[3], 'payment_status': row[4], 'payment_amount': float(row[5]),
        'created_at': row[6]
    } for row in rows]

def update_package_payment_status(package_id: str, status: str) -> None:
    """Update evidence package payment status."""
    query = """
        UPDATE evidence_packages 
        SET payment_status = :status
        WHERE package_id = :package_id
    """
    execute_query(query, {'package_id': package_id, 'status': status})

# Malicious Address Operations
def add_malicious_address(address: str, risk_category: str, source: str,
                         evidence: str = None, reporter_user_id: int = None,
                         confidence_score: int = 80) -> None:
    """Add a malicious address to database."""
    query = """
        INSERT INTO malicious_addresses (
            address, risk_category, source, evidence, reporter_user_id, confidence_score
        ) VALUES (:address, :risk_category, :source, :evidence, :reporter_user_id, :confidence_score)
        ON CONFLICT (address) DO UPDATE
        SET risk_category = :risk_category, 
            source = :source, 
            evidence = :evidence,
            updated_at = CURRENT_TIMESTAMP
    """
    execute_query(query, {
        'address': address,
        'risk_category': risk_category,
        'source': source,
        'evidence': evidence,
        'reporter_user_id': reporter_user_id,
        'confidence_score': confidence_score
    })

def check_malicious_address(address: str) -> Optional[Dict]:
    """Check if address is in malicious database."""
    query = """
        SELECT address, risk_category, source, evidence, verified, confidence_score
        FROM malicious_addresses
        WHERE address = :address
    """
    row = fetch_one(query, {'address': address})
    if row:
        return {
            'address': row[0], 'risk_category': row[1], 'source': row[2],
            'evidence': row[3], 'verified': row[4], 'confidence_score': row[5]
        }
    return None

def get_malicious_addresses_by_category(category: str) -> List[str]:
    """Get all malicious addresses by category."""
    query = "SELECT address FROM malicious_addresses WHERE risk_category = :category"
    rows = fetch_all(query, {'category': category})
    return [row[0] for row in rows]

# Community Report Operations
def create_community_report(reporter_user_id: int, reported_address: str,
                           report_type: str, description: str,
                           evidence_links: str = None) -> str:
    """Create a community report."""
    report_id = f"RPT-{uuid.uuid4().hex.upper()[:12]}"
    query = """
        INSERT INTO community_reports (
            report_id, reporter_user_id, reported_address, report_type, 
            description, evidence_links
        ) VALUES (:report_id, :reporter_user_id, :reported_address, :report_type,
                 :description, :evidence_links)
        RETURNING report_id
    """
    result = execute_query(query, {
        'report_id': report_id,
        'reporter_user_id': reporter_user_id,
        'reported_address': reported_address,
        'report_type': report_type,
        'description': description,
        'evidence_links': evidence_links
    })
    return result.fetchone()[0]

def get_pending_reports(limit: int = 50) -> List[Dict]:
    """Get pending community reports."""
    query = """
        SELECT report_id, reported_address, report_type, description, created_at
        FROM community_reports
        WHERE status = 'pending'
        ORDER BY created_at DESC
        LIMIT :limit
    """
    rows = fetch_all(query, {'limit': limit})
    return [{
        'report_id': row[0], 'reported_address': row[1], 'report_type': row[2],
        'description': row[3], 'created_at': row[4]
    } for row in rows]

# Transaction Cache Operations
def cache_transaction_data(address: str, chain: str, transaction_data: dict,
                           risk_indicators: dict) -> None:
    """Cache transaction analysis data."""
    import json
    query = """
        INSERT INTO transaction_cache (address, chain, transaction_data, risk_indicators)
        VALUES (:address, :chain, :transaction_data, :risk_indicators)
        ON CONFLICT (address, chain) DO UPDATE
        SET transaction_data = :transaction_data,
            risk_indicators = :risk_indicators,
            last_updated = CURRENT_TIMESTAMP
    """
    execute_query(query, {
        'address': address,
        'chain': chain,
        'transaction_data': json.dumps(transaction_data),
        'risk_indicators': json.dumps(risk_indicators)
    })

def get_cached_transaction_data(address: str, chain: str = 'ethereum') -> Optional[Dict]:
    """Get cached transaction data if available and fresh (< 1 hour)."""
    query = """
        SELECT transaction_data, risk_indicators, last_updated
        FROM transaction_cache
        WHERE address = :address AND chain = :chain
        AND last_updated > NOW() - INTERVAL '1 hour'
    """
    row = fetch_one(query, {'address': address, 'chain': chain})
    if row:
        return {
            'transaction_data': row[0],
            'risk_indicators': row[1],
            'last_updated': row[2]
        }
    return None
