"""
Quick Twilio credential tester
Run: python test_twilio_credentials.py
"""
import os
from dotenv import load_dotenv

load_dotenv()

def test_credentials():
    print("=" * 60)
    print("🔍 Twilio Credential Checker")
    print("=" * 60)
    
    # Check if credentials exist
    account_sid = os.getenv("TWILIO_ACCOUNT_SID")
    auth_token = os.getenv("TWILIO_AUTH_TOKEN")
    from_sms = os.getenv("TWILIO_FROM_SMS")
    to_sms = os.getenv("TWILIO_TO_SMS")
    
    print("\n📋 Checking environment variables...")
    
    if not account_sid:
        print("❌ TWILIO_ACCOUNT_SID not found in .env")
        return False
    else:
        print(f"✅ TWILIO_ACCOUNT_SID: {account_sid[:10]}...")
    
    if not auth_token:
        print("❌ TWILIO_AUTH_TOKEN not found in .env")
        return False
    else:
        print(f"✅ TWILIO_AUTH_TOKEN: {auth_token[:5]}...")
    
    if not from_sms:
        print("⚠️  TWILIO_FROM_SMS not set")
    else:
        print(f"✅ TWILIO_FROM_SMS: {from_sms}")
    
    if not to_sms:
        print("⚠️  TWILIO_TO_SMS not set")
    else:
        print(f"✅ TWILIO_TO_SMS: {to_sms}")
    
    # Test authentication
    print("\n🔐 Testing authentication...")
    try:
        from twilio.rest import Client
        client = Client(account_sid, auth_token)
        account = client.api.accounts(account_sid).fetch()
        
        print(f"✅ Authentication successful!")
        print(f"   Account Status: {account.status}")
        print(f"   Account Type: {account.type}")
        
        # Check balance (if available)
        try:
            balance = client.balance.fetch()
            print(f"   Balance: {balance.currency} {balance.balance}")
        except:
            pass
        
        return True
        
    except Exception as e:
        print(f"❌ Authentication failed!")
        print(f"   Error: {str(e)}")
        print("\n💡 Solutions:")
        print("   1. Get real credentials from https://console.twilio.com/")
        print("   2. Check if account is active and has credits")
        print("   3. Verify Auth Token hasn't expired")
        print("   4. Or disable SMS alerts in the app (they're optional)")
        return False

if __name__ == "__main__":
    success = test_credentials()
    
    print("\n" + "=" * 60)
    if success:
        print("✅ Twilio is configured correctly!")
        print("   You can now use SMS/WhatsApp alerts")
    else:
        print("⚠️  Twilio not configured")
        print("   The app will work without SMS alerts")
        print("   UI alerts and fraud detection still work!")
    print("=" * 60)
