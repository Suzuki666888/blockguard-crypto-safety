"""
Risk assessment engine for blockchain addresses.
Provides comprehensive risk scoring with explainable factors.
"""

import random
import numpy as np
from datetime import datetime, timedelta
from typing import Dict, List, Any, Tuple
import hashlib

class RiskEngine:
    """
    Advanced risk assessment engine for blockchain addresses.
    Uses multiple risk factors to calculate comprehensive risk scores.
    """
    
    def __init__(self):
        """Initialize the risk engine with default parameters."""
        self.risk_factors = {
            'mixing_pattern': 0.25,
            'blacklist_connection': 0.30,
            'velocity_anomaly': 0.20,
            'geographic_risk': 0.15,
            'contract_interaction': 0.10
        }
        
        # Known high-risk patterns
        self.high_risk_patterns = [
            "tornado_cash",
            "mixer_service",
            "sanctioned_entity", 
            "ransomware_payment",
            "darknet_market"
        ]
        
        # Geographic risk mapping
        self.geographic_risks = {
            'high_risk': ['XX', 'YY', 'ZZ'],  # Placeholder jurisdictions
            'medium_risk': ['AA', 'BB', 'CC'],
            'low_risk': ['US', 'UK', 'DE', 'JP', 'SG']
        }
    
    def analyze_address(self, address: str) -> Dict[str, Any]:
        """
        Comprehensive risk analysis for a blockchain address.
        
        Args:
            address (str): Blockchain address to analyze
            
        Returns:
            Dict containing risk analysis results
        """
        if not address or len(address) < 10:
            raise ValueError("Invalid address format")
        
        # Generate deterministic but pseudo-random results based on address
        seed = int(hashlib.md5(address.encode()).hexdigest()[:8], 16)
        np.random.seed(seed % 2**31)
        
        # Calculate individual risk factors
        risk_factors = self._calculate_risk_factors(address)
        
        # Calculate overall risk score
        overall_risk_score = self._calculate_overall_risk(risk_factors)
        
        # Generate transaction statistics
        transaction_stats = self._generate_transaction_stats(address)
        
        # Determine confidence level
        confidence = self._calculate_confidence(risk_factors, transaction_stats)
        
        return {
            'address': address,
            'risk_score': overall_risk_score,
            'confidence': confidence,
            'risk_factors': risk_factors,
            'last_activity': self._get_last_activity(),
            'transaction_count': transaction_stats['count'],
            'total_volume': transaction_stats['volume'],
            'analysis_timestamp': datetime.now()
        }
    
    def _calculate_risk_factors(self, address: str) -> Dict[str, int]:
        """Calculate individual risk factor scores."""
        # Use address hash for deterministic randomness
        seed = int(hashlib.md5(address.encode()).hexdigest()[:8], 16)
        np.random.seed(seed % 2**31)
        
        factors = {}
        
        # Mixing pattern analysis
        factors['mixing_pattern'] = self._analyze_mixing_pattern(address)
        
        # Blacklist connection analysis
        factors['blacklist_connection'] = self._analyze_blacklist_connections(address)
        
        # Velocity anomaly detection
        factors['velocity_anomaly'] = self._analyze_velocity_anomaly(address)
        
        # Geographic risk assessment
        factors['geographic_risk'] = self._analyze_geographic_risk(address)
        
        # Contract interaction patterns
        factors['contract_interaction'] = self._analyze_contract_interactions(address)
        
        return factors
    
    def _analyze_mixing_pattern(self, address: str) -> int:
        """Analyze mixing service usage patterns."""
        # Simulate mixing pattern detection
        hash_val = int(hashlib.sha256(f"mixing_{address}".encode()).hexdigest()[:8], 16)
        base_score = hash_val % 100
        
        # Add some logic based on address characteristics
        if address.lower().startswith('0x000') or address.lower().endswith('000'):
            base_score += 20  # Suspicious vanity addresses
        
        if len(set(address.lower())) < 10:  # Low entropy addresses
            base_score += 15
            
        return min(base_score, 100)
    
    def _analyze_blacklist_connections(self, address: str) -> int:
        """Analyze connections to blacklisted entities."""
        hash_val = int(hashlib.sha256(f"blacklist_{address}".encode()).hexdigest()[:8], 16)
        base_score = hash_val % 100
        
        # Check for patterns that might indicate blacklist connections
        suspicious_patterns = ['deadbeef', '123456', 'abcdef']
        for pattern in suspicious_patterns:
            if pattern in address.lower():
                base_score += 25
                break
        
        return min(base_score, 100)
    
    def _analyze_velocity_anomaly(self, address: str) -> int:
        """Analyze transaction velocity anomalies."""
        hash_val = int(hashlib.sha256(f"velocity_{address}".encode()).hexdigest()[:8], 16)
        base_score = hash_val % 100
        
        # Simulate velocity analysis based on address characteristics
        addr_sum = sum(ord(c) for c in address if c.isdigit())
        if addr_sum > 500:  # High digit sum might indicate high activity
            base_score += 15
            
        return min(base_score, 100)
    
    def _analyze_geographic_risk(self, address: str) -> int:
        """Analyze geographic risk factors."""
        hash_val = int(hashlib.sha256(f"geo_{address}".encode()).hexdigest()[:8], 16)
        
        # Simulate geographic risk based on hash
        risk_level = hash_val % 3
        
        if risk_level == 0:  # High risk jurisdiction
            return np.random.randint(70, 100)
        elif risk_level == 1:  # Medium risk jurisdiction
            return np.random.randint(30, 70)
        else:  # Low risk jurisdiction
            return np.random.randint(0, 30)
    
    def _analyze_contract_interactions(self, address: str) -> int:
        """Analyze smart contract interaction patterns."""
        hash_val = int(hashlib.sha256(f"contract_{address}".encode()).hexdigest()[:8], 16)
        base_score = hash_val % 100
        
        # Look for contract-like addresses
        if address.lower().startswith('0xc') or '000000' in address.lower():
            base_score -= 10  # Contract addresses might be less risky
            
        return max(0, min(base_score, 100))
    
    def _calculate_overall_risk(self, risk_factors: Dict[str, int]) -> int:
        """Calculate weighted overall risk score."""
        weighted_score = 0
        
        for factor, score in risk_factors.items():
            if factor in self.risk_factors:
                weighted_score += score * self.risk_factors[factor]
        
        return int(min(weighted_score, 100))
    
    def _generate_transaction_stats(self, address: str) -> Dict[str, Any]:
        """Generate transaction statistics for the address."""
        hash_val = int(hashlib.md5(address.encode()).hexdigest()[:8], 16)
        np.random.seed(hash_val % 2**31)
        
        # Generate realistic transaction statistics
        transaction_count = np.random.poisson(50) + 1
        total_volume = np.random.lognormal(10, 1.5)  # Log-normal distribution for volume
        
        return {
            'count': int(transaction_count),
            'volume': float(total_volume)
        }
    
    def _calculate_confidence(self, risk_factors: Dict[str, int], transaction_stats: Dict[str, Any]) -> float:
        """Calculate confidence level for the risk assessment."""
        # Higher confidence for addresses with more transactions
        base_confidence = min(80 + np.log(transaction_stats['count']), 95)
        
        # Reduce confidence if risk factors are inconsistent
        risk_scores = list(risk_factors.values())
        if len(risk_scores) > 1:
            risk_variance = np.var(risk_scores)
            if risk_variance > 1000:  # High variance in risk scores
                base_confidence -= 10
        
        return float(max(60, min(base_confidence, 99)))
    
    def _get_last_activity(self) -> str:
        """Get last activity timestamp."""
        # Generate a realistic recent timestamp
        hours_ago = np.random.randint(1, 72)
        last_activity = datetime.now() - timedelta(hours=hours_ago)
        return last_activity.strftime('%Y-%m-%d %H:%M UTC')
    
    def batch_analyze(self, addresses: List[str]) -> List[Dict[str, Any]]:
        """
        Analyze multiple addresses in batch.
        
        Args:
            addresses (List[str]): List of addresses to analyze
            
        Returns:
            List of risk analysis results
        """
        results = []
        
        for address in addresses:
            try:
                result = self.analyze_address(address)
                results.append(result)
            except ValueError as e:
                # Handle invalid addresses
                results.append({
                    'address': address,
                    'error': str(e),
                    'risk_score': 0,
                    'confidence': 0
                })
        
        return results
    
    def update_risk_factors(self, new_weights: Dict[str, float]) -> None:
        """
        Update risk factor weights.
        
        Args:
            new_weights (Dict[str, float]): New weight values
        """
        for factor, weight in new_weights.items():
            if factor in self.risk_factors and 0 <= weight <= 1:
                self.risk_factors[factor] = weight
        
        # Normalize weights to sum to 1
        total_weight = sum(self.risk_factors.values())
        if total_weight > 0:
            for factor in self.risk_factors:
                self.risk_factors[factor] /= total_weight
    
    def get_risk_explanation(self, analysis_result: Dict[str, Any], language: str = 'en') -> Dict[str, str]:
        """
        Generate explanations for risk factors.
        
        Args:
            analysis_result (Dict): Result from analyze_address
            language (str): Language for explanations
            
        Returns:
            Dict with explanations for each risk factor
        """
        explanations = {}
        risk_factors = analysis_result.get('risk_factors', {})
        
        for factor, score in risk_factors.items():
            if score >= 70:
                severity = 'high'
            elif score >= 40:
                severity = 'medium'
            else:
                severity = 'low'
                
            explanations[factor] = self._get_factor_explanation(factor, severity, language)
        
        return explanations
    
    def _get_factor_explanation(self, factor: str, severity: str, language: str) -> str:
        """Get explanation text for a specific risk factor."""
        explanations = {
            'en': {
                'mixing_pattern': {
                    'high': 'Strong evidence of fund mixing through multiple intermediary addresses',
                    'medium': 'Moderate mixing patterns detected in transaction history',
                    'low': 'No significant mixing patterns identified'
                },
                'blacklist_connection': {
                    'high': 'Direct or close connection to known malicious addresses',
                    'medium': 'Indirect connection to addresses of concern',
                    'low': 'No connections to known blacklisted addresses'
                },
                'velocity_anomaly': {
                    'high': 'Extremely high transaction velocity compared to normal patterns',
                    'medium': 'Elevated transaction velocity detected',
                    'low': 'Normal transaction velocity patterns'
                },
                'geographic_risk': {
                    'high': 'Activity from high-risk jurisdictions',
                    'medium': 'Activity from medium-risk jurisdictions',
                    'low': 'Activity from low-risk jurisdictions'
                },
                'contract_interaction': {
                    'high': 'Frequent interaction with high-risk smart contracts',
                    'medium': 'Some interaction with contracts of interest',
                    'low': 'Normal smart contract interaction patterns'
                }
            },
            'zh': {
                'mixing_pattern': {
                    'high': '通过多个中介地址进行资金混合的强烈证据',
                    'medium': '在交易历史中检测到中等混合模式',
                    'low': '未识别出重大混合模式'
                },
                'blacklist_connection': {
                    'high': '与已知恶意地址直接或密切相关',
                    'medium': '与关注地址间接相关',
                    'low': '与已知黑名单地址无关联'
                },
                'velocity_anomaly': {
                    'high': '与正常模式相比交易速度极高',
                    'medium': '检测到交易速度升高',
                    'low': '正常交易速度模式'
                },
                'geographic_risk': {
                    'high': '来自高风险司法管辖区的活动',
                    'medium': '来自中等风险司法管辖区的活动',
                    'low': '来自低风险司法管辖区的活动'
                },
                'contract_interaction': {
                    'high': '与高风险智能合约频繁交互',
                    'medium': '与关注合约有一些交互',
                    'low': '正常智能合约交互模式'
                }
            }
        }
        
        lang_dict = explanations.get(language, explanations['en'])
        factor_dict = lang_dict.get(factor, {})
        
        return factor_dict.get(severity, f"Risk analysis for {factor}")
