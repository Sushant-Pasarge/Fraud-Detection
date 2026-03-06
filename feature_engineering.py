import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from collections import defaultdict

class FraudFeatureEngine:
    def __init__(self):
        self.card_history = defaultdict(list)
        self.velocity_window = timedelta(hours=1)
    
    def add_velocity_features(self, transaction_row, card_number):
        """Add velocity-based features"""
        current_time = pd.to_datetime(transaction_row.get("Time", datetime.now()))
        amount = float(transaction_row.get("Amount", 0))
        
        # Get recent transactions for this card
        recent = self.card_history[card_number]
        cutoff = current_time - self.velocity_window
        recent = [t for t in recent if t["time"] > cutoff]
        
        features = {
            "txn_count_1h": len(recent),
            "total_amount_1h": sum(t["amount"] for t in recent),
            "avg_amount_1h": np.mean([t["amount"] for t in recent]) if recent else 0,
            "max_amount_1h": max([t["amount"] for t in recent]) if recent else 0,
            "time_since_last": (current_time - recent[-1]["time"]).total_seconds() if recent else 999999
        }
        
        # Add current transaction to history
        recent.append({"time": current_time, "amount": amount})
        self.card_history[card_number] = recent[-50:]  # Keep last 50
        
        return features
    
    def add_time_features(self, transaction_row):
        """Extract time-based features"""
        try:
            dt = pd.to_datetime(transaction_row.get("Time", datetime.now()))
        except:
            dt = datetime.now()
        
        return {
            "hour": dt.hour,
            "day_of_week": dt.weekday(),
            "is_weekend": 1 if dt.weekday() >= 5 else 0,
            "is_night": 1 if dt.hour < 6 or dt.hour > 22 else 0
        }
    
    def add_amount_features(self, transaction_row):
        """Amount-based risk features"""
        amount = float(transaction_row.get("Amount", 0))
        
        return {
            "amount_log": np.log1p(amount),
            "is_round_amount": 1 if amount % 100 == 0 else 0,
            "is_high_amount": 1 if amount > 10000 else 0
        }
    
    def engineer_features(self, transaction_row, card_number):
        """Generate all engineered features"""
        features = {}
        features.update(self.add_velocity_features(transaction_row, card_number))
        features.update(self.add_time_features(transaction_row))
        features.update(self.add_amount_features(transaction_row))
        return features
