# System Architecture

```
┌─────────────────────────────────────────────────────────────────────┐
│                     FRAUD DETECTION SYSTEM v2.0                      │
└─────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────┐
│                          USER INTERFACE                              │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │                    Streamlit App (app.py)                     │  │
│  │  • Fraud Detection  • Model Evaluation  • Real-time Sim      │  │
│  │  • Manual Transaction  • Model Comparison  • Monitoring      │  │
│  └──────────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────┐
│                      CONFIGURATION LAYER                             │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────────────────┐ │
│  │  config.py   │  │  .env file   │  │  secrets.toml (Twilio)   │ │
│  │  Settings    │  │  Env Vars    │  │  API Credentials         │ │
│  └──────────────┘  └──────────────┘  └──────────────────────────┘ │
└─────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────┐
│                      FEATURE ENGINEERING                             │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │              feature_engineering.py                           │  │
│  │  • Velocity Features (txn/hour, amount/hour)                 │  │
│  │  • Time Features (hour, day, weekend, night)                 │  │
│  │  • Amount Features (log, round, high amount)                 │  │
│  │  • Historical Patterns (per card tracking)                   │  │
│  └──────────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────┐
│                         PREDICTION LAYER                             │
│                                                                       │
│  ┌────────────────────────────────────────────────────────────────┐ │
│  │                   WEIGHTED ENSEMBLE                             │ │
│  │              (weighted_ensemble.py)                             │ │
│  │                                                                 │ │
│  │  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐      │ │
│  │  │   SVM    │  │ LogReg   │  │   KNN    │  │ NaiveBay │      │ │
│  │  │  (40%)   │  │  (30%)   │  │  (20%)   │  │  (10%)   │      │ │
│  │  └──────────┘  └──────────┘  └──────────┘  └──────────┘      │ │
│  │                                                                 │ │
│  │  Weighted Probability → Threshold → Final Prediction           │ │
│  └────────────────────────────────────────────────────────────────┘ │
│                                                                       │
│  ┌────────────────────────────────────────────────────────────────┐ │
│  │              ANOMALY DETECTION (UNSUPERVISED)                   │ │
│  │                (anomaly_detector.py)                            │ │
│  │                                                                 │ │
│  │  ┌──────────────────────────────────────────────────────────┐ │ │
│  │  │           Isolation Forest                                │ │ │
│  │  │  • Trained on legitimate transactions only                │ │ │
│  │  │  • Detects novel fraud patterns                           │ │ │
│  │  │  • Anomaly score: -1 (anomaly) to 1 (normal)              │ │ │
│  │  └──────────────────────────────────────────────────────────┘ │ │
│  └────────────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────┐
│                      EXPLAINABILITY LAYER                            │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │                    explainer.py (SHAP)                        │  │
│  │  • Feature importance for each prediction                    │  │
│  │  • Force plots showing contribution                          │  │
│  │  • Helps analysts understand "why fraud?"                    │  │
│  └──────────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────┐
│                      MONITORING & ALERTS                             │
│                                                                       │
│  ┌────────────────────────────────────────────────────────────────┐ │
│  │              MODEL MONITORING (model_monitor.py)                │ │
│  │  • Performance tracking (accuracy, precision, recall, F1)      │ │
│  │  • Drift detection (compares recent vs baseline)              │ │
│  │  • Metrics history (last 1000 predictions)                    │ │
│  │  • Auto-alerts when performance degrades                      │ │
│  └────────────────────────────────────────────────────────────────┘ │
│                                                                       │
│  ┌────────────────────────────────────────────────────────────────┐ │
│  │                 ALERT SYSTEM (alerts.py)                        │ │
│  │  • SMS alerts via Twilio                                       │ │
│  │  • WhatsApp alerts via Twilio                                 │ │
│  │  • Rate limiting (cooldown period)                            │ │
│  │  • Sound alerts in UI                                         │ │
│  └────────────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────┐
│                         DATA PERSISTENCE                             │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────────────────┐ │
│  │ history.     │  │ blocked_     │  │ model_metrics.json       │ │
│  │ parquet      │  │ cards.json   │  │ (performance logs)       │ │
│  └──────────────┘  └──────────────┘  └──────────────────────────┘ │
└─────────────────────────────────────────────────────────────────────┘


═══════════════════════════════════════════════════════════════════════
                            DATA FLOW
═══════════════════════════════════════════════════════════════════════

Transaction Input
      │
      ▼
Feature Engineering ──────┐
      │                   │
      ▼                   ▼
Preprocessing      Velocity/Time/Amount Features
(Scaler + PCA)            │
      │                   │
      ├───────────────────┘
      │
      ▼
┌─────────────────────────────────────┐
│  Parallel Prediction                │
│  ├─ Weighted Ensemble (supervised)  │
│  └─ Isolation Forest (unsupervised) │
└─────────────────────────────────────┘
      │
      ▼
Ensemble Decision
      │
      ├─ If FRAUD ──────────┐
      │                     │
      ▼                     ▼
   Genuine            ┌──────────────┐
      │               │ Alert System │
      │               │ Block Card   │
      │               │ Log Event    │
      │               └──────────────┘
      │                     │
      └─────────────────────┘
                │
                ▼
         Model Monitor
         (Log metrics)
                │
                ▼
         Check for Drift
                │
                ├─ Drift Detected ──> Alert Admin
                │
                └─ No Drift ──> Continue


═══════════════════════════════════════════════════════════════════════
                         TRAINING PIPELINE
═══════════════════════════════════════════════════════════════════════

dataset.csv / creditcard.csv
      │
      ▼
Data Preprocessing
  • Balance classes
  • Train/Val/Test split
  • Feature scaling
  • PCA dimensionality reduction
      │
      ▼
Train Individual Models
  • SVM (RBF kernel)
  • Logistic Regression
  • KNN
  • Naive Bayes
      │
      ▼
Calibrate Ensemble Weights
  • Evaluate on validation set
  • Calculate ROC-AUC per model
  • Normalize to weights
      │
      ▼
Train Anomaly Detector
  • Use only legitimate transactions
  • Fit Isolation Forest
      │
      ▼
Save Models
  • svm_model.jb
  • logistic_model.jb
  • knn_model.jb
  • naive_bayes_model.jb
  • scaler.jb
  • pca.jb
  • isolation_forest.jb
  • weighted_ensemble.jb


═══════════════════════════════════════════════════════════════════════
                         TESTING FRAMEWORK
═══════════════════════════════════════════════════════════════════════

test_fraud_detection.py
  │
  ├─ test_luhn_check()
  ├─ test_masked_card()
  ├─ test_heuristic_predict()
  ├─ test_feature_engineering()
  ├─ test_anomaly_detector()
  └─ test_weighted_ensemble()

Run: pytest test_fraud_detection.py -v


═══════════════════════════════════════════════════════════════════════
                      SECURITY ARCHITECTURE
═══════════════════════════════════════════════════════════════════════

Credentials Management:
  .env file (local) ──┐
                      ├──> config.py ──> Application
  secrets.toml ───────┘

Protected by:
  • .gitignore (prevents commits)
  • Environment variables
  • No hardcoded secrets

Card Data Security:
  Raw PAN ──> Masked (****1111) ──> Storage
  Raw PAN never persisted to disk


═══════════════════════════════════════════════════════════════════════
                         FILE STRUCTURE
═══════════════════════════════════════════════════════════════════════

fraud-detection-system/
├── Core Application
│   ├── app.py                    # Main Streamlit UI
│   ├── config.py                 # Configuration management
│   └── alerts.py                 # Alert system
│
├── ML Models
│   ├── weighted_ensemble.py      # Ensemble predictor
│   ├── anomaly_detector.py       # Isolation Forest
│   ├── explainer.py              # SHAP explainability
│   └── feature_engineering.py    # Feature generation
│
├── Monitoring
│   └── model_monitor.py          # Performance tracking
│
├── Training
│   ├── train_model.py            # Original training
│   ├── train_improved.py         # Enhanced training
│   └── train_knn_nb.py           # KNN/NB training
│
├── Testing
│   └── test_fraud_detection.py   # Unit tests
│
├── Setup & Config
│   ├── setup.py                  # Setup wizard
│   ├── requirements.txt          # Dependencies
│   ├── .env.example              # Env template
│   ├── .gitignore                # Git exclusions
│   └── config.ini                # Legacy config
│
├── Documentation
│   ├── README.md                 # User guide
│   ├── IMPROVEMENTS.md           # Detailed improvements
│   ├── IMPLEMENTATION.md         # Quick reference
│   └── ARCHITECTURE.md           # This file
│
└── Data & Models
    ├── *.jb                      # Trained models
    ├── *.csv                     # Datasets
    ├── *.parquet                 # Transaction history
    └── *.json                    # Configs & logs
```
