"""
ReLaunchHer Environment Test Script
Run this to verify your setup before starting the server
"""

import os
from dotenv import load_dotenv

load_dotenv()

def test_env():
    print("🌸 ReLaunchHer Environment Test\n")
    
    required_vars = [
        'FIREBASE_API_KEY',
        'FIREBASE_AUTH_DOMAIN',
        'FIREBASE_PROJECT_ID',
        'FIREBASE_STORAGE_BUCKET',
        'FIREBASE_MESSAGING_SENDER_ID',
        'FIREBASE_APP_ID',
        'GROQ_API_KEY'
    ]
    
    missing = []
    present = []
    
    for var in required_vars:
        value = os.getenv(var)
        if value:
            present.append(var)
            print(f"✅ {var}: Set")
        else:
            missing.append(var)
            print(f"❌ {var}: Missing")
    
    print(f"\n📊 Summary:")
    print(f"   Present: {len(present)}/{len(required_vars)}")
    print(f"   Missing: {len(missing)}/{len(required_vars)}")
    
    if missing:
        print(f"\n⚠️  Missing variables: {', '.join(missing)}")
        print("   Please add them to your .env file")
        return False
    else:
        print("\n✨ All environment variables are set!")
        print("   You can now run: python server.py")
        return True

if __name__ == '__main__':
    test_env()
