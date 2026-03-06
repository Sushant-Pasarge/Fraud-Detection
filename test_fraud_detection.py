import pytest
import pandas as pd
import numpy as np
from datetime import datetime

def test_luhn_check():
    """Test Luhn algorithm validation"""
    from app import luhn_check
    
    assert luhn_check("4111111111111111") == True  # Valid Visa test
    assert luhn_check("1234567812345678") == False  # Invalid
    assert luhn_check("123") == False  # Too short

def test_masked_card():
    """Test card masking"""
    from app import masked_card
    
    assert masked_card("4111111111111111") == "**** **** **** 1111"
    assert masked_card("123") == "****"

def test_heuristic_predict():
    """Test heuristic fraud detection"""
    from app import heuristic_predict_row
    
    # High amount should flag fraud
    row = pd.DataFrame([{"Amount": 25000, "Status": "success", "Country": "IN"}])
    pred = heuristic_predict_row(row)
    assert pred == 1
    
    # Low amount should be genuine
    row = pd.DataFrame([{"Amount": 100, "Status": "success", "Country": "IN"}])
    pred = heuristic_predict_row(row)
    assert pred == 0

def test_feature_engineering():
    """Test feature engineering"""
    from feature_engineering import FraudFeatureEngine
    
    engine = FraudFeatureEngine()
    row = {"Time": datetime.now().isoformat(), "Amount": 1000}
    
    features = engine.engineer_features(row, "4111111111111111")
    
    assert "txn_count_1h" in features
    assert "hour" in features
    assert "amount_log" in features

def test_anomaly_detector():
    """Test anomaly detection"""
    from anomaly_detector import predict_anomaly
    import joblib
    
    try:
        iso_forest = joblib.load("isolation_forest.jb")
        scaler = joblib.load("scaler.jb")
        pca = joblib.load("pca.jb")
        
        # Create test transaction
        row = pd.DataFrame([{f"V{i}": 0.0 for i in range(1, 29)}])
        row["Amount"] = 1000
        row["Time"] = 0
        
        result = predict_anomaly(row, iso_forest, scaler, pca)
        
        assert "is_anomaly" in result
        assert "anomaly_score" in result
    except FileNotFoundError:
        pytest.skip("Model files not found")

def test_weighted_ensemble():
    """Test weighted ensemble"""
    from weighted_ensemble import WeightedEnsemble
    from sklearn.linear_model import LogisticRegression
    from sklearn.svm import SVC
    
    # Create dummy models
    X = np.random.rand(100, 10)
    y = np.random.randint(0, 2, 100)
    
    lr = LogisticRegression().fit(X, y)
    svm = SVC(probability=True).fit(X, y)
    
    ensemble = WeightedEnsemble({"lr": lr, "svm": svm})
    
    # Test prediction
    X_test = np.random.rand(10, 10)
    pred = ensemble.predict(X_test)
    
    assert len(pred) == 10
    assert all(p in [0, 1] for p in pred)

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
