"""
User Authentication System for BlockGuard
Supports Email/Password and Wallet Connect authentication
"""

import hashlib
import secrets
from datetime import datetime, timedelta
from typing import Optional, Dict
import re
from utils.database import get_db
from sqlalchemy import Column, Integer, String, DateTime, Boolean, create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import Session
import os

Base = declarative_base()

class User(Base):
    """User model for authentication"""
    __tablename__ = 'users'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    email = Column(String(255), unique=True, nullable=True)
    password_hash = Column(String(255), nullable=True)
    wallet_address = Column(String(42), unique=True, nullable=True)
    username = Column(String(50), nullable=True)
    subscription_tier = Column(String(20), default='free')  # free, pro, business
    created_at = Column(DateTime, default=datetime.utcnow)
    last_login = Column(DateTime, default=datetime.utcnow)
    is_active = Column(Boolean, default=True)
    
    # Quota tracking
    daily_checks_used = Column(Integer, default=0)
    daily_checks_reset = Column(DateTime, default=datetime.utcnow)
    evidence_packages_used = Column(Integer, default=0)
    evidence_packages_reset = Column(DateTime, default=datetime.utcnow)


class AuthSystem:
    """Authentication system handler"""
    
    @staticmethod
    def init_tables():
        """Initialize authentication tables (safe migration - idempotent)"""
        try:
            from sqlalchemy import text
            engine = create_engine(os.getenv('DATABASE_URL'))
            
            with engine.connect() as conn:
                # Create table if it doesn't exist
                conn.execute(text("""
                    CREATE TABLE IF NOT EXISTS users (
                        id SERIAL PRIMARY KEY,
                        email VARCHAR(255) UNIQUE,
                        password_hash VARCHAR(255),
                        wallet_address VARCHAR(42) UNIQUE,
                        username VARCHAR(50),
                        subscription_tier VARCHAR(20) DEFAULT 'free',
                        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                        last_login TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                        is_active BOOLEAN DEFAULT TRUE,
                        daily_checks_used INTEGER DEFAULT 0,
                        daily_checks_reset TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                        evidence_packages_used INTEGER DEFAULT 0,
                        evidence_packages_reset TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                    )
                """))
                
                # Safe migration: Add missing columns if table exists but lacks them
                # PostgreSQL "ADD COLUMN IF NOT EXISTS" is safe to run multiple times
                try:
                    conn.execute(text("ALTER TABLE users ADD COLUMN IF NOT EXISTS password_hash VARCHAR(255)"))
                    conn.execute(text("ALTER TABLE users ADD COLUMN IF NOT EXISTS wallet_address VARCHAR(42)"))
                    conn.execute(text("ALTER TABLE users ADD COLUMN IF NOT EXISTS subscription_tier VARCHAR(20) DEFAULT 'free'"))
                    conn.execute(text("ALTER TABLE users ADD COLUMN IF NOT EXISTS daily_checks_used INTEGER DEFAULT 0"))
                    conn.execute(text("ALTER TABLE users ADD COLUMN IF NOT EXISTS daily_checks_reset TIMESTAMP DEFAULT CURRENT_TIMESTAMP"))
                    conn.execute(text("ALTER TABLE users ADD COLUMN IF NOT EXISTS evidence_packages_used INTEGER DEFAULT 0"))
                    conn.execute(text("ALTER TABLE users ADD COLUMN IF NOT EXISTS evidence_packages_reset TIMESTAMP DEFAULT CURRENT_TIMESTAMP"))
                except Exception:
                    # Columns already exist - this is fine
                    pass
                
                conn.commit()
            
            return True
        except Exception as e:
            print(f"Error initializing auth tables: {e}")
            return False
    
    @staticmethod
    def hash_password(password: str) -> str:
        """Hash password using SHA-256"""
        return hashlib.sha256(password.encode()).hexdigest()
    
    @staticmethod
    def validate_email(email: str) -> bool:
        """Validate email format"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
    
    @staticmethod
    def validate_password(password: str) -> tuple[bool, str]:
        """Validate password strength"""
        if len(password) < 8:
            return False, "Password must be at least 8 characters"
        if not any(c.isupper() for c in password):
            return False, "Password must contain at least one uppercase letter"
        if not any(c.islower() for c in password):
            return False, "Password must contain at least one lowercase letter"
        if not any(c.isdigit() for c in password):
            return False, "Password must contain at least one number"
        return True, "Password is valid"
    
    @staticmethod
    def validate_wallet_address(address: str) -> bool:
        """Validate Ethereum wallet address format"""
        if not address.startswith('0x'):
            return False
        if len(address) != 42:
            return False
        try:
            int(address[2:], 16)
            return True
        except ValueError:
            return False
    
    @staticmethod
    def register_email(email: str, password: str, username: str = None) -> Dict:
        """Register new user with email/password"""
        try:
            # Validate email
            if not AuthSystem.validate_email(email):
                return {'success': False, 'error': 'Invalid email format'}
            
            # Validate password
            valid, msg = AuthSystem.validate_password(password)
            if not valid:
                return {'success': False, 'error': msg}
            
            with get_db() as session:
                # Check if email already exists
                existing_user = session.query(User).filter_by(email=email).first()
                if existing_user:
                    return {'success': False, 'error': 'Email already registered'}
                
                # Create new user
                user = User(
                    email=email,
                    password_hash=AuthSystem.hash_password(password),
                    username=username or email.split('@')[0],
                    subscription_tier='free'
                )
                
                session.add(user)
                session.commit()
                
                return {
                    'success': True,
                    'user_id': user.id,
                    'email': user.email,
                    'username': user.username,
                    'subscription_tier': user.subscription_tier
                }
                
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    @staticmethod
    def login_email(email: str, password: str) -> Dict:
        """Login with email/password"""
        try:
            with get_db() as session:
                user = session.query(User).filter_by(email=email).first()
                
                if not user:
                    return {'success': False, 'error': 'Invalid email or password'}
                
                if not user.is_active:
                    return {'success': False, 'error': 'Account is deactivated'}
                
                # Verify password
                if user.password_hash != AuthSystem.hash_password(password):
                    return {'success': False, 'error': 'Invalid email or password'}
                
                # Update last login
                user.last_login = datetime.utcnow()
                session.commit()
                
                return {
                    'success': True,
                    'user_id': user.id,
                    'email': user.email,
                    'username': user.username,
                    'subscription_tier': user.subscription_tier,
                    'wallet_address': user.wallet_address
                }
                
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    @staticmethod
    def register_wallet(wallet_address: str, username: str = None) -> Dict:
        """Register/login with wallet address (Web3 wallet connect)"""
        try:
            # Validate wallet address
            if not AuthSystem.validate_wallet_address(wallet_address):
                return {'success': False, 'error': 'Invalid wallet address format'}
            
            wallet_address = wallet_address.lower()  # Normalize to lowercase
            
            with get_db() as session:
                # Check if wallet already exists
                user = session.query(User).filter_by(wallet_address=wallet_address).first()
                
                if user:
                    # Login existing user
                    user.last_login = datetime.utcnow()
                    session.commit()
                    
                    return {
                        'success': True,
                        'user_id': user.id,
                        'wallet_address': user.wallet_address,
                        'username': user.username,
                        'subscription_tier': user.subscription_tier,
                        'is_new_user': False
                    }
                else:
                    # Create new user
                    user = User(
                        wallet_address=wallet_address,
                        username=username or f"User_{wallet_address[:8]}",
                        subscription_tier='free'
                    )
                    
                    session.add(user)
                    session.commit()
                    
                    return {
                        'success': True,
                        'user_id': user.id,
                        'wallet_address': user.wallet_address,
                        'username': user.username,
                        'subscription_tier': user.subscription_tier,
                        'is_new_user': True
                    }
                    
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    @staticmethod
    def link_wallet_to_email(user_id: int, wallet_address: str) -> Dict:
        """Link wallet address to existing email account"""
        try:
            if not AuthSystem.validate_wallet_address(wallet_address):
                return {'success': False, 'error': 'Invalid wallet address format'}
            
            wallet_address = wallet_address.lower()
            
            with get_db() as session:
                # Check if wallet is already linked to another account
                existing_wallet = session.query(User).filter_by(wallet_address=wallet_address).first()
                if existing_wallet and existing_wallet.id != user_id:
                    return {'success': False, 'error': 'Wallet already linked to another account'}
                
                # Update user's wallet
                user = session.query(User).filter_by(id=user_id).first()
                if not user:
                    return {'success': False, 'error': 'User not found'}
                
                user.wallet_address = wallet_address
                session.commit()
                
                return {'success': True, 'message': 'Wallet linked successfully'}
                
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    @staticmethod
    def get_user(user_id: int) -> Optional[Dict]:
        """Get user information"""
        try:
            with get_db() as session:
                user = session.query(User).filter_by(id=user_id).first()
                if not user:
                    return None
                
                return {
                    'user_id': user.id,
                    'email': user.email,
                    'wallet_address': user.wallet_address,
                    'username': user.username,
                    'subscription_tier': user.subscription_tier,
                    'created_at': user.created_at.isoformat() if user.created_at else None,
                    'last_login': user.last_login.isoformat() if user.last_login else None,
                    'daily_checks_used': user.daily_checks_used,
                    'daily_checks_reset': user.daily_checks_reset.isoformat() if user.daily_checks_reset else None,
                    'evidence_packages_used': user.evidence_packages_used,
                    'is_active': user.is_active
                }
        except Exception as e:
            print(f"Error getting user: {e}")
            return None
    
    @staticmethod
    def update_subscription(user_id: int, tier: str) -> Dict:
        """Update user subscription tier"""
        try:
            if tier not in ['free', 'pro', 'business', 'enterprise']:
                return {'success': False, 'error': 'Invalid subscription tier'}
            
            with get_db() as session:
                user = session.query(User).filter_by(id=user_id).first()
                if not user:
                    return {'success': False, 'error': 'User not found'}
                
                user.subscription_tier = tier
                session.commit()
                
                return {'success': True, 'subscription_tier': tier}
                
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    @staticmethod
    def check_daily_quota(user_id: int, action: str = 'check') -> Dict:
        """Check if user has remaining quota for the day"""
        try:
            with get_db() as session:
                user = session.query(User).filter_by(id=user_id).first()
                if not user:
                    return {'success': False, 'error': 'User not found'}
                
                # Reset quota if new day
                now = datetime.utcnow()
                if user.daily_checks_reset.date() < now.date():
                    user.daily_checks_used = 0
                    user.daily_checks_reset = now
                    user.evidence_packages_used = 0
                    user.evidence_packages_reset = now
                    session.commit()
                
                # Check limits based on subscription tier
                limits = {
                    'free': {'checks': 10, 'evidence_packages': 0},
                    'pro': {'checks': float('inf'), 'evidence_packages': 5},
                    'business': {'checks': float('inf'), 'evidence_packages': float('inf')},
                    'enterprise': {'checks': float('inf'), 'evidence_packages': float('inf')}
                }
                
                tier_limits = limits.get(user.subscription_tier, limits['free'])
                
                if action == 'check':
                    has_quota = user.daily_checks_used < tier_limits['checks']
                    return {
                        'success': True,
                        'has_quota': has_quota,
                        'used': user.daily_checks_used,
                        'limit': tier_limits['checks'],
                        'tier': user.subscription_tier
                    }
                elif action == 'evidence_package':
                    has_quota = user.evidence_packages_used < tier_limits['evidence_packages']
                    return {
                        'success': True,
                        'has_quota': has_quota,
                        'used': user.evidence_packages_used,
                        'limit': tier_limits['evidence_packages'],
                        'tier': user.subscription_tier
                    }
                
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    @staticmethod
    def increment_usage(user_id: int, action: str = 'check') -> Dict:
        """Increment usage counter"""
        try:
            with get_db() as session:
                user = session.query(User).filter_by(id=user_id).first()
                if not user:
                    return {'success': False, 'error': 'User not found'}
                
                if action == 'check':
                    user.daily_checks_used += 1
                elif action == 'evidence_package':
                    user.evidence_packages_used += 1
                
                session.commit()
                return {'success': True}
                
        except Exception as e:
            return {'success': False, 'error': str(e)}


# Initialize tables on import (idempotent - safe to call multiple times)
try:
    AuthSystem.init_tables()
except:
    pass  # Will be created on first use if init fails
