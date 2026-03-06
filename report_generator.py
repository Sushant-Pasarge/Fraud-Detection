from datetime import datetime
import base64

class ReportGenerator:
    """Generate professional fraud detection reports"""
    
    def generate_html_report(self, stats, fraud_cases, date_range):
        """Generate HTML report"""
        html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <style>
                body {{ font-family: Arial, sans-serif; margin: 40px; }}
                .header {{ background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                          color: white; padding: 30px; border-radius: 10px; }}
                .metric {{ display: inline-block; margin: 20px; text-align: center; }}
                .metric-value {{ font-size: 36px; font-weight: bold; color: #667eea; }}
                .metric-label {{ color: #666; }}
                .fraud-case {{ background: #fff5f5; border-left: 4px solid #f5576c; 
                              padding: 15px; margin: 10px 0; border-radius: 5px; }}
                .safe-case {{ background: #f0fff4; border-left: 4px solid #4facfe; 
                             padding: 15px; margin: 10px 0; border-radius: 5px; }}
                table {{ width: 100%; border-collapse: collapse; margin: 20px 0; }}
                th {{ background: #667eea; color: white; padding: 12px; text-align: left; }}
                td {{ padding: 10px; border-bottom: 1px solid #ddd; }}
            </style>
        </head>
        <body>
            <div class="header">
                <h1>🛡️ Fraud Detection Report</h1>
                <p>Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
                <p>Period: {date_range}</p>
            </div>
            
            <h2>📊 Summary Statistics</h2>
            <div class="metric">
                <div class="metric-value">{stats.get('total', 0):,}</div>
                <div class="metric-label">Total Transactions</div>
            </div>
            <div class="metric">
                <div class="metric-value">{stats.get('fraud', 0):,}</div>
                <div class="metric-label">Fraud Detected</div>
            </div>
            <div class="metric">
                <div class="metric-value">{stats.get('fraud_rate', 0):.1f}%</div>
                <div class="metric-label">Fraud Rate</div>
            </div>
            <div class="metric">
                <div class="metric-value">${stats.get('amount_saved', 0):,.0f}</div>
                <div class="metric-label">Amount Saved</div>
            </div>
            
            <h2>🚨 Fraud Cases</h2>
            <table>
                <tr>
                    <th>Date</th>
                    <th>Amount</th>
                    <th>Country</th>
                    <th>Status</th>
                </tr>
        """
        
        for case in fraud_cases[:20]:  # Top 20
            html += f"""
                <tr>
                    <td>{case.get('Time', 'N/A')}</td>
                    <td>${case.get('Amount', 0):,.2f}</td>
                    <td>{case.get('Country', 'N/A')}</td>
                    <td><strong style="color: #f5576c;">FRAUD</strong></td>
                </tr>
            """
        
        html += """
            </table>
            
            <h2>📈 Recommendations</h2>
            <ul>
                <li>Continue monitoring high-value transactions</li>
                <li>Review international transaction patterns</li>
                <li>Update fraud detection models monthly</li>
                <li>Implement additional verification for amounts > $10,000</li>
            </ul>
            
            <footer style="margin-top: 50px; padding-top: 20px; border-top: 2px solid #ddd; color: #666;">
                <p>Fraud Detection System v2.0 | Confidential Report</p>
            </footer>
        </body>
        </html>
        """
        return html
    
    def get_download_link(self, html, filename="fraud_report.html"):
        """Generate download link for HTML report"""
        b64 = base64.b64encode(html.encode()).decode()
        return f'<a href="data:text/html;base64,{b64}" download="{filename}" style="background: #667eea; color: white; padding: 12px 24px; text-decoration: none; border-radius: 5px; display: inline-block; margin: 10px 0;">📥 Download Report</a>'
