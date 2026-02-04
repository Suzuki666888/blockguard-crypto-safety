"""
Address Risk Scoring API for To-C Product
Provides 0-100 risk score + 3 concise reasons
"""

from typing import Dict, List, Tuple
from datetime import datetime
import hashlib
from utils.toc_db_operations import (
    check_malicious_address, 
    get_cached_transaction_data,
    cache_transaction_data
)

class AddressRiskScorer:
    """
    Simplified risk scoring engine for To-C product.
    Returns risk score (0-100) and top 3 reasons.
    """
    
    def __init__(self):
        self.risk_categories = {
            'scam': {'weight': 35, 'description_en': 'Known scam address', 'description_zh': '已知诈骗地址'},
            'phishing': {'weight': 35, 'description_en': 'Phishing attack address', 'description_zh': '钓鱼攻击地址'},
            'stolen': {'weight': 40, 'description_en': 'Stolen funds address', 'description_zh': '被盗资金地址'},
            'mixer': {'weight': 30, 'description_en': 'Mixer/Tornado Cash interaction', 'description_zh': '混币器/Tornado Cash交互'},
            'sanctions': {'weight': 45, 'description_en': 'Sanctioned address', 'description_zh': '制裁名单地址'},
            'high_velocity': {'weight': 25, 'description_en': 'Rapid fund splitting pattern', 'description_zh': '快速资金拆分模式'},
            'bridge_abuse': {'weight': 20, 'description_en': 'Suspicious cross-chain activity', 'description_zh': '可疑跨链活动'},
            'new_address': {'weight': 15, 'description_en': 'New address with limited history', 'description_zh': '新地址历史记录有限'},
        }
    
    def calculate_risk_score(self, address: str, chain: str = 'ethereum', 
                            language: str = 'en') -> Dict:
        """
        Calculate comprehensive risk score for an address.
        
        Returns:
            {
                'address': str,
                'risk_score': int (0-100),
                'risk_level': str ('low'|'medium'|'high'|'critical'),
                'reasons': [str, str, str],  # Top 3 reasons
                'details': dict  # Additional details
            }
        """
        
        risk_factors = []
        total_score = 0
        
        # 1. Check malicious address database (PRIMARY SOURCE)
        malicious_check = check_malicious_address(address)
        if malicious_check:
            category = malicious_check['risk_category']
            if category in self.risk_categories:
                score = self.risk_categories[category]['weight']
                desc_key = f'description_{language}'
                risk_factors.append({
                    'category': category,
                    'score': score,
                    'reason': self.risk_categories[category].get(desc_key, 
                             self.risk_categories[category]['description_en']),
                    'source': malicious_check['source'],
                    'verified': malicious_check.get('verified', False)
                })
                total_score += score
        
        # 2. Analyze blockchain transaction patterns
        from utils.blockchain_rpc import quick_address_analysis
        try:
            chain_analysis = quick_address_analysis(address, chain)
            risk_indicators = chain_analysis.get('risk_indicators', {})
            
            # Mixer interaction detection
            if risk_indicators.get('mixer_interaction'):
                score = self.risk_categories['mixer']['weight']
                desc_key = f'description_{language}'
                risk_factors.append({
                    'category': 'mixer',
                    'score': score,
                    'reason': self.risk_categories['mixer'].get(desc_key,
                             self.risk_categories['mixer']['description_en']),
                    'source': 'Blockchain analysis'
                })
                total_score += score
            
            # High velocity detection
            if risk_indicators.get('high_velocity'):
                score = self.risk_categories['high_velocity']['weight']
                desc_key = f'description_{language}'
                risk_factors.append({
                    'category': 'high_velocity',
                    'score': score,
                    'reason': self.risk_categories['high_velocity'].get(desc_key,
                             self.risk_categories['high_velocity']['description_en']),
                    'source': 'Transaction pattern'
                })
                total_score += score
            
            # New address detection from actual tx count
            if risk_indicators.get('new_address'):
                score = self.risk_categories['new_address']['weight']
                desc_key = f'description_{language}'
                risk_factors.append({
                    'category': 'new_address',
                    'score': score,
                    'reason': self.risk_categories['new_address'].get(desc_key,
                             self.risk_categories['new_address']['description_en']),
                    'source': 'On-chain data'
                })
                total_score += score
                
            # Cache the analysis results for future use
            cache_transaction_data(
                address, chain,
                chain_analysis.get('transaction_data', {}),
                risk_indicators
            )
        except Exception as e:
            # If blockchain analysis fails, log but continue with database check
            print(f"Blockchain analysis failed for {address}: {str(e)}")
        
        # Cap score at 100
        final_score = min(total_score, 100)
        
        # Determine risk level
        if final_score >= 70:
            risk_level = 'critical'
        elif final_score >= 50:
            risk_level = 'high'
        elif final_score >= 30:
            risk_level = 'medium'
        else:
            risk_level = 'low'
        
        # Sort factors by score and get top 3 reasons
        risk_factors.sort(key=lambda x: x['score'], reverse=True)
        top_reasons = [f['reason'] for f in risk_factors[:3]]
        
        # If no risks found, add safe message
        if not top_reasons:
            if language == 'zh':
                top_reasons = ['无已知风险标记', '交易模式正常', '未发现可疑行为']
            else:
                top_reasons = ['No known risk flags', 'Normal transaction pattern', 'No suspicious behavior detected']
        
        return {
            'address': address,
            'chain': chain,
            'risk_score': final_score,
            'risk_level': risk_level,
            'reasons': top_reasons,
            'details': {
                'total_factors': len(risk_factors),
                'factors': risk_factors[:5],  # Top 5 factors
                'timestamp': datetime.now().isoformat()
            }
        }
    
    def batch_score_addresses(self, addresses: List[str], chain: str = 'ethereum',
                              language: str = 'en') -> List[Dict]:
        """
        Score multiple addresses in batch.
        """
        return [self.calculate_risk_score(addr, chain, language) for addr in addresses]
    
    def get_risk_summary(self, risk_score: int, language: str = 'en') -> str:
        """
        Get a human-readable risk summary.
        """
        if language == 'zh':
            if risk_score >= 70:
                return f"⛔ 高危警告 (风险分数: {risk_score}/100) - 强烈建议不要转账"
            elif risk_score >= 50:
                return f"⚠️ 高风险 (风险分数: {risk_score}/100) - 建议谨慎处理"
            elif risk_score >= 30:
                return f"⚡ 中等风险 (风险分数: {risk_score}/100) - 请仔细核实"
            else:
                return f"✅ 低风险 (风险分数: {risk_score}/100) - 相对安全"
        else:
            if risk_score >= 70:
                return f"⛔ CRITICAL WARNING (Risk Score: {risk_score}/100) - DO NOT transfer funds"
            elif risk_score >= 50:
                return f"⚠️ HIGH RISK (Risk Score: {risk_score}/100) - Proceed with extreme caution"
            elif risk_score >= 30:
                return f"⚡ MEDIUM RISK (Risk Score: {risk_score}/100) - Verify carefully"
            else:
                return f"✅ LOW RISK (Risk Score: {risk_score}/100) - Relatively safe"
    
    def get_recommendation(self, risk_score: int, language: str = 'en') -> str:
        """
        Get actionable recommendation based on risk score.
        """
        if language == 'zh':
            if risk_score >= 70:
                return "立即停止交易，该地址存在严重风险。建议联系专业安全团队进行调查。"
            elif risk_score >= 50:
                return "建议暂停交易并进行深入调查。可以下载证据包进行详细分析。"
            elif risk_score >= 30:
                return "建议小额测试转账，并密切监控后续交易行为。"
            else:
                return "该地址风险较低，但仍建议保持警惕，定期检查交易活动。"
        else:
            if risk_score >= 70:
                return "STOP immediately. This address poses severe risk. Contact security professionals for investigation."
            elif risk_score >= 50:
                return "Pause transaction and conduct thorough investigation. Download evidence package for detailed analysis."
            elif risk_score >= 30:
                return "Consider small test transaction first and monitor subsequent activity closely."
            else:
                return "Address shows low risk, but remain vigilant and monitor transaction activity regularly."


# Global instance
risk_scorer = AddressRiskScorer()


def quick_risk_check(address: str, chain: str = 'ethereum', language: str = 'en') -> Dict:
    """
    Quick risk check function for easy import.
    """
    return risk_scorer.calculate_risk_score(address, chain, language)
