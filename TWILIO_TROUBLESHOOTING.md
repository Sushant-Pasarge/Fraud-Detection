# Twilio Alert Troubleshooting Guide

## Error: "Unable to create record: Authenticate"

This error means Twilio cannot authenticate your credentials.

## Quick Fixes

### 1. Verify Credentials
Your credentials in `.env.example` appear to be test/invalid credentials.

**Get your real credentials:**
1. Go to https://console.twilio.com/
2. Login to your account
3. Find your **Account SID** and **Auth Token** on the dashboard
4. Copy them to your `.env` file

### 2. Update .env File

Create a `.env` file (not .env.example) with REAL credentials:

```bash
# Get these from https://console.twilio.com/
TWILIO_ACCOUNT_SID=ACxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
TWILIO_AUTH_TOKEN=your_real_auth_token_here
TWILIO_FROM_SMS=+19045697937
TWILIO_TO_SMS=+916360891990
```

### 3. Common Issues

**Issue**: Credentials are expired or invalid
- **Fix**: Generate new Auth Token in Twilio Console

**Issue**: Using test credentials
- **Fix**: Upgrade to paid Twilio account or use trial credits

**Issue**: Account suspended
- **Fix**: Check Twilio account status and billing

**Issue**: Wrong phone number format
- **Fix**: Use E.164 format: +[country code][number]
  - Example: +916360891990 (India)
  - Example: +19045697937 (US)

### 4. Test Credentials

```python
# test_twilio.py
from twilio.rest import Client
import os
from dotenv import load_dotenv

load_dotenv()

account_sid = os.getenv("TWILIO_ACCOUNT_SID")
auth_token = os.getenv("TWILIO_AUTH_TOKEN")

print(f"Testing credentials...")
print(f"Account SID: {account_sid[:10]}...")

try:
    client = Client(account_sid, auth_token)
    account = client.api.accounts(account_sid).fetch()
    print(f"✅ Authentication successful!")
    print(f"Account Status: {account.status}")
except Exception as e:
    print(f"❌ Authentication failed: {e}")
```

Run: `python test_twilio.py`

### 5. Disable Alerts (Temporary)

If you don't need SMS alerts right now, disable them in the app:

In Streamlit UI:
- Uncheck "💬 WhatsApp/SMS (Twilio)" checkbox
- Alerts will only show in the UI

### 6. Alternative: Use Mock Alerts

For development/testing without Twilio:

```python
# In alerts.py, add mock mode
def send_twilio_alert(message, mock=True):
    if mock:
        print(f"📱 MOCK ALERT: {message}")
        return True
    # ... rest of code
```

## Quick Disable

To completely disable Twilio alerts, comment out in `app.py`:

```python
# if twilio_enabled:
#     send_twilio_alert(...)
```

## Need Help?

1. Check Twilio account status: https://console.twilio.com/
2. Verify billing: https://console.twilio.com/billing
3. Check phone number verification: https://console.twilio.com/phone-numbers
4. Twilio support: https://support.twilio.com/

## Free Alternative

If you don't have Twilio credits, the system works fine without SMS alerts:
- ✅ UI alerts (toast notifications)
- ✅ Sound alerts
- ✅ Visual fraud indicators
- ✅ All fraud detection features

SMS is optional!
