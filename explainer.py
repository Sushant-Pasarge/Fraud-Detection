import numpy as np
import pandas as pd
import shap
import joblib
import matplotlib.pyplot as plt

class FraudExplainer:
    def __init__(self, model, scaler, pca, background_data=None):
        self.model = model
        self.scaler = scaler
        self.pca = pca
        self.explainer = None
        if background_data is not None:
            self.init_explainer(background_data)
    
    def init_explainer(self, background_data):
        """Initialize SHAP explainer with background data"""
        X_scaled = self.scaler.transform(background_data)
        X_pca = self.pca.transform(X_scaled)
        self.explainer = shap.KernelExplainer(self.model.predict_proba, X_pca[:100])
    
    def explain_prediction(self, transaction_row):
        """Generate SHAP explanation for a single transaction"""
        if self.explainer is None:
            return None
        
        X = transaction_row.reindex(columns=self.scaler.feature_names_in_, fill_value=0)
        X_scaled = self.scaler.transform(X)
        X_pca = self.pca.transform(X_scaled)
        
        shap_values = self.explainer.shap_values(X_pca)
        return shap_values
    
    def plot_explanation(self, shap_values, feature_names=None):
        """Plot SHAP force plot"""
        if feature_names is None:
            feature_names = [f"PC{i+1}" for i in range(len(shap_values[0]))]
        
        shap.force_plot(
            self.explainer.expected_value[1],
            shap_values[1][0],
            feature_names=feature_names,
            matplotlib=True
        )
        return plt.gcf()
