"""
Quick setup script for Fraud Detection System
"""
import os
import sys

def create_env_file():
    """Create .env file from template"""
    if os.path.exists(".env"):
        response = input(".env file already exists. Overwrite? (y/n): ")
        if response.lower() != 'y':
            print("Skipping .env creation")
            return
    
    print("\n🔧 Setting up environment variables...")
    print("Enter your Twilio credentials (or press Enter to skip):\n")
    
    account_sid = input("TWILIO_ACCOUNT_SID: ").strip()
    auth_token = input("TWILIO_AUTH_TOKEN: ").strip()
    from_sms = input("TWILIO_FROM_SMS (e.g., +1234567890): ").strip()
    to_sms = input("TWILIO_TO_SMS (e.g., +1234567890): ").strip()
    
    with open(".env", "w") as f:
        f.write(f"TWILIO_ACCOUNT_SID={account_sid}\n")
        f.write(f"TWILIO_AUTH_TOKEN={auth_token}\n")
        f.write(f"TWILIO_FROM_SMS={from_sms}\n")
        f.write(f"TWILIO_TO_SMS={to_sms}\n")
    
    print("✅ .env file created")

def check_dependencies():
    """Check if required packages are installed"""
    print("\n📦 Checking dependencies...")
    
    required = [
        "streamlit", "pandas", "numpy", "scikit-learn", 
        "joblib", "shap", "matplotlib", "seaborn", "pytest"
    ]
    
    missing = []
    for package in required:
        try:
            __import__(package)
        except ImportError:
            missing.append(package)
    
    if missing:
        print(f"❌ Missing packages: {', '.join(missing)}")
        print("\nInstall with: pip install -r requirements.txt")
        return False
    
    print("✅ All dependencies installed")
    return True

def check_data_files():
    """Check if required data files exist"""
    print("\n📊 Checking data files...")
    
    required_files = ["dataset.csv", "creditcard.csv"]
    missing = [f for f in required_files if not os.path.exists(f)]
    
    if missing:
        print(f"⚠️  Missing data files: {', '.join(missing)}")
        print("Please add your dataset files to the project directory")
        return False
    
    print("✅ Data files found")
    return True

def train_models():
    """Train models if not already trained"""
    print("\n🤖 Checking models...")
    
    model_files = ["svm_model.jb", "logistic_model.jb", "scaler.jb", "pca.jb"]
    missing = [f for f in model_files if not os.path.exists(f)]
    
    if missing:
        print(f"⚠️  Missing model files: {', '.join(missing)}")
        response = input("\nTrain models now? (y/n): ")
        if response.lower() == 'y':
            print("Training models... This may take a few minutes.")
            os.system(f"{sys.executable} train_improved.py")
        else:
            print("⚠️  Models not trained. Run 'python train_improved.py' manually")
            return False
    else:
        print("✅ Model files found")
    
    return True

def main():
    print("=" * 60)
    print("🚀 Fraud Detection System - Setup")
    print("=" * 60)
    
    # Step 1: Create .env
    create_env_file()
    
    # Step 2: Check dependencies
    if not check_dependencies():
        print("\n❌ Setup incomplete. Install dependencies first.")
        return
    
    # Step 3: Check data files
    if not check_data_files():
        print("\n⚠️  Setup incomplete. Add data files to continue.")
        return
    
    # Step 4: Train models
    train_models()
    
    print("\n" + "=" * 60)
    print("✅ Setup complete!")
    print("=" * 60)
    print("\nNext steps:")
    print("1. Review .env file and add your credentials")
    print("2. Run: streamlit run app.py")
    print("3. Run tests: pytest test_fraud_detection.py -v")
    print("\n📚 See README.md for detailed documentation")

if __name__ == "__main__":
    main()
