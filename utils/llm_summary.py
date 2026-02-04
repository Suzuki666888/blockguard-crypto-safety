"""
LLM-based Event Summary Generator
Generates natural language summaries for blockchain events and transactions
"""

import os
from typing import List, Dict, Optional
import pandas as pd

class LLMSummaryGenerator:
    """Generates natural language summaries for blockchain events."""
    
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.environ.get('OPENAI_API_KEY')
        self.use_llm = bool(self.api_key)
    
    def generate_executive_summary(
        self,
        address: str,
        risk_score: int,
        risk_reasons: List[str],
        transactions: pd.DataFrame,
        language: str = 'en'
    ) -> str:
        """
        Generate executive summary of risk assessment.
        
        Args:
            address: Target address
            risk_score: Risk score (0-100)
            risk_reasons: List of risk reasons
            transactions: Transaction DataFrame
            language: Language for summary
            
        Returns:
            Executive summary text
        """
        if self.use_llm:
            return self._generate_llm_summary(address, risk_score, risk_reasons, transactions, language)
        else:
            return self._generate_template_summary(address, risk_score, risk_reasons, transactions, language)
    
    def _generate_llm_summary(
        self,
        address: str,
        risk_score: int,
        risk_reasons: List[str],
        transactions: pd.DataFrame,
        language: str
    ) -> str:
        """Generate summary using OpenAI API."""
        try:
            from openai import OpenAI
            
            client = OpenAI(api_key=self.api_key)
            
            # Prepare context
            total_volume = transactions['amount'].sum()
            tx_count = len(transactions)
            avg_amount = transactions['amount'].mean()
            high_risk_tx = len(transactions[transactions['risk_score'] >= 70])
            
            # Create prompt
            if language == 'zh':
                prompt = f"""分析以下区块链地址的风险评估结果，并生成一份简洁的执行摘要（150字以内）：

地址: {address}
风险评分: {risk_score}/100
风险因素: {', '.join(risk_reasons)}
交易总数: {tx_count}
总交易额: ${total_volume:,.2f} USD
平均交易额: ${avg_amount:,.2f} USD
高风险交易数: {high_risk_tx}

请用专业但易懂的语言解释：
1. 主要风险点
2. 资金流动特征
3. 建议采取的行动

请直接给出摘要，不要包含任何前缀。"""
            else:
                prompt = f"""Analyze the following blockchain address risk assessment and generate a concise executive summary (max 150 words):

Address: {address}
Risk Score: {risk_score}/100
Risk Factors: {', '.join(risk_reasons)}
Total Transactions: {tx_count}
Total Volume: ${total_volume:,.2f} USD
Average Amount: ${avg_amount:,.2f} USD
High-Risk Transactions: {high_risk_tx}

Please explain in professional yet accessible language:
1. Key risk points
2. Fund flow characteristics
3. Recommended actions

Provide the summary directly without any prefix."""
            
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a blockchain security expert analyzing cryptocurrency transactions."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=250,
                temperature=0.7
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            return self._generate_template_summary(address, risk_score, risk_reasons, transactions, language)
    
    def _generate_template_summary(
        self,
        address: str,
        risk_score: int,
        risk_reasons: List[str],
        transactions: pd.DataFrame,
        language: str
    ) -> str:
        """Generate summary using templates (fallback when no API key)."""
        total_volume = transactions['amount'].sum()
        tx_count = len(transactions)
        high_risk_tx = len(transactions[transactions['risk_score'] >= 70])
        
        if language == 'zh':
            if risk_score >= 70:
                summary = f"⚠️ 高风险警告：地址 {address[:10]}... 评分为 {risk_score}/100，存在严重风险。"
            elif risk_score >= 40:
                summary = f"⚠️ 中等风险：地址 {address[:10]}... 评分为 {risk_score}/100，需要关注。"
            else:
                summary = f"✅ 低风险：地址 {address[:10]}... 评分为 {risk_score}/100，风险较低。"
            
            summary += f"\n\n检测到的风险因素包括：{', '.join(risk_reasons)}。"
            summary += f"\n\n共分析了 {tx_count} 笔交易，总金额 ${total_volume:,.2f} USD"
            
            if high_risk_tx > 0:
                summary += f"，其中 {high_risk_tx} 笔为高风险交易"
            
            summary += "。"
            
            if risk_score >= 70:
                summary += "\n\n建议立即采取行动：冻结交易、提交可疑活动报告、进行深入调查。"
            elif risk_score >= 40:
                summary += "\n\n建议加强监控，应用增强尽职调查程序，必要时要求额外验证。"
            else:
                summary += "\n\n可以按照标准流程处理，保持常规监控即可。"
        else:
            if risk_score >= 70:
                summary = f"⚠️ HIGH RISK ALERT: Address {address[:10]}... scored {risk_score}/100, indicating severe risk."
            elif risk_score >= 40:
                summary = f"⚠️ MEDIUM RISK: Address {address[:10]}... scored {risk_score}/100, requiring attention."
            else:
                summary = f"✅ LOW RISK: Address {address[:10]}... scored {risk_score}/100 with minimal risk."
            
            summary += f"\n\nIdentified risk factors include: {', '.join(risk_reasons)}."
            summary += f"\n\nAnalyzed {tx_count} transactions with total volume of ${total_volume:,.2f} USD"
            
            if high_risk_tx > 0:
                summary += f", including {high_risk_tx} high-risk transactions"
            
            summary += "."
            
            if risk_score >= 70:
                summary += "\n\nImmediate action recommended: freeze transaction, file suspicious activity report (SAR), conduct thorough investigation."
            elif risk_score >= 40:
                summary += "\n\nEnhanced monitoring recommended with strengthened due diligence procedures and additional verification as needed."
            else:
                summary += "\n\nStandard processing allowed with routine monitoring."
        
        return summary
    
    def generate_transaction_insight(
        self,
        transaction: Dict,
        language: str = 'en'
    ) -> str:
        """
        Generate natural language insight for a single transaction.
        
        Args:
            transaction: Transaction details
            language: Language for insight
            
        Returns:
            Transaction insight text
        """
        if self.use_llm:
            try:
                from openai import OpenAI
                
                client = OpenAI(api_key=self.api_key)
                
                if language == 'zh':
                    prompt = f"""用一句话（20字以内）描述这笔交易的关键特征：
                    
从: {transaction.get('from', 'Unknown')}
到: {transaction.get('to', 'Unknown')}
金额: ${transaction.get('amount', 0):,.2f} USD
风险评分: {transaction.get('risk_score', 0)}

只返回描述，不要前缀。"""
                else:
                    prompt = f"""Describe this transaction's key characteristic in one short sentence (max 15 words):
                    
From: {transaction.get('from', 'Unknown')}
To: {transaction.get('to', 'Unknown')}
Amount: ${transaction.get('amount', 0):,.2f} USD
Risk Score: {transaction.get('risk_score', 0)}

Return only the description, no prefix."""
                
                response = client.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=[
                        {"role": "system", "content": "You are a blockchain analyst."},
                        {"role": "user", "content": prompt}
                    ],
                    max_tokens=50,
                    temperature=0.5
                )
                
                return response.choices[0].message.content.strip()
                
            except Exception:
                pass
        
        # Fallback template
        risk = transaction.get('risk_score', 0)
        amount = transaction.get('amount', 0)
        
        if language == 'zh':
            if risk >= 70:
                return f"高风险转账 ${amount:,.2f}"
            elif risk >= 40:
                return f"中等风险转账 ${amount:,.2f}"
            else:
                return f"正常转账 ${amount:,.2f}"
        else:
            if risk >= 70:
                return f"High-risk transfer of ${amount:,.2f}"
            elif risk >= 40:
                return f"Medium-risk transfer of ${amount:,.2f}"
            else:
                return f"Normal transfer of ${amount:,.2f}"
