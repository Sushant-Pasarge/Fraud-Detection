import pandas as pd
import numpy as np
from datetime import datetime
import json
import os

class ModelMonitor:
    def __init__(self, metrics_file="model_metrics.json"):
        self.metrics_file = metrics_file
        self.metrics_history = self._load_history()
    
    def _load_history(self):
        if os.path.exists(self.metrics_file):
            with open(self.metrics_file, 'r') as f:
                return json.load(f)
        return []
    
    def log_prediction(self, y_true, y_pred, y_proba=None, metadata=None):
        """Log prediction metrics"""
        from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
        
        metrics = {
            "timestamp": datetime.now().isoformat(),
            "accuracy": float(accuracy_score([y_true], [y_pred])),
            "precision": float(precision_score([y_true], [y_pred], zero_division=0)),
            "recall": float(recall_score([y_true], [y_pred], zero_division=0)),
            "f1": float(f1_score([y_true], [y_pred], zero_division=0)),
            "prediction": int(y_pred),
            "actual": int(y_true),
            "probability": float(y_proba) if y_proba else None,
            "metadata": metadata or {}
        }
        
        self.metrics_history.append(metrics)
        self._save_history()
        return metrics
    
    def _save_history(self):
        with open(self.metrics_file, 'w') as f:
            json.dump(self.metrics_history[-1000:], f, indent=2)  # Keep last 1000
    
    def detect_drift(self, window_size=100, threshold=0.1):
        """Detect performance drift"""
        if len(self.metrics_history) < window_size * 2:
            return {"drift_detected": False, "message": "Insufficient data"}
        
        recent = self.metrics_history[-window_size:]
        baseline = self.metrics_history[-window_size*2:-window_size]
        
        recent_f1 = np.mean([m["f1"] for m in recent])
        baseline_f1 = np.mean([m["f1"] for m in baseline])
        
        drift = abs(recent_f1 - baseline_f1)
        drift_detected = drift > threshold
        
        return {
            "drift_detected": drift_detected,
            "drift_magnitude": float(drift),
            "recent_f1": float(recent_f1),
            "baseline_f1": float(baseline_f1),
            "threshold": threshold
        }
    
    def get_summary(self, last_n=100):
        """Get performance summary"""
        if not self.metrics_history:
            return {}
        
        recent = self.metrics_history[-last_n:]
        return {
            "total_predictions": len(self.metrics_history),
            "recent_accuracy": np.mean([m["accuracy"] for m in recent]),
            "recent_precision": np.mean([m["precision"] for m in recent]),
            "recent_recall": np.mean([m["recall"] for m in recent]),
            "recent_f1": np.mean([m["f1"] for m in recent]),
            "fraud_rate": np.mean([m["actual"] for m in recent])
        }
