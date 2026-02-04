"""
Freemium Quota Management
Enforces usage limits for free and paid users
"""

from typing import Dict, Optional
from utils.toc_db_operations import reset_daily_limits_if_needed, get_user_by_email, get_user_by_wallet
from datetime import datetime, timedelta

# Subscription tier limits
TIER_LIMITS = {
    'free': {
        'daily_queries': 10,
        'daily_exports': 2,
        'watchlist_size': 5,
        'evidence_packages': 0,  # Not allowed
        'graph_depth': 2,  # Limited graph exploration
        'api_access': False
    },
    'basic': {
        'daily_queries': 100,
        'daily_exports': 20,
        'watchlist_size': 50,
        'evidence_packages': 5,
        'graph_depth': 3,
        'api_access': False
    },
    'pro': {
        'daily_queries': 1000,
        'daily_exports': 100,
        'watchlist_size': 500,
        'evidence_packages': 50,
        'graph_depth': 5,
        'api_access': True
    },
    'enterprise': {
        'daily_queries': -1,  # Unlimited
        'daily_exports': -1,
        'watchlist_size': -1,
        'evidence_packages': -1,
        'graph_depth': 10,
        'api_access': True
    }
}


class QuotaManager:
    """Manage and enforce usage quotas for freemium model."""
    
    def __init__(self):
        self.tier_limits = TIER_LIMITS
    
    def check_query_quota(self, user_id: int) -> Dict:
        """
        Check if user has remaining query quota.
        
        Returns:
            {
                'allowed': bool,
                'remaining': int,
                'limit': int,
                'resets_at': str,
                'upgrade_required': bool
            }
        """
        from utils.database import fetch_one
        
        # Reset daily limits if needed
        reset_daily_limits_if_needed(user_id)
        
        # Get user's current usage
        query = """
            SELECT subscription_tier, daily_query_count, last_reset_date
            FROM users
            WHERE id = :user_id
        """
        result = fetch_one(query, {'user_id': user_id})
        
        if not result:
            return {
                'allowed': False,
                'remaining': 0,
                'limit': 0,
                'resets_at': None,
                'upgrade_required': True,
                'message': 'User not found'
            }
        
        tier = result[0] or 'free'
        current_count = result[1] or 0
        last_reset = result[2]
        
        limit = self.tier_limits[tier]['daily_queries']
        
        # Unlimited tiers (-1)
        if limit == -1:
            return {
                'allowed': True,
                'remaining': -1,  # Unlimited
                'limit': -1,
                'resets_at': None,
                'upgrade_required': False
            }
        
        # Check if limit exceeded
        remaining = max(0, limit - current_count)
        allowed = current_count < limit
        
        # Calculate reset time (next day at midnight)
        if last_reset:
            next_reset = datetime.combine(
                last_reset + timedelta(days=1),
                datetime.min.time()
            )
        else:
            next_reset = datetime.combine(
                datetime.now().date() + timedelta(days=1),
                datetime.min.time()
            )
        
        return {
            'allowed': allowed,
            'remaining': remaining,
            'limit': limit,
            'resets_at': next_reset.isoformat(),
            'upgrade_required': not allowed,
            'message': f'Daily limit: {current_count}/{limit} queries used'
        }
    
    def check_export_quota(self, user_id: int) -> Dict:
        """Check if user has remaining export quota."""
        from utils.database import fetch_one
        
        reset_daily_limits_if_needed(user_id)
        
        query = """
            SELECT subscription_tier, daily_export_count
            FROM users
            WHERE id = :user_id
        """
        result = fetch_one(query, {'user_id': user_id})
        
        if not result:
            return {'allowed': False, 'remaining': 0, 'upgrade_required': True}
        
        tier = result[0] or 'free'
        current_count = result[1] or 0
        
        limit = self.tier_limits[tier]['daily_exports']
        
        if limit == -1:
            return {'allowed': True, 'remaining': -1, 'upgrade_required': False}
        
        return {
            'allowed': current_count < limit,
            'remaining': max(0, limit - current_count),
            'limit': limit,
            'upgrade_required': current_count >= limit
        }
    
    def check_evidence_package_quota(self, user_id: int) -> Dict:
        """Check if user can generate evidence packages."""
        from utils.database import fetch_one
        
        query = """
            SELECT subscription_tier, 
                   (SELECT COUNT(*) FROM evidence_packages WHERE user_id = :user_id) as package_count
            FROM users
            WHERE id = :user_id
        """
        result = fetch_one(query, {'user_id': user_id})
        
        if not result:
            return {'allowed': False, 'message': 'User not found'}
        
        tier = result[0] or 'free'
        current_count = result[1] or 0
        
        limit = self.tier_limits[tier]['evidence_packages']
        
        if limit == 0:
            return {
                'allowed': False,
                'message': 'Evidence packages not available on free tier',
                'upgrade_required': True
            }
        
        if limit == -1:
            return {'allowed': True, 'upgrade_required': False}
        
        return {
            'allowed': current_count < limit,
            'remaining': max(0, limit - current_count),
            'limit': limit,
            'upgrade_required': current_count >= limit
        }
    
    def check_watchlist_quota(self, user_id: int) -> Dict:
        """Check if user can add more addresses to watchlist."""
        from utils.database import fetch_one
        
        query = """
            SELECT subscription_tier,
                   (SELECT COUNT(*) FROM watchlists WHERE user_id = :user_id) as watchlist_count
            FROM users
            WHERE id = :user_id
        """
        result = fetch_one(query, {'user_id': user_id})
        
        if not result:
            return {'allowed': False, 'message': 'User not found'}
        
        tier = result[0] or 'free'
        current_count = result[1] or 0
        
        limit = self.tier_limits[tier]['watchlist_size']
        
        if limit == -1:
            return {'allowed': True, 'upgrade_required': False}
        
        return {
            'allowed': current_count < limit,
            'remaining': max(0, limit - current_count),
            'limit': limit,
            'upgrade_required': current_count >= limit
        }
    
    def get_tier_features(self, tier: str) -> Dict:
        """Get all features for a subscription tier."""
        return self.tier_limits.get(tier, self.tier_limits['free'])
    
    def get_upgrade_recommendation(self, user_id: int) -> Optional[str]:
        """Get upgrade recommendation based on usage patterns."""
        from utils.database import fetch_one
        
        query = """
            SELECT subscription_tier, daily_query_count, daily_export_count
            FROM users
            WHERE id = :user_id
        """
        result = fetch_one(query, {'user_id': user_id})
        
        if not result:
            return None
        
        tier = result[0] or 'free'
        query_count = result[1] or 0
        export_count = result[2] or 0
        
        limits = self.tier_limits[tier]
        
        # Check if user is hitting limits frequently
        if tier == 'free':
            if query_count >= limits['daily_queries'] * 0.8:
                return 'basic'
        elif tier == 'basic':
            if query_count >= limits['daily_queries'] * 0.8:
                return 'pro'
        
        return None


# Global instance
quota_manager = QuotaManager()


def enforce_query_quota(user_id: int) -> bool:
    """
    Enforce query quota before allowing a query.
    Returns True if allowed, False if quota exceeded.
    """
    quota_check = quota_manager.check_query_quota(user_id)
    return quota_check['allowed']


def enforce_export_quota(user_id: int) -> bool:
    """Enforce export quota before allowing an export."""
    quota_check = quota_manager.check_export_quota(user_id)
    return quota_check['allowed']
