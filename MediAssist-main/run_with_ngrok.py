# run_with_ngrok.py
"""
Run the MediGenius app with ngrok for public access (WhatsApp integration)
"""

import os
import threading
import time
from pyngrok import ngrok
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def start_ngrok():
    """Start ngrok tunnel"""
    try:
        # Kill any existing ngrok processes
        ngrok.kill()

        # Set auth token if available (for persistent URLs)
        auth_token = os.getenv('NGROK_AUTH_TOKEN')
        if auth_token:
            ngrok.set_auth_token(auth_token)
            print("✅ ngrok auth token set - URLs will be more stable")
        else:
            print("⚠️  No ngrok auth token found - URL will change each restart")
            print("   Get token at: https://dashboard.ngrok.com/get-started/your-authtoken")

        # Start ngrok tunnel on port 5000
        public_url = ngrok.connect(5000)
        print("=" * 60)
        print("NGROK TUNNEL ESTABLISHED")
        print("=" * 60)
        print(f"Public URL: {public_url}")
        print("Use this URL for your Twilio WhatsApp webhook!")
        if not auth_token:
            print("\n🔄 NOTE: This URL changes when you restart ngrok")
            print("   For persistent URLs, add NGROK_AUTH_TOKEN to .env")
        print("=" * 60)

        # Keep the tunnel alive
        while True:
            time.sleep(1)

    except Exception as e:
        print(f"Error starting ngrok: {e}")

def start_flask_app():
    """Start the Flask application"""
    from app import app

    print("Starting Flask app on port 5000...")
    app.run(host="0.0.0.0", port=5000, debug=False)

if __name__ == "__main__":
    print("MediGenius - Starting with ngrok tunnel...")

    # Start ngrok in a separate thread
    ngrok_thread = threading.Thread(target=start_ngrok, daemon=True)
    ngrok_thread.start()

    # Give ngrok time to establish
    time.sleep(3)

    # Start Flask app
    start_flask_app()