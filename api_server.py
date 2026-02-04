"""
BlockGuard API Server
REST API for Chrome Extension and external integrations
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from utils.address_risk_api import quick_risk_check
from utils.toc_db_operations import (
    create_user, get_user_by_email, get_user_by_wallet,
    add_to_watchlist, get_user_watchlist, log_query
)
from utils.quota_manager import enforce_query_quota, quota_manager
from datetime import datetime

app = Flask(__name__)
CORS(app)  # Enable CORS for Chrome extension

@app.route('/api/check-risk', methods=['POST', 'OPTIONS'])
def check_risk():
    """
    Check address risk score.
    POST body: { "address": "0x..." }
    """
    if request.method == 'OPTIONS':
        return jsonify({'status': 'ok'}), 200
    
    data = request.json
    address = data.get('address', '').strip()
    
    if not address:
        return jsonify({
            'error': True,
            'message': 'Address is required'
        }), 400
    
    # Check if address is valid
    if not (address.startswith('0x') or address.endswith('.eth')):
        return jsonify({
            'error': True,
            'message': 'Invalid address format'
        }), 400
    
    # For demo, use guest user (user_id = 0)
    # In production, get user from session/token
    user_id = data.get('user_id', 0)
    
    # Apply quota limits to all requests (including guests)
    # Guest users have stricter rate limits
    from flask import session
    import hashlib
    
    if user_id == 0:
        # For guest users, use IP-based rate limiting
        # In production, use Redis or similar for distributed rate limiting
        client_ip = request.remote_addr
        guest_id = f"guest_{hashlib.md5(client_ip.encode()).hexdigest()[:8]}"
        
        # Simple in-memory rate limit for guests (10 requests per hour)
        # In production, implement proper rate limiting with Redis
        if not hasattr(app, 'guest_limits'):
            app.guest_limits = {}
        
        current_time = datetime.now()
        if guest_id in app.guest_limits:
            last_request, count = app.guest_limits[guest_id]
            if (current_time - last_request).total_seconds() < 3600:  # Within 1 hour
                if count >= 10:
                    return jsonify({
                        'error': True,
                        'message': 'Guest rate limit exceeded. Please register for unlimited access.',
                        'upgrade_required': True
                    }), 429
                app.guest_limits[guest_id] = (current_time, count + 1)
            else:
                app.guest_limits[guest_id] = (current_time, 1)
        else:
            app.guest_limits[guest_id] = (current_time, 1)
    else:
        # Check quota for registered users
        if not enforce_query_quota(user_id):
            quota_info = quota_manager.check_query_quota(user_id)
            return jsonify({
                'error': True,
                'message': 'Daily query limit exceeded',
                'quota': quota_info,
                'upgrade_required': True
            }), 429
    
    # Get risk score
    chain = data.get('chain', 'ethereum')
    language = data.get('language', 'zh')
    
    try:
        risk_data = quick_risk_check(address, chain, language)
        
        # Add recommendation
        from utils.address_risk_api import risk_scorer
        risk_data['recommendation'] = risk_scorer.get_recommendation(
            risk_data['risk_score'], 
            language
        )
        
        # Log query for registered users
        if user_id > 0:
            log_query(
                user_id=user_id,
                address=address,
                risk_score=risk_data['risk_score'],
                query_type='extension',
                result_summary=f"{risk_data['risk_level']} risk"
            )
        
        return jsonify(risk_data), 200
        
    except Exception as e:
        print(f"Risk check error: {str(e)}")
        return jsonify({
            'error': True,
            'message': 'Risk check failed',
            'details': str(e)
        }), 500


@app.route('/api/watchlist', methods=['GET', 'POST', 'DELETE'])
def watchlist():
    """Manage user watchlist."""
    user_id = request.args.get('user_id', type=int)
    
    if not user_id:
        return jsonify({'error': 'user_id required'}), 400
    
    if request.method == 'GET':
        # Get watchlist
        items = get_user_watchlist(user_id)
        return jsonify({'watchlist': items}), 200
    
    elif request.method == 'POST':
        # Add to watchlist
        data = request.json
        address = data.get('address')
        label = data.get('label')
        risk_threshold = data.get('risk_threshold', 70)
        
        if not address:
            return jsonify({'error': 'address required'}), 400
        
        # Check quota
        quota_check = quota_manager.check_watchlist_quota(user_id)
        if not quota_check['allowed']:
            return jsonify({
                'error': 'Watchlist limit reached',
                'quota': quota_check
            }), 429
        
        add_to_watchlist(user_id, address, label, risk_threshold)
        return jsonify({'success': True}), 200
    
    elif request.method == 'DELETE':
        # Remove from watchlist
        address = request.args.get('address')
        if not address:
            return jsonify({'error': 'address required'}), 400
        
        from utils.toc_db_operations import remove_from_watchlist
        remove_from_watchlist(user_id, address)
        return jsonify({'success': True}), 200


@app.route('/api/user/quota', methods=['GET'])
def get_quota():
    """Get user quota information."""
    user_id = request.args.get('user_id', type=int)
    
    if not user_id:
        return jsonify({'error': 'user_id required'}), 400
    
    query_quota = quota_manager.check_query_quota(user_id)
    export_quota = quota_manager.check_export_quota(user_id)
    watchlist_quota = quota_manager.check_watchlist_quota(user_id)
    
    return jsonify({
        'query': query_quota,
        'export': export_quota,
        'watchlist': watchlist_quota
    }), 200


@app.route('/api/batch-check', methods=['POST'])
def batch_check():
    """Batch address risk check."""
    data = request.json
    addresses = data.get('addresses', [])
    user_id = data.get('user_id', 0)
    
    if not addresses or not isinstance(addresses, list):
        return jsonify({'error': 'addresses array required'}), 400
    
    if len(addresses) > 100:
        return jsonify({'error': 'Maximum 100 addresses per batch'}), 400
    
    # Check quota
    if user_id > 0:
        quota_check = quota_manager.check_query_quota(user_id)
        if quota_check['remaining'] < len(addresses):
            return jsonify({
                'error': 'Insufficient quota for batch check',
                'quota': quota_check
            }), 429
    
    # Check all addresses
    from utils.address_risk_api import risk_scorer
    results = []
    
    for address in addresses:
        try:
            risk_data = quick_risk_check(address, 'ethereum', 'zh')
            results.append(risk_data)
        except Exception as e:
            results.append({
                'address': address,
                'error': str(e),
                'risk_score': 0
            })
    
    return jsonify({'results': results}), 200


@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint."""
    return jsonify({
        'status': 'ok',
        'timestamp': datetime.now().isoformat(),
        'service': 'BlockGuard API'
    }), 200


@app.route('/api/stats', methods=['GET'])
def stats():
    """Get platform statistics."""
    from utils.database import fetch_one
    
    # Get database stats
    total_users_query = "SELECT COUNT(*) FROM users"
    total_addresses_query = "SELECT COUNT(*) FROM malicious_addresses"
    total_queries_query = "SELECT COUNT(*) FROM query_history"
    
    total_users = fetch_one(total_users_query)[0] if fetch_one(total_users_query) else 0
    total_addresses = fetch_one(total_addresses_query)[0] if fetch_one(total_addresses_query) else 0
    total_queries = fetch_one(total_queries_query)[0] if fetch_one(total_queries_query) else 0
    
    return jsonify({
        'total_users': total_users,
        'total_malicious_addresses': total_addresses,
        'total_queries': total_queries,
        'timestamp': datetime.now().isoformat()
    }), 200


if __name__ == '__main__':
    # Run on port 5001 (separate from Streamlit on 5000)
    app.run(host='0.0.0.0', port=5001, debug=False)
