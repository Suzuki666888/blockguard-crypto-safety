"""
Evidence Package Generator for BlockGuard
Generates comprehensive evidence packages for appeals and compliance reporting
"""

import io
import zipfile
from datetime import datetime
import pandas as pd
import plotly.graph_objects as go
from typing import Dict, List, Optional
import base64
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image as RLImage, PageBreak
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from utils.llm_summary import LLMSummaryGenerator

class EvidencePackageGenerator:
    """Generates evidence packages containing transaction data, graphs, and timelines."""
    
    def __init__(self):
        self.package_data = {}
    
    def export_graph_image(self, fig: go.Figure, filename: str = "fund_flow_graph.png") -> bytes:
        """
        Export Plotly figure as PNG image.
        
        Args:
            fig: Plotly figure object
            filename: Output filename
            
        Returns:
            PNG image bytes
        """
        import plotly.io as pio
        
        # Export to PNG using kaleido
        img_bytes = pio.to_image(fig, format='png', width=1200, height=800, scale=2)
        return img_bytes
    
    def generate_pdf_report(
        self,
        address: str,
        risk_score: int,
        risk_reasons: List[str],
        transactions: pd.DataFrame,
        graph_image_path: Optional[str] = None,
        timeline_data: Optional[List[Dict]] = None,
        language: str = 'en'
    ) -> bytes:
        """
        Generate PDF evidence report using ReportLab.
        
        Args:
            address: Target address
            risk_score: Risk score (0-100)
            risk_reasons: List of risk reasons
            transactions: Transaction DataFrame
            graph_image_path: Path to graph PNG image
            timeline_data: Timeline events data
            language: Language for report
            
        Returns:
            PDF bytes
        """
        buffer = io.BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=letter)
        story = []
        styles = getSampleStyleSheet()
        
        # Custom styles
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=24,
            textColor=colors.HexColor('#667eea'),
            spaceAfter=30,
            alignment=TA_CENTER
        )
        
        heading_style = ParagraphStyle(
            'CustomHeading',
            parent=styles['Heading2'],
            fontSize=16,
            textColor=colors.HexColor('#667eea'),
            spaceAfter=12
        )
        
        # Title
        story.append(Paragraph("🛡️ BlockGuard Evidence Package", title_style))
        story.append(Spacer(1, 0.2*inch))
        
        # Metadata
        meta_text = f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S UTC')}<br/>"
        meta_text += f"Report ID: BG-{datetime.now().strftime('%Y%m%d%H%M%S')}"
        story.append(Paragraph(meta_text, styles['Normal']))
        story.append(Spacer(1, 0.3*inch))
        
        # Executive Summary (LLM-generated)
        story.append(Paragraph("Executive Summary" if language == 'en' else "执行摘要", heading_style))
        llm_gen = LLMSummaryGenerator()
        exec_summary = llm_gen.generate_executive_summary(
            address=address,
            risk_score=risk_score,
            risk_reasons=risk_reasons,
            transactions=transactions,
            language=language
        )
        
        # Create a box for executive summary
        summary_style = ParagraphStyle(
            'Summary',
            parent=styles['Normal'],
            fontSize=10,
            leading=14,
            spaceBefore=10,
            spaceAfter=10,
            leftIndent=20,
            rightIndent=20
        )
        story.append(Paragraph(exec_summary, summary_style))
        story.append(Spacer(1, 0.3*inch))
        
        # Risk Assessment Summary
        story.append(Paragraph("Risk Assessment Details" if language == 'en' else "风险评估详情", heading_style))
        
        # Risk level color
        if risk_score >= 70:
            risk_level = "High Risk" if language == 'en' else "高风险"
            risk_color = colors.red
        elif risk_score >= 40:
            risk_level = "Medium Risk" if language == 'en' else "中风险"
            risk_color = colors.orange
        else:
            risk_level = "Low Risk" if language == 'en' else "低风险"
            risk_color = colors.green
        
        # Address and risk score
        story.append(Paragraph(f"<b>Target Address:</b> {address}", styles['Normal']))
        story.append(Spacer(1, 0.1*inch))
        
        risk_text = f"<font size=20 color={risk_color.hexval()}><b>{risk_score}/100</b></font> - <b>{risk_level}</b>"
        story.append(Paragraph(risk_text, styles['Normal']))
        story.append(Spacer(1, 0.2*inch))
        
        # Risk reasons
        story.append(Paragraph("<b>Risk Factors Identified:</b>", styles['Normal']))
        for reason in risk_reasons:
            story.append(Paragraph(f"• {reason}", styles['Normal']))
        story.append(Spacer(1, 0.3*inch))
        
        # Transaction Analysis
        story.append(Paragraph("Transaction Analysis" if language == 'en' else "交易分析", heading_style))
        story.append(Paragraph(f"Total Transactions: {len(transactions)}", styles['Normal']))
        story.append(Paragraph(f"Total Volume: ${transactions['amount'].sum():,.2f} USD", styles['Normal']))
        story.append(Spacer(1, 0.2*inch))
        
        # Transaction table (first 20 transactions)
        tx_data = [["From", "To", "Amount (USD)", "Risk", "Timestamp"]]
        for _, tx in transactions.head(20).iterrows():
            tx_data.append([
                tx.get('from', 'N/A')[:15] + "...",
                tx.get('to', 'N/A')[:15] + "...",
                f"${tx.get('amount', 0):,.2f}",
                str(tx.get('risk_score', 0)),
                str(tx.get('timestamp', 'N/A'))[:16]
            ])
        
        tx_table = Table(tx_data, colWidths=[1.2*inch, 1.2*inch, 1*inch, 0.6*inch, 1.2*inch])
        tx_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 10),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('FONTSIZE', (0, 1), (-1, -1), 8),
        ]))
        story.append(tx_table)
        story.append(PageBreak())
        
        # Graph visualization
        if graph_image_path:
            story.append(Paragraph("Fund Flow Visualization" if language == 'en' else "资金流可视化", heading_style))
            try:
                img = RLImage(graph_image_path, width=6*inch, height=4*inch)
                story.append(img)
                story.append(Spacer(1, 0.3*inch))
            except Exception as e:
                story.append(Paragraph(f"Graph image could not be loaded: {str(e)}", styles['Normal']))
        
        # Timeline
        if timeline_data:
            story.append(PageBreak())
            story.append(Paragraph("Transaction Timeline" if language == 'en' else "交易时间线", heading_style))
            for event in timeline_data[:15]:
                story.append(Paragraph(f"<b>{event.get('timestamp', 'N/A')}</b>: {event.get('description', 'N/A')}", styles['Normal']))
                story.append(Spacer(1, 0.1*inch))
        
        # Recommendations
        story.append(PageBreak())
        story.append(Paragraph("Recommendations" if language == 'en' else "建议", heading_style))
        
        if risk_score >= 70:
            recommendations = [
                "⚠️ HIGH RISK DETECTED - Immediate action required" if language == 'en' else "⚠️ 检测到高风险 - 需要立即行动",
                "• Consider freezing the transaction" if language == 'en' else "• 考虑冻结交易",
                "• File suspicious activity report (SAR)" if language == 'en' else "• 提交可疑活动报告",
                "• Conduct thorough investigation" if language == 'en' else "• 进行彻底调查"
            ]
        elif risk_score >= 40:
            recommendations = [
                "⚠️ MEDIUM RISK - Enhanced monitoring recommended" if language == 'en' else "⚠️ 中等风险 - 建议加强监控",
                "• Apply enhanced due diligence" if language == 'en' else "• 应用增强尽职调查",
                "• Request additional verification" if language == 'en' else "• 要求额外验证"
            ]
        else:
            recommendations = [
                "✅ LOW RISK - Standard processing allowed" if language == 'en' else "✅ 低风险 - 允许标准处理",
                "• Proceed with normal transaction processing" if language == 'en' else "• 继续正常交易处理"
            ]
        
        for rec in recommendations:
            story.append(Paragraph(rec, styles['Normal']))
            story.append(Spacer(1, 0.05*inch))
        
        # Footer
        story.append(Spacer(1, 0.5*inch))
        footer_text = "This evidence package was generated by BlockGuard - Blockchain Risk Monitoring Platform<br/>"
        footer_text += "© 2024 BlockGuard. All rights reserved."
        story.append(Paragraph(footer_text, styles['Normal']))
        
        # Build PDF
        doc.build(story)
        buffer.seek(0)
        return buffer.getvalue()
    
    def generate_html_report(
        self,
        address: str,
        risk_score: int,
        risk_reasons: List[str],
        transactions: pd.DataFrame,
        graph_html: str,
        timeline_data: Optional[List[Dict]] = None,
        language: str = 'en'
    ) -> str:
        """
        Generate comprehensive HTML evidence report.
        
        Args:
            address: Target address
            risk_score: Risk score (0-100)
            risk_reasons: List of risk reasons
            transactions: Transaction DataFrame
            graph_html: Plotly graph HTML
            timeline_data: Timeline events data
            language: Language for report
            
        Returns:
            HTML report string
        """
        
        # Determine risk level and color
        if risk_score >= 70:
            risk_level = "High Risk" if language == 'en' else "高风险"
            risk_color = "#ef4444"
        elif risk_score >= 40:
            risk_level = "Medium Risk" if language == 'en' else "中风险"
            risk_color = "#f59e0b"
        else:
            risk_level = "Low Risk" if language == 'en' else "低风险"
            risk_color = "#10b981"
        
        # Build HTML report
        html_content = f"""
<!DOCTYPE html>
<html lang="{language}">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>BlockGuard Evidence Package - {address[:10]}...</title>
    <style>
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
            line-height: 1.6;
            color: #333;
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
            background: #f5f5f5;
        }}
        .header {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 30px;
            border-radius: 10px;
            margin-bottom: 30px;
        }}
        .header h1 {{
            margin: 0 0 10px 0;
            font-size: 32px;
        }}
        .header .meta {{
            opacity: 0.9;
            font-size: 14px;
        }}
        .section {{
            background: white;
            padding: 25px;
            border-radius: 10px;
            margin-bottom: 20px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }}
        .section h2 {{
            color: #667eea;
            border-bottom: 2px solid #667eea;
            padding-bottom: 10px;
            margin-top: 0;
        }}
        .risk-badge {{
            display: inline-block;
            background: {risk_color};
            color: white;
            padding: 8px 20px;
            border-radius: 20px;
            font-weight: bold;
            font-size: 18px;
        }}
        .risk-score {{
            font-size: 48px;
            font-weight: bold;
            color: {risk_color};
            margin: 20px 0;
        }}
        .address-box {{
            background: #f0f0f0;
            padding: 15px;
            border-radius: 8px;
            font-family: monospace;
            word-break: break-all;
            margin: 15px 0;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
            margin-top: 15px;
        }}
        th, td {{
            padding: 12px;
            text-align: left;
            border-bottom: 1px solid #ddd;
        }}
        th {{
            background: #f8f9fa;
            font-weight: 600;
            color: #495057;
        }}
        tr:hover {{
            background: #f8f9fa;
        }}
        .risk-reasons {{
            background: #fff3cd;
            border-left: 4px solid #ffc107;
            padding: 15px;
            margin: 15px 0;
        }}
        .risk-reasons ul {{
            margin: 10px 0;
            padding-left: 20px;
        }}
        .timeline {{
            position: relative;
            padding-left: 30px;
            margin-top: 20px;
        }}
        .timeline::before {{
            content: '';
            position: absolute;
            left: 10px;
            top: 0;
            bottom: 0;
            width: 2px;
            background: #dee2e6;
        }}
        .timeline-item {{
            position: relative;
            padding: 15px 0;
        }}
        .timeline-item::before {{
            content: '';
            position: absolute;
            left: -24px;
            top: 20px;
            width: 12px;
            height: 12px;
            border-radius: 50%;
            background: #667eea;
        }}
        .footer {{
            text-align: center;
            margin-top: 40px;
            padding: 20px;
            color: #6c757d;
            font-size: 14px;
        }}
        @media print {{
            body {{
                background: white;
            }}
            .section {{
                box-shadow: none;
                border: 1px solid #ddd;
            }}
        }}
    </style>
</head>
<body>
    <div class="header">
        <h1>🛡️ BlockGuard Evidence Package</h1>
        <div class="meta">
            Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S UTC')}<br>
            Report ID: BG-{datetime.now().strftime('%Y%m%d%H%M%S')}
        </div>
    </div>
    
    <div class="section">
        <h2>{'Executive Summary' if language == 'en' else '执行摘要'}</h2>
        <div style="background-color: #f8f9fa; padding: 20px; border-left: 4px solid #667eea; margin: 15px 0; border-radius: 4px;">
            <p style="margin: 0; line-height: 1.8; white-space: pre-wrap;">{LLMSummaryGenerator().generate_executive_summary(address, risk_score, risk_reasons, transactions, language)}</p>
        </div>
    </div>
    
    <div class="section">
        <h2>{'Risk Assessment Details' if language == 'en' else '风险评估详情'}</h2>
        <div class="address-box">
            <strong>{'Target Address' if language == 'en' else '目标地址'}:</strong><br>
            {address}
        </div>
        <div class="risk-score">{risk_score}/100</div>
        <span class="risk-badge">{risk_level}</span>
        
        <div class="risk-reasons">
            <strong>{'Risk Factors Identified' if language == 'en' else '识别的风险因素'}:</strong>
            <ul>
                {''.join([f'<li>{reason}</li>' for reason in risk_reasons])}
            </ul>
        </div>
    </div>
    
    <div class="section">
        <h2>{'Transaction Analysis' if language == 'en' else '交易分析'}</h2>
        <p><strong>{'Total Transactions' if language == 'en' else '总交易数'}:</strong> {len(transactions)}</p>
        <p><strong>{'Total Volume' if language == 'en' else '总交易量'}:</strong> ${transactions['amount'].sum():,.2f} USD</p>
        
        <table>
            <thead>
                <tr>
                    <th>{'From' if language == 'en' else '发送方'}</th>
                    <th>{'To' if language == 'en' else '接收方'}</th>
                    <th>{'Amount (USD)' if language == 'en' else '金额(美元)'}</th>
                    <th>{'Risk' if language == 'en' else '风险'}</th>
                    <th>{'Timestamp' if language == 'en' else '时间'}</th>
                </tr>
            </thead>
            <tbody>
"""
        
        # Add transaction rows
        for _, tx in transactions.head(50).iterrows():  # Limit to 50 for report
            html_content += f"""
                <tr>
                    <td style="font-family: monospace; font-size: 12px;">{tx.get('from', 'N/A')}</td>
                    <td style="font-family: monospace; font-size: 12px;">{tx.get('to', 'N/A')}</td>
                    <td>${tx.get('amount', 0):,.2f}</td>
                    <td><span style="color: {'#ef4444' if tx.get('risk_score', 0) >= 70 else '#f59e0b' if tx.get('risk_score', 0) >= 40 else '#10b981'};">{tx.get('risk_score', 0)}</span></td>
                    <td>{tx.get('timestamp', 'N/A')}</td>
                </tr>
"""
        
        html_content += """
            </tbody>
        </table>
    </div>
"""
        
        # Add graph visualization
        html_content += f"""
    <div class="section">
        <h2>{'Fund Flow Visualization' if language == 'en' else '资金流可视化'}</h2>
        {graph_html}
    </div>
"""
        
        # Add timeline if provided
        if timeline_data:
            html_content += f"""
    <div class="section">
        <h2>{'Transaction Timeline' if language == 'en' else '交易时间线'}</h2>
        <div class="timeline">
"""
            for event in timeline_data[:20]:  # Limit to 20 events
                html_content += f"""
            <div class="timeline-item">
                <strong>{event.get('timestamp', 'N/A')}</strong><br>
                {event.get('description', 'Transaction event')}
            </div>
"""
            html_content += """
        </div>
    </div>
"""
        
        # Add recommendations
        html_content += f"""
    <div class="section">
        <h2>{'Recommendations' if language == 'en' else '建议'}</h2>
"""
        
        if risk_score >= 70:
            html_content += f"""
        <p style="color: #ef4444; font-weight: bold;">
            ⚠️ {'HIGH RISK DETECTED - Immediate action required' if language == 'en' else '检测到高风险 - 需要立即行动'}
        </p>
        <ul>
            <li>{'Consider freezing the transaction' if language == 'en' else '考虑冻结交易'}</li>
            <li>{'File suspicious activity report (SAR)' if language == 'en' else '提交可疑活动报告'}</li>
            <li>{'Conduct thorough investigation' if language == 'en' else '进行彻底调查'}</li>
            <li>{'Contact compliance team immediately' if language == 'en' else '立即联系合规团队'}</li>
        </ul>
"""
        elif risk_score >= 40:
            html_content += f"""
        <p style="color: #f59e0b; font-weight: bold;">
            ⚠️ {'MEDIUM RISK - Enhanced monitoring recommended' if language == 'en' else '中等风险 - 建议加强监控'}
        </p>
        <ul>
            <li>{'Apply enhanced due diligence' if language == 'en' else '应用增强尽职调查'}</li>
            <li>{'Request additional verification' if language == 'en' else '要求额外验证'}</li>
            <li>{'Monitor for 30 days' if language == 'en' else '监控30天'}</li>
        </ul>
"""
        else:
            html_content += f"""
        <p style="color: #10b981; font-weight: bold;">
            ✅ {'LOW RISK - Standard processing allowed' if language == 'en' else '低风险 - 允许标准处理'}
        </p>
        <ul>
            <li>{'Proceed with normal transaction processing' if language == 'en' else '继续正常交易处理'}</li>
            <li>{'Maintain routine monitoring' if language == 'en' else '保持常规监控'}</li>
        </ul>
"""
        
        html_content += """
    </div>
    
    <div class="footer">
        <p>This evidence package was generated by BlockGuard - Blockchain Risk Monitoring Platform</p>
        <p>© 2024 BlockGuard. All rights reserved.</p>
        <p style="font-size: 12px; margin-top: 10px;">
            This report is for informational purposes only and should not be considered as legal or financial advice.
            Please consult with qualified professionals for specific compliance requirements.
        </p>
    </div>
</body>
</html>
"""
        
        return html_content
    
    def create_zip_package(
        self,
        html_report: str,
        pdf_report: bytes,
        graph_images: Dict[str, bytes],
        csv_data: str,
        address: str
    ) -> bytes:
        """
        Create ZIP package containing all evidence files.
        
        Args:
            html_report: HTML report content
            pdf_report: PDF report bytes
            graph_images: Dictionary of image filenames to bytes
            csv_data: CSV transaction data
            address: Target address for filename
            
        Returns:
            ZIP file as bytes
        """
        zip_buffer = io.BytesIO()
        
        with zipfile.ZipFile(zip_buffer, 'w', zipfile.ZIP_DEFLATED) as zip_file:
            # Add PDF report (PRIMARY)
            zip_file.writestr(
                f'evidence_report_{address[:10]}.pdf',
                pdf_report
            )
            
            # Add HTML report (SECONDARY - for interactive viewing)
            zip_file.writestr(
                f'evidence_report_{address[:10]}.html',
                html_report
            )
            
            # Add graph images
            for filename, image_data in graph_images.items():
                zip_file.writestr(filename, image_data)
            
            # Add CSV data
            zip_file.writestr(
                f'transactions_{address[:10]}.csv',
                csv_data
            )
            
            # Add README
            readme = f"""
BlockGuard Evidence Package
===========================

This package contains comprehensive evidence for address: {address}

Contents:
---------
1. evidence_report_{address[:10]}.pdf - Primary PDF report (open with PDF reader)
2. evidence_report_{address[:10]}.html - Interactive HTML report (open in browser)
3. transactions_{address[:10]}.csv - Transaction data in CSV format
4. fund_flow_graph.png - Fund flow visualization image

How to Use:
-----------
1. Open the PDF report for formal documentation and printing
2. Open the HTML report for interactive graph exploration
3. Use the CSV file for further analysis in spreadsheet applications
4. Include the graph PNG image in presentations or compliance reports

Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S UTC')}
Report ID: BG-{datetime.now().strftime('%Y%m%d%H%M%S')}

© 2024 BlockGuard - Blockchain Risk Monitoring Platform
"""
            zip_file.writestr('README.txt', readme)
        
        zip_buffer.seek(0)
        return zip_buffer.getvalue()
