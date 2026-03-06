import pandas as pd
import joblib
from sklearn.ensemble import IsolationForest
from sklearn.model_selection import train_test_split

def train_anomaly_detector(data_path="creditcard.csv", contamination=0.01):
    """Train Isolation Forest for anomaly detection"""
    data = pd.read_csv(data_path)
    
    # Use only legitimate transactions for training
    legit = data[data["Class"] == 0].drop("Class", axis=1)
    
    # Load existing preprocessing
    scaler = joblib.load("scaler.jb")
    pca = joblib.load("pca.jb")
    
    X = legit.reindex(columns=scaler.feature_names_in_, fill_value=0)
    X_scaled = scaler.transform(X)
    X_pca = pca.transform(X_scaled)
    
    # Train Isolation Forest
    iso_forest = IsolationForest(
        contamination=contamination,
        random_state=42,
        n_estimators=100
    )
    iso_forest.fit(X_pca)
    
    joblib.dump(iso_forest, "isolation_forest.jb")
    print(f"✅ Isolation Forest trained with contamination={contamination}")
    return iso_forest

def predict_anomaly(transaction_row, iso_forest, scaler, pca):
    """Predict if transaction is anomaly (-1) or normal (1)"""
    X = transaction_row.reindex(columns=scaler.feature_names_in_, fill_value=0)
    X_scaled = scaler.transform(X)
    X_pca = pca.transform(X_scaled)
    
    prediction = iso_forest.predict(X_pca)
    score = iso_forest.score_samples(X_pca)
    
    return {
        "is_anomaly": prediction[0] == -1,
        "anomaly_score": float(score[0]),
        "pred": 1 if prediction[0] == -1 else 0
    }

if __name__ == "__main__":
    train_anomaly_detector()
