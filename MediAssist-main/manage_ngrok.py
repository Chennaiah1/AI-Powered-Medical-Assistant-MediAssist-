# manage_ngrok.py
"""
Helper script to manage ngrok tunnels and URLs for MediGenius
"""

import os
import json
from pyngrok import ngrok
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def save_ngrok_url(url):
    """Save current ngrok URL to a file for reference"""
    data = {"current_url": str(url), "timestamp": "2026-02-05"}
    with open("ngrok_url.json", "w") as f:
        json.dump(data, f, indent=2)
    print(f"💾 URL saved to ngrok_url.json: {url}")

def load_saved_url():
    """Load previously saved ngrok URL"""
    try:
        with open("ngrok_url.json", "r") as f:
            data = json.load(f)
        return data.get("current_url")
    except FileNotFoundError:
        return None

def setup_persistent_ngrok():
    """Setup ngrok with auth token for better stability"""
    auth_token = os.getenv('NGROK_AUTH_TOKEN')

    if auth_token:
        ngrok.set_auth_token(auth_token)
        print("✅ ngrok auth token configured")
        return True
    else:
        print("⚠️  No NGROK_AUTH_TOKEN found in .env")
        print("   URLs will change on restart")
        print("   Get token: https://dashboard.ngrok.com/get-started/your-authtoken")
        return False

def get_ngrok_status():
    """Get current ngrok tunnel status"""
    try:
        tunnels = ngrok.get_tunnels()
        if tunnels:
            for tunnel in tunnels:
                print(f"🟢 Active tunnel: {tunnel.public_url} → {tunnel.config['addr']}")
                save_ngrok_url(tunnel.public_url)
        else:
            print("🔴 No active ngrok tunnels")
    except Exception as e:
        print(f"❌ Error checking tunnels: {e}")

def cleanup_ngrok():
    """Clean up ngrok tunnels"""
    try:
        ngrok.kill()
        print("🧹 All ngrok tunnels cleaned up")
    except Exception as e:
        print(f"❌ Error cleaning up: {e}")

if __name__ == "__main__":
    print("MediGenius ngrok Manager")
    print("=" * 30)

    while True:
        print("\nOptions:")
        print("1. Check current tunnels")
        print("2. Setup persistent ngrok (auth token)")
        print("3. Load saved URL")
        print("4. Cleanup tunnels")
        print("5. Exit")

        choice = input("\nChoose option (1-5): ").strip()

        if choice == "1":
            get_ngrok_status()
        elif choice == "2":
            setup_persistent_ngrok()
        elif choice == "3":
            saved_url = load_saved_url()
            if saved_url:
                print(f"📁 Saved URL: {saved_url}")
            else:
                print("❌ No saved URL found")
        elif choice == "4":
            cleanup_ngrok()
        elif choice == "5":
            break
        else:
            print("❌ Invalid choice")