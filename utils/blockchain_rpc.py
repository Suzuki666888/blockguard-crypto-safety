"""
Blockchain RPC Integration
Supports Ethereum, Polygon, BSC, and other EVM chains
"""

import os
import requests
from typing import Dict, List, Optional
from datetime import datetime
import json

class BlockchainRPC:
    """
    Unified RPC client for blockchain queries.
    Supports public nodes and private API keys (Alchemy, Infura, etc.)
    """
    
    def __init__(self, chain: str = 'ethereum'):
        self.chain = chain
        self.rpc_url = self._get_rpc_url(chain)
        self.api_key = os.environ.get('ALCHEMY_API_KEY') or os.environ.get('INFURA_API_KEY')
        
    def _get_rpc_url(self, chain: str) -> str:
        """Get RPC URL for specified chain."""
        # Check for custom RPC URLs in environment
        env_key = f'{chain.upper()}_RPC_URL'
        if os.environ.get(env_key):
            return os.environ.get(env_key)
        
        # Use Alchemy if API key available
        alchemy_key = os.environ.get('ALCHEMY_API_KEY')
        if alchemy_key:
            chain_urls = {
                'ethereum': f"https://eth-mainnet.g.alchemy.com/v2/{alchemy_key}",
                'polygon': f"https://polygon-mainnet.g.alchemy.com/v2/{alchemy_key}",
                'arbitrum': f"https://arb-mainnet.g.alchemy.com/v2/{alchemy_key}",
                'optimism': f"https://opt-mainnet.g.alchemy.com/v2/{alchemy_key}",
            }
            if chain in chain_urls:
                return chain_urls[chain]
        
        # Use Infura if API key available
        infura_key = os.environ.get('INFURA_API_KEY')
        if infura_key:
            chain_urls = {
                'ethereum': f"https://mainnet.infura.io/v3/{infura_key}",
                'polygon': f"https://polygon-mainnet.infura.io/v3/{infura_key}",
                'arbitrum': f"https://arbitrum-mainnet.infura.io/v3/{infura_key}",
                'optimism': f"https://optimism-mainnet.infura.io/v3/{infura_key}",
            }
            if chain in chain_urls:
                return chain_urls[chain]
        
        # Public RPC endpoints (rate-limited)
        public_rpcs = {
            'ethereum': 'https://eth.public-rpc.com',
            'polygon': 'https://polygon-rpc.com',
            'bsc': 'https://bsc-dataseed.binance.org',
            'arbitrum': 'https://arb1.arbitrum.io/rpc',
            'optimism': 'https://mainnet.optimism.io'
        }
        
        return public_rpcs.get(chain, 'https://eth.public-rpc.com')
    
    def _rpc_call(self, method: str, params: List) -> Dict:
        """Make JSON-RPC call to blockchain node."""
        payload = {
            'jsonrpc': '2.0',
            'method': method,
            'params': params,
            'id': 1
        }
        
        try:
            response = requests.post(
                self.rpc_url,
                json=payload,
                headers={'Content-Type': 'application/json'},
                timeout=10
            )
            response.raise_for_status()
            result = response.json()
            
            if 'error' in result:
                raise Exception(f"RPC Error: {result['error']}")
            
            return result.get('result')
        except requests.RequestException as e:
            # Fallback to mock data for demo if RPC fails
            return None
    
    def get_transaction_count(self, address: str) -> int:
        """Get number of transactions for an address."""
        result = self._rpc_call('eth_getTransactionCount', [address, 'latest'])
        if result:
            return int(result, 16)  # Convert hex to int
        # Mock data for demo
        return 42
    
    def get_balance(self, address: str) -> float:
        """Get ETH balance for an address."""
        result = self._rpc_call('eth_getBalance', [address, 'latest'])
        if result:
            wei = int(result, 16)
            return wei / 1e18  # Convert wei to ETH
        # Mock data for demo
        return 1.5
    
    def get_transaction_history(self, address: str, limit: int = 100) -> List[Dict]:
        """
        Get transaction history for an address.
        Note: This requires Etherscan/block explorer API for full history.
        RPC alone cannot provide tx history efficiently.
        """
        # This would typically use Etherscan API
        # For demo, return simulated transactions
        return self._generate_mock_transactions(address, limit)
    
    def analyze_transaction_patterns(self, address: str) -> Dict:
        """
        Analyze transaction patterns for risk indicators.
        """
        # Get transaction count and balance
        tx_count = self.get_transaction_count(address)
        balance = self.get_balance(address)
        
        # Get recent transactions
        transactions = self.get_transaction_history(address, 50)
        
        # Analyze patterns
        risk_indicators = {
            'high_velocity': False,
            'mixer_interaction': False,
            'new_address': False,
            'suspicious_patterns': []
        }
        
        # Check for high velocity (many txs in short time)
        if tx_count > 100:
            recent_tx_times = [tx.get('timestamp', 0) for tx in transactions[:10]]
            if recent_tx_times and len(recent_tx_times) > 5:
                time_diff = max(recent_tx_times) - min(recent_tx_times)
                if time_diff < 3600:  # 10 txs in 1 hour
                    risk_indicators['high_velocity'] = True
                    risk_indicators['suspicious_patterns'].append(
                        'High transaction velocity detected'
                    )
        
        # Check for new address
        if tx_count < 5:
            risk_indicators['new_address'] = True
            risk_indicators['suspicious_patterns'].append(
                'Address is relatively new with limited history'
            )
        
        # Check for mixer interaction (Tornado Cash addresses)
        tornado_cash_addresses = [
            '0x8888888888888888888888888888888888888888',  # Example
            # Add more known mixer addresses
        ]
        
        for tx in transactions:
            if tx.get('to', '').lower() in [addr.lower() for addr in tornado_cash_addresses]:
                risk_indicators['mixer_interaction'] = True
                risk_indicators['suspicious_patterns'].append(
                    'Interaction with known mixer detected'
                )
                break
        
        return {
            'address': address,
            'transaction_count': tx_count,
            'balance': balance,
            'risk_indicators': risk_indicators,
            'last_activity': datetime.now().isoformat()
        }
    
    def _generate_mock_transactions(self, address: str, limit: int) -> List[Dict]:
        """Generate mock transaction data for demo purposes."""
        import hashlib
        import random
        
        # Deterministic random based on address
        seed = int(hashlib.sha256(address.encode()).hexdigest(), 16) % (2**32)
        random.seed(seed)
        
        transactions = []
        base_time = int(datetime.now().timestamp())
        
        for i in range(min(limit, 20)):
            tx_hash = f"0x{hashlib.sha256(f'{address}{i}'.encode()).hexdigest()}"
            tx_type = random.choice(['sent', 'received'])
            
            transactions.append({
                'hash': tx_hash,
                'from': address if tx_type == 'sent' else f"0x{random.randbytes(20).hex()}",
                'to': f"0x{random.randbytes(20).hex()}" if tx_type == 'sent' else address,
                'value': round(random.uniform(0.01, 5.0), 4),
                'timestamp': base_time - (i * random.randint(3600, 86400)),
                'block_number': 18000000 - i * random.randint(1, 100),
                'gas_used': random.randint(21000, 100000),
                'type': tx_type
            })
        
        return transactions
    
    def get_address_labels(self, address: str) -> Dict:
        """
        Get known labels for an address from public sources.
        This would integrate with Etherscan, blockchain.com, etc.
        """
        # In production, query Etherscan API
        # For demo, check if address matches known patterns
        
        known_labels = {
            '0x1234567890123456789012345678901234567890': {
                'label': 'Known Scammer',
                'source': 'ChainAbuse',
                'type': 'malicious'
            },
            '0x5555555555555555555555555555555555555555': {
                'label': 'Stolen Funds',
                'source': 'PolyNetwork Hack',
                'type': 'stolen'
            },
            # Add more known addresses
        }
        
        return known_labels.get(address.lower(), {
            'label': 'Unknown',
            'source': None,
            'type': 'unknown'
        })


class ENSResolver:
    """Resolve ENS domain names to Ethereum addresses."""
    
    def __init__(self):
        self.ens_registry = '0x00000000000C2E074eC69A0dFb2997BA6C7d2e1e'
        
    def resolve_name(self, ens_name: str) -> Optional[str]:
        """
        Resolve ENS name to Ethereum address.
        Note: Requires ENS contract interaction or API.
        """
        # This would use web3.py ENS resolver
        # For demo, return mock data for common names
        
        mock_ens = {
            'vitalik.eth': '0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045',
            'nick.eth': '0xb8c2C29ee19D8307cb7255e1Cd9CbDE883A267d5',
            # Add more for demo
        }
        
        return mock_ens.get(ens_name.lower())
    
    def reverse_resolve(self, address: str) -> Optional[str]:
        """
        Reverse resolve address to ENS name.
        """
        # This would use web3.py reverse ENS resolver
        # For demo, return mock data
        
        mock_reverse = {
            '0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045': 'vitalik.eth',
            '0xb8c2C29ee19D8307cb7255e1Cd9CbDE883A267d5': 'nick.eth',
        }
        
        return mock_reverse.get(address)


# Global instances
eth_rpc = BlockchainRPC('ethereum')
ens_resolver = ENSResolver()


def quick_address_analysis(address: str, chain: str = 'ethereum') -> Dict:
    """Quick analysis of an address."""
    rpc = BlockchainRPC(chain)
    analysis = rpc.analyze_transaction_patterns(address)
    labels = rpc.get_address_labels(address)
    
    return {
        **analysis,
        'labels': labels,
        'chain': chain
    }
