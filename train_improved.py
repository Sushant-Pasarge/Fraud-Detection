import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.neighbors import KNeighborsClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import classification_report
from weighted_ensemble import WeightedEnsemble
from anomaly_detector import train_anomaly_detector

# Load dataset
data = pd.read_csv("dataset.csv")

# Balance dataset
frauds = data[data["Class"] == 1]
non_frauds = data[data["Class"] == 0].sample(n=5000, random_state=42)
data_small = pd.concat([frauds, non_frauds]).sample(frac=1, random_state=42)

X = data_small.drop("Class", axis=1)
y = data_small["Class"]

# Split: train, validation, test
X_temp, X_test, y_temp, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
X_train, X_val, y_train, y_val = train_test_split(X_temp, y_temp, test_size=0.2, random_state=42, stratify=y_temp)

# Preprocessing
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_val_scaled = scaler.transform(X_val)
X_test_scaled = scaler.transform(X_test)

pca = PCA(n_components=28)
X_train_pca = pca.fit_transform(X_train_scaled)
X_val_pca = pca.transform(X_val_scaled)
X_test_pca = pca.transform(X_test_scaled)

# Train models
print("Training models...")
models = {
    "lr": LogisticRegression(max_iter=1000, class_weight="balanced"),
    "svm": SVC(kernel="rbf", probability=True, class_weight="balanced"),
    "knn": KNeighborsClassifier(n_neighbors=5),
    "nb": GaussianNB()
}

for name, model in models.items():
    print(f"Training {name}...")
    model.fit(X_train_pca, y_train)
    joblib.dump(model, f"{name}_model.jb" if name != "lr" else "logistic_model.jb")

# Save preprocessing
joblib.dump(scaler, "scaler.jb")
joblib.dump(pca, "pca.jb")

# Create weighted ensemble
print("\nCalibrating weighted ensemble...")
ensemble = WeightedEnsemble(models)
weights = ensemble.calibrate_weights(X_val_pca, y_val)
print(f"Optimized weights: {weights}")
ensemble.save()

# Evaluate on test set
y_pred = ensemble.predict(X_test_pca)
print("\n📊 Weighted Ensemble Performance:")
print(classification_report(y_test, y_pred))

# Train anomaly detector
print("\nTraining anomaly detector...")
train_anomaly_detector("dataset.csv")

print("\n✅ All models trained and saved!")
