# setup_twilio.py
"""
Helper script to configure Twilio WhatsApp webhook with ngrok URL
"""

import os
from dotenv import load_dotenv
from twilio.rest import Client

# Load environment variables
load_dotenv()

def setup_twilio_webhook(ngrok_url):
    """Configure Twilio WhatsApp webhook with ngrok URL"""

    account_sid = os.getenv('TWILIO_ACCOUNT_SID')
    auth_token = os.getenv('TWILIO_AUTH_TOKEN')
    phone_number = os.getenv('TWILIO_PHONE_NUMBER')

    if not all([account_sid, auth_token, phone_number]):
        print("❌ Missing Twilio credentials in .env file")
        print("Please set: TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN, TWILIO_PHONE_NUMBER")
        return False

    try:
        client = Client(account_sid, auth_token)

        # Update WhatsApp webhook
        webhook_url = f"{ngrok_url}/whatsapp"

        # For sandbox, we need to update the sandbox configuration
        # Note: This is for Twilio Sandbox. For production, use different approach
        print("📱 To configure WhatsApp webhook:")
        print(f"1. Go to Twilio Console: https://console.twilio.com/")
        print("2. Navigate to Messaging → Try it out → WhatsApp")
        print("3. Set the webhook URL to:")
        print(f"   {webhook_url}")
        print("4. Method: POST")
        print("\n✅ Copy this URL and configure it manually in Twilio Console")

        return True

    except Exception as e:
        print(f"❌ Error configuring Twilio: {e}")
        return False

if __name__ == "__main__":
    ngrok_url = input("Enter your ngrok URL (e.g., https://abc123.ngrok.io): ").strip()
    if ngrok_url:
        setup_twilio_webhook(ngrok_url)
    else:
        print("Please provide a valid ngrok URL")