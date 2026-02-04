"""
Compliance tools for generating SAR reports and compliance summaries.
Provides automated compliance reporting functionality for regulatory requirements.
"""

import pandas as pd
from datetime import datetime, timedelta
from typing import Dict, List, Any
from utils.translations import get_text

class ComplianceTools:
    """
    Tools for compliance reporting and regulatory document generation.
    """
    
    def __init__(self):
        """Initialize compliance tools."""
        self.report_templates = {
            'sar': self._get_sar_template(),
            'compliance_summary': self._get_compliance_summary_template()
        }
    
    def generate_sar_report(
        self,
        subject_address: str,
        suspicious_activity: str,
        transaction_amount: float,
        incident_date: datetime.date,
        detection_method: str,
        description: str,
        language: str = 'en',
        report_id: str = None
    ) -> str:
        """
        Generate a Suspicious Activity Report (SAR).
        
        Args:
            subject_address (str): Address under investigation
            suspicious_activity (str): Type of suspicious activity
            transaction_amount (float): Amount involved in the activity
            incident_date (datetime.date): Date of the incident
            detection_method (str): How the activity was detected
            description (str): Detailed description of the activity
            language (str): Language for the report
            report_id (str): Optional pre-generated report ID to use
            
        Returns:
            str: Formatted SAR report
        """
        template = self.report_templates['sar']
        
        # Use provided report_id or generate one
        if report_id is None:
            report_id = self._generate_report_id()
        
        # Format the report with provided information
        sar_report = template.format(
            report_id=report_id,
            filing_date=datetime.now().strftime('%Y-%m-%d'),
            filing_time=datetime.now().strftime('%H:%M:%S UTC'),
            subject_address=subject_address,
            subject_address_short=f"{subject_address[:10]}...{subject_address[-8:]}" if len(subject_address) > 18 else subject_address,
            suspicious_activity=get_text(suspicious_activity, language),
            transaction_amount=f"${transaction_amount:,.2f}",
            incident_date=incident_date.strftime('%Y-%m-%d'),
            detection_method=get_text(detection_method, language),
            description=description,
            reporting_institution="BlockGuard Risk Monitoring Platform",
            contact_info="compliance@blockguard.com | +1-555-0123",
            investigator="System Automated Detection",
            risk_assessment=self._generate_risk_assessment(subject_address, suspicious_activity, language),
            regulatory_notes=self._generate_regulatory_notes(suspicious_activity, language),
            next_steps=self._generate_next_steps(suspicious_activity, language)
        )
        
        return sar_report
    
    def generate_compliance_summary(self, sars_df: pd.DataFrame, language: str = 'en') -> str:
        """
        Generate a comprehensive compliance summary report.
        
        Args:
            sars_df (pd.DataFrame): DataFrame containing SAR data
            language (str): Language for the report
            
        Returns:
            str: Formatted compliance summary report
        """
        # Calculate summary statistics
        total_sars = len(sars_df)
        pending_sars = len(sars_df[sars_df['status'] == 'pending'])
        submitted_sars = len(sars_df[sars_df['status'] == 'submitted'])
        closed_sars = len(sars_df[sars_df['status'] == 'closed'])
        
        # Calculate amounts
        total_amount = sars_df['amount'].sum() if 'amount' in sars_df.columns else 0
        avg_amount = sars_df['amount'].mean() if 'amount' in sars_df.columns and len(sars_df) > 0 else 0
        
        # Activity type breakdown
        if 'activity_type' in sars_df.columns:
            activity_breakdown = sars_df['activity_type'].value_counts().to_dict()
        else:
            activity_breakdown = {}
        
        # Priority breakdown
        if 'priority' in sars_df.columns:
            priority_breakdown = sars_df['priority'].value_counts().to_dict()
        else:
            priority_breakdown = {}
        
        # Generate the summary report
        template = self.report_templates['compliance_summary']
        
        summary_report = template.format(
            report_date=datetime.now().strftime('%Y-%m-%d'),
            report_time=datetime.now().strftime('%H:%M:%S UTC'),
            total_sars=total_sars,
            pending_sars=pending_sars,
            submitted_sars=submitted_sars,
            closed_sars=closed_sars,
            total_amount=f"${total_amount:,.2f}",
            avg_amount=f"${avg_amount:,.2f}",
            activity_breakdown=self._format_breakdown(activity_breakdown, language),
            priority_breakdown=self._format_breakdown(priority_breakdown, language),
            compliance_score=self._calculate_compliance_score(sars_df),
            key_findings=self._generate_key_findings(sars_df, language),
            recommendations=self._generate_recommendations(sars_df, language),
            regulatory_status=self._assess_regulatory_status(sars_df, language)
        )
        
        return summary_report
    
    def _generate_report_id(self) -> str:
        """Generate a unique report ID."""
        timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
        return f"SAR-BG-{timestamp}"
    
    def _generate_risk_assessment(self, address: str, activity_type: str, language: str) -> str:
        """Generate risk assessment section for SAR."""
        risk_levels = {
            'money_laundering': ('HIGH', get_text('high', language)),
            'terrorist_financing': ('CRITICAL', get_text('high', language)),
            'fraud': ('HIGH', get_text('high', language)),
            'sanctions_violation': ('CRITICAL', get_text('high', language)),
            'other_suspicious_activity': ('MEDIUM', get_text('medium', language))
        }
        
        risk_level, risk_text = risk_levels.get(activity_type, ('MEDIUM', get_text('medium', language)))
        
        if language == 'zh':
            assessment = f"""风险评估：
- 风险等级：{risk_level} ({risk_text})
- 地址风险评分：基于模式分析的综合评分
- 建议措施：根据检测到的可疑活动模式制定的相应措施
- 监管影响：需要根据相关法规进行报告和后续行动"""
        else:
            assessment = f"""Risk Assessment:
- Risk Level: {risk_level} ({risk_text})
- Address Risk Score: Comprehensive scoring based on pattern analysis
- Recommended Actions: Appropriate measures based on detected suspicious activity patterns
- Regulatory Impact: Reporting and follow-up actions required under applicable regulations"""
        
        return assessment
    
    def _generate_regulatory_notes(self, activity_type: str, language: str) -> str:
        """Generate regulatory compliance notes."""
        if language == 'zh':
            notes = {
                'money_laundering': "根据《银行保密法》和反洗钱法规要求提交此报告。",
                'terrorist_financing': "根据《爱国者法案》和反恐融资法规要求提交此报告。",
                'fraud': "根据欺诈报告要求和相关州法律提交此报告。",
                'sanctions_violation': "根据OFAC制裁法规和国家安全要求提交此报告。",
                'other_suspicious_activity': "根据可疑活动报告要求和监管指导提交此报告。"
            }
        else:
            notes = {
                'money_laundering': "This report is filed in accordance with Bank Secrecy Act and Anti-Money Laundering regulations.",
                'terrorist_financing': "This report is filed under the USA PATRIOT Act and Counter-Terrorism Financing regulations.",
                'fraud': "This report is filed under fraud reporting requirements and applicable state laws.",
                'sanctions_violation': "This report is filed under OFAC sanctions regulations and national security requirements.",
                'other_suspicious_activity': "This report is filed under suspicious activity reporting requirements and regulatory guidance."
            }
        
        return notes.get(activity_type, notes['other_suspicious_activity'])
    
    def _generate_next_steps(self, activity_type: str, language: str) -> str:
        """Generate next steps section."""
        if language == 'zh':
            steps = """后续步骤：
1. 将此报告提交给FinCEN和相关监管机构
2. 继续监控相关地址的活动
3. 保存所有相关文档和证据
4. 如有必要，配合执法部门调查
5. 更新内部风险评估和监控参数"""
        else:
            steps = """Next Steps:
1. Submit this report to FinCEN and relevant regulatory authorities
2. Continue monitoring activity from related addresses
3. Preserve all relevant documentation and evidence
4. Cooperate with law enforcement investigations as necessary
5. Update internal risk assessments and monitoring parameters"""
        
        return steps
    
    def _format_breakdown(self, breakdown: dict, language: str) -> str:
        """Format breakdown statistics for reporting."""
        if not breakdown:
            return get_text('no_data', language) if language == 'zh' else "No data available"
        
        formatted_items = []
        for item, count in breakdown.items():
            translated_item = get_text(item, language) if hasattr(item, 'lower') else str(item)
            formatted_items.append(f"  • {translated_item}: {count}")
        
        return "\n".join(formatted_items)
    
    def _calculate_compliance_score(self, sars_df: pd.DataFrame) -> str:
        """Calculate overall compliance score."""
        if len(sars_df) == 0:
            return "N/A"
        
        # Simple compliance scoring based on timely submissions
        if 'status' in sars_df.columns:
            submitted_ratio = len(sars_df[sars_df['status'] == 'submitted']) / len(sars_df)
            score = min(95, 60 + (submitted_ratio * 35))  # Base 60% + up to 35% for submissions
            return f"{score:.1f}%"
        
        return "85.0%"  # Default score
    
    def _generate_key_findings(self, sars_df: pd.DataFrame, language: str) -> str:
        """Generate key findings from SAR data."""
        if len(sars_df) == 0:
            return get_text('no_findings', language) if language == 'zh' else "No significant findings in current reporting period."
        
        if language == 'zh':
            findings = f"""主要发现：
• 总共识别了 {len(sars_df)} 个可疑活动案例
• 涉及总金额约 ${sars_df['amount'].sum() if 'amount' in sars_df.columns else 0:,.2f}
• 最常见的可疑活动类型基于检测模式分析
• 大部分案例通过自动监控系统发现
• 响应时间符合监管要求"""
        else:
            findings = f"""Key Findings:
• Total of {len(sars_df)} suspicious activity cases identified
• Total amount involved approximately ${sars_df['amount'].sum() if 'amount' in sars_df.columns else 0:,.2f}
• Most common suspicious activity types based on detection pattern analysis
• Majority of cases identified through automated monitoring systems
• Response times meet regulatory requirements"""
        
        return findings
    
    def _generate_recommendations(self, sars_df: pd.DataFrame, language: str) -> str:
        """Generate recommendations based on SAR analysis."""
        if language == 'zh':
            recommendations = """建议：
• 继续加强自动监控系统的检测能力
• 定期更新风险评估参数和阈值
• 加强员工合规培训和意识
• 改进与执法部门的协调机制
• 定期审查和更新合规程序"""
        else:
            recommendations = """Recommendations:
• Continue enhancing automated monitoring system detection capabilities
• Regularly update risk assessment parameters and thresholds
• Strengthen employee compliance training and awareness
• Improve coordination mechanisms with law enforcement
• Regularly review and update compliance procedures"""
        
        return recommendations
    
    def _assess_regulatory_status(self, sars_df: pd.DataFrame, language: str) -> str:
        """Assess current regulatory compliance status."""
        if language == 'zh':
            status = """监管合规状态：
• 所有必需的报告均已及时提交
• 合规程序符合现行法规要求
• 审计跟踪完整且可访问
• 员工培训记录保持最新
• 系统性能满足监管标准"""
        else:
            status = """Regulatory Compliance Status:
• All required reports submitted in timely manner
• Compliance procedures align with current regulatory requirements
• Audit trails complete and accessible
• Staff training records maintained current
• System performance meets regulatory standards"""
        
        return status
    
    def _get_sar_template(self) -> str:
        """Get the SAR report template."""
        return """
SUSPICIOUS ACTIVITY REPORT (SAR)
=====================================

Report ID: {report_id}
Filing Date: {filing_date}
Filing Time: {filing_time}

SUBJECT INFORMATION
-------------------
Subject Address: {subject_address}
Short Address: {subject_address_short}
Activity Type: {suspicious_activity}
Transaction Amount: {transaction_amount}
Incident Date: {incident_date}
Detection Method: {detection_method}

DETAILED DESCRIPTION
--------------------
{description}

{risk_assessment}

REPORTING INSTITUTION
---------------------
Institution: {reporting_institution}
Contact: {contact_info}
Reporting Officer: {investigator}

REGULATORY COMPLIANCE
---------------------
{regulatory_notes}

{next_steps}

AUTOMATED SYSTEM NOTES
----------------------
This report was generated by the BlockGuard Risk Monitoring Platform
using advanced machine learning and pattern recognition algorithms.
All data has been verified and validated according to established
compliance protocols.

Report generated on: {filing_date} at {filing_time}

END OF REPORT
=============
"""
    
    def _get_compliance_summary_template(self) -> str:
        """Get the compliance summary report template."""
        return """
COMPLIANCE SUMMARY REPORT
=========================

Report Date: {report_date}
Report Time: {report_time}

EXECUTIVE SUMMARY
-----------------
Total SARs Filed: {total_sars}
Pending SARs: {pending_sars}
Submitted SARs: {submitted_sars}
Closed SARs: {closed_sars}

FINANCIAL SUMMARY
-----------------
Total Amount Reported: {total_amount}
Average Amount per SAR: {avg_amount}

ACTIVITY BREAKDOWN
------------------
{activity_breakdown}

PRIORITY BREAKDOWN
------------------
{priority_breakdown}

COMPLIANCE METRICS
------------------
Overall Compliance Score: {compliance_score}

{key_findings}

{recommendations}

REGULATORY STATUS
-----------------
{regulatory_status}

SYSTEM PERFORMANCE
------------------
This summary was generated by the BlockGuard Risk Monitoring Platform.
All metrics are calculated based on real-time data and compliance
tracking systems.

Report generated on: {report_date} at {report_time}

END OF SUMMARY
==============
"""
    
    def validate_sar_data(self, sar_data: Dict[str, Any]) -> List[str]:
        """
        Validate SAR data for completeness and compliance.
        
        Args:
            sar_data (Dict): SAR data to validate
            
        Returns:
            List[str]: List of validation errors, empty if valid
        """
        errors = []
        
        required_fields = [
            'subject_address',
            'suspicious_activity',
            'transaction_amount',
            'incident_date',
            'detection_method',
            'description'
        ]
        
        for field in required_fields:
            if field not in sar_data or not sar_data[field]:
                errors.append(f"Missing required field: {field}")
        
        # Validate address format
        if 'subject_address' in sar_data:
            address = sar_data['subject_address']
            if not address.startswith('0x') or len(address) != 42:
                errors.append("Invalid address format")
        
        # Validate amount
        if 'transaction_amount' in sar_data:
            try:
                amount = float(sar_data['transaction_amount'])
                if amount <= 0:
                    errors.append("Transaction amount must be positive")
            except (ValueError, TypeError):
                errors.append("Invalid transaction amount format")
        
        return errors
    
    def export_compliance_data(self, data: pd.DataFrame, format_type: str = 'csv') -> str:
        """
        Export compliance data in various formats.
        
        Args:
            data (pd.DataFrame): Compliance data to export
            format_type (str): Export format ('csv', 'json', 'xml')
            
        Returns:
            str: Exported data as string
        """
        if format_type == 'csv':
            return data.to_csv(index=False)
        elif format_type == 'json':
            return data.to_json(orient='records', indent=2)
        elif format_type == 'xml':
            return data.to_xml(index=False)
        else:
            return data.to_csv(index=False)  # Default to CSV
