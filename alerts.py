import streamlit as st
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def send_twilio_alert(message):
    try:
        # Try Streamlit secrets first, then environment variables
        if "twilio" in st.secrets:
            account_sid = st.secrets["twilio"]["account_sid"]
            auth_token = st.secrets["twilio"]["auth_token"]
            from_sms = st.secrets["twilio"]["from_sms"]
            to_sms = st.secrets["twilio"]["to_sms"]
        else:
            account_sid = os.getenv("TWILIO_ACCOUNT_SID")
            auth_token = os.getenv("TWILIO_AUTH_TOKEN")
            from_sms = os.getenv("TWILIO_FROM_SMS")
            to_sms = os.getenv("TWILIO_TO_SMS")
        
        if not all([account_sid, auth_token, from_sms, to_sms]):
            st.warning("⚠️ Twilio credentials not configured")
            return False
        
        from twilio.rest import Client
        client = Client(account_sid, auth_token)
        client.messages.create(
            body=message,
            from_=from_sms,
            to=to_sms
        )
        st.success("✅ SMS alert sent successfully!")
        return True
    except Exception as e:
        st.error(f"❌ Twilio alert failed: {e}")
        return False