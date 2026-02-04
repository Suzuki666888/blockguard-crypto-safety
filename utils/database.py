"""
Database utilities for BlockGuard application.
Handles PostgreSQL connections and data persistence.
"""

import os
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from contextlib import contextmanager
import streamlit as st

DATABASE_URL = os.getenv('DATABASE_URL')

engine = create_engine(DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

@contextmanager
def get_db():
    """Get database session with context manager."""
    db = SessionLocal()
    try:
        yield db
        db.commit()
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()

def init_database():
    """Initialize database schema if not exists."""
    with engine.connect() as conn:
        # Cases table
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS cases (
                id SERIAL PRIMARY KEY,
                case_id VARCHAR(100) UNIQUE NOT NULL,
                title VARCHAR(500) NOT NULL,
                case_type VARCHAR(100) NOT NULL,
                status VARCHAR(50) NOT NULL,
                priority VARCHAR(50) NOT NULL,
                investigator VARCHAR(200),
                amount_involved DECIMAL(20, 2),
                addresses_count INTEGER DEFAULT 0,
                evidence_count INTEGER DEFAULT 0,
                description TEXT,
                created_date TIMESTAMP NOT NULL,
                due_date TIMESTAMP,
                last_updated TIMESTAMP NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """))
        
        # SARs table
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS sars (
                id SERIAL PRIMARY KEY,
                sar_id VARCHAR(100) UNIQUE NOT NULL,
                subject_address VARCHAR(100) NOT NULL,
                activity_type VARCHAR(100) NOT NULL,
                amount DECIMAL(20, 2) NOT NULL,
                status VARCHAR(50) NOT NULL,
                priority VARCHAR(50) NOT NULL,
                detection_method VARCHAR(100),
                description TEXT,
                incident_date TIMESTAMP NOT NULL,
                created_date TIMESTAMP NOT NULL,
                due_date TIMESTAMP,
                case_id VARCHAR(100),
                report_content TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """))
        
        # Alerts table
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS alerts (
                id SERIAL PRIMARY KEY,
                alert_id VARCHAR(100) UNIQUE NOT NULL,
                alert_type VARCHAR(100) NOT NULL,
                severity VARCHAR(50) NOT NULL,
                address VARCHAR(100) NOT NULL,
                amount DECIMAL(20, 2),
                risk_score INTEGER,
                status VARCHAR(50) NOT NULL,
                description TEXT,
                chain VARCHAR(50),
                timestamp TIMESTAMP NOT NULL,
                resolved_at TIMESTAMP,
                resolved_by VARCHAR(200),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """))
        
        # Risk assessments table
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS risk_assessments (
                id SERIAL PRIMARY KEY,
                address VARCHAR(100) NOT NULL,
                risk_score INTEGER NOT NULL,
                confidence DECIMAL(5, 2),
                mixing_pattern INTEGER,
                blacklist_connection INTEGER,
                velocity_anomaly INTEGER,
                geographic_risk INTEGER,
                contract_interaction INTEGER,
                transaction_count INTEGER,
                total_volume DECIMAL(20, 2),
                last_activity TIMESTAMP,
                chain VARCHAR(50),
                assessed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(address, assessed_at)
            )
        """))
        
        # Audit log table
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS audit_logs (
                id SERIAL PRIMARY KEY,
                user_name VARCHAR(200),
                action VARCHAR(100) NOT NULL,
                details TEXT,
                ip_address VARCHAR(50),
                status VARCHAR(50),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """))
        
        # To-C Product Tables
        # Users table
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS users (
                id SERIAL PRIMARY KEY,
                email VARCHAR(255) UNIQUE,
                wallet_address VARCHAR(100) UNIQUE,
                username VARCHAR(100),
                subscription_tier VARCHAR(50) DEFAULT 'free',
                subscription_status VARCHAR(50) DEFAULT 'active',
                subscription_start_date TIMESTAMP,
                subscription_end_date TIMESTAMP,
                stripe_customer_id VARCHAR(200),
                daily_query_count INTEGER DEFAULT 0,
                daily_export_count INTEGER DEFAULT 0,
                last_reset_date DATE DEFAULT CURRENT_DATE,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                last_login TIMESTAMP
            )
        """))
        
        # Watchlists table
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS watchlists (
                id SERIAL PRIMARY KEY,
                user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
                address VARCHAR(100) NOT NULL,
                label VARCHAR(200),
                risk_threshold INTEGER DEFAULT 70,
                alert_enabled BOOLEAN DEFAULT true,
                notes TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(user_id, address)
            )
        """))
        
        # Query history table
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS query_history (
                id SERIAL PRIMARY KEY,
                user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
                address VARCHAR(100) NOT NULL,
                risk_score INTEGER,
                query_type VARCHAR(50),
                result_summary TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """))
        
        # Evidence packages table
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS evidence_packages (
                id SERIAL PRIMARY KEY,
                package_id VARCHAR(100) UNIQUE NOT NULL,
                user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
                subject_address VARCHAR(100) NOT NULL,
                package_type VARCHAR(50),
                file_path TEXT,
                file_size BIGINT,
                status VARCHAR(50) DEFAULT 'generated',
                payment_status VARCHAR(50) DEFAULT 'unpaid',
                payment_amount DECIMAL(10, 2),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                downloaded_at TIMESTAMP
            )
        """))
        
        # Malicious addresses database (community + OSINT)
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS malicious_addresses (
                id SERIAL PRIMARY KEY,
                address VARCHAR(100) UNIQUE NOT NULL,
                risk_category VARCHAR(100),
                source VARCHAR(200),
                evidence TEXT,
                reporter_user_id INTEGER REFERENCES users(id),
                verified BOOLEAN DEFAULT false,
                confidence_score INTEGER,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """))
        
        # Transaction analysis cache
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS transaction_cache (
                id SERIAL PRIMARY KEY,
                address VARCHAR(100) NOT NULL,
                chain VARCHAR(50) DEFAULT 'ethereum',
                transaction_data JSONB,
                risk_indicators JSONB,
                last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(address, chain)
            )
        """))
        
        # Community reports table
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS community_reports (
                id SERIAL PRIMARY KEY,
                report_id VARCHAR(100) UNIQUE NOT NULL,
                reporter_user_id INTEGER REFERENCES users(id),
                reported_address VARCHAR(100) NOT NULL,
                report_type VARCHAR(100),
                description TEXT,
                evidence_links TEXT,
                status VARCHAR(50) DEFAULT 'pending',
                admin_notes TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                reviewed_at TIMESTAMP
            )
        """))
        
        conn.commit()
        
def execute_query(query, params=None):
    """Execute a query and return results with error handling."""
    try:
        with engine.connect() as conn:
            result = conn.execute(text(query), params or {})
            conn.commit()
            return result
    except Exception as e:
        import streamlit as st
        st.error(f"Database error: {str(e)}")
        raise

def fetch_all(query, params=None):
    """Fetch all results from a query with error handling."""
    try:
        with engine.connect() as conn:
            result = conn.execute(text(query), params or {})
            return result.fetchall()
    except Exception as e:
        import streamlit as st
        st.error(f"Database query error: {str(e)}")
        raise

def fetch_one(query, params=None):
    """Fetch one result from a query with error handling."""
    try:
        with engine.connect() as conn:
            result = conn.execute(text(query), params or {})
            return result.fetchone()
    except Exception as e:
        import streamlit as st
        st.error(f"Database query error: {str(e)}")
        raise

# Initialize database on module import
try:
    init_database()
except Exception as e:
    st.error(f"Database initialization error: {e}")
