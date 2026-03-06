import pandas as pd
import numpy as np

class FraudExplainer:
    """Generate human-readable explanations for fraud predictions"""
    
    def __init__(self):
        self.risk_factors = {
            'high_amount': {'threshold': 10000, 'weight': 0.3},
            'international': {'countries': ['IN', 'US'], 'weight': 0.25},
            'unusual_time': {'hours': range(22, 6), 'weight': 0.15},
            'velocity': {'max_per_hour': 5, 'weight': 0.2},
            'round_amount': {'weight': 0.1}
        }
    
    def explain(self, transaction, prediction, confidence):
        """Generate natural language explanation"""
        reasons = []
        risk_score = 0
        
        amount = float(transaction.get('Amount', 0))
        country = str(transaction.get('Country', 'IN')).upper()
        
        # High amount
        if amount > self.risk_factors['high_amount']['threshold']:
            reasons.append(f"💰 High transaction amount (${amount:,.2f})")
            risk_score += self.risk_factors['high_amount']['weight']
        
        # International
        if country not in self.risk_factors['international']['countries']:
            reasons.append(f"🌍 International transaction from {country}")
            risk_score += self.risk_factors['international']['weight']
        
        # Round amount
        if amount % 1000 == 0 and amount > 1000:
            reasons.append(f"🔢 Suspiciously round amount")
            risk_score += self.risk_factors['round_amount']['weight']
        
        # Generate summary
        if prediction == 1:
            summary = f"⚠️ **FRAUD ALERT** (Confidence: {confidence*100:.1f}%)\n\n"
            summary += "**Risk Factors Detected:**\n"
            for reason in reasons:
                summary += f"- {reason}\n"
            summary += f"\n**Risk Score:** {risk_score*100:.0f}/100"
        else:
            summary = f"✅ **LEGITIMATE TRANSACTION** (Confidence: {confidence*100:.1f}%)\n\n"
            summary += "**Transaction appears normal:**\n"
            summary += f"- Amount within typical range (${amount:,.2f})\n"
            summary += f"- Domestic transaction ({country})\n"
            summary += f"- No suspicious patterns detected"
        
        return summary, reasons, risk_score

def get_fraud_recommendations(prediction, amount, country):
    """Get actionable recommendations"""
    if prediction == 1:
        return [
            "🚫 Block transaction immediately",
            "📞 Contact cardholder for verification",
            "🔒 Temporarily freeze card",
            "📝 File fraud report",
            "🔍 Review recent transaction history"
        ]
    else:
        return [
            "✅ Approve transaction",
            "📊 Log for analytics",
            "🔔 Monitor for patterns"
        ]
