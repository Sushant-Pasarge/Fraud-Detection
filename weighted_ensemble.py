import numpy as np
import pandas as pd
import joblib
from sklearn.metrics import roc_auc_score

class WeightedEnsemble:
    def __init__(self, models, weights=None):
        self.models = models
        self.weights = weights or self._equal_weights()
    
    def _equal_weights(self):
        n = len(self.models)
        return {name: 1.0/n for name in self.models.keys()}
    
    def calibrate_weights(self, X_val, y_val):
        """Calibrate weights based on validation performance"""
        scores = {}
        for name, model in self.models.items():
            if hasattr(model, 'predict_proba'):
                y_pred_proba = model.predict_proba(X_val)[:, 1]
                scores[name] = roc_auc_score(y_val, y_pred_proba)
            else:
                y_pred = model.predict(X_val)
                scores[name] = roc_auc_score(y_val, y_pred)
        
        # Normalize scores to weights
        total = sum(scores.values())
        self.weights = {name: score/total for name, score in scores.items()}
        return self.weights
    
    def predict_proba(self, X):
        """Weighted probability prediction"""
        weighted_proba = np.zeros((X.shape[0], 2))
        
        for name, model in self.models.items():
            weight = self.weights.get(name, 0)
            if hasattr(model, 'predict_proba'):
                proba = model.predict_proba(X)
            else:
                pred = model.predict(X)
                proba = np.column_stack([1-pred, pred])
            
            weighted_proba += weight * proba
        
        return weighted_proba
    
    def predict(self, X, threshold=0.5):
        """Predict class labels"""
        proba = self.predict_proba(X)
        return (proba[:, 1] >= threshold).astype(int)
    
    def save(self, path="weighted_ensemble.jb"):
        joblib.dump({"weights": self.weights}, path)
    
    @classmethod
    def load(cls, models, path="weighted_ensemble.jb"):
        data = joblib.load(path)
        return cls(models, weights=data["weights"])
