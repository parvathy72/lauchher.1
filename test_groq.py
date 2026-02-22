"""
Test Groq API Key (Free LLaMA)
"""

import os
import requests
from dotenv import load_dotenv

load_dotenv()

def test_groq():
    api_key = os.getenv('GROQ_API_KEY')
    
    if not api_key:
        print("❌ GROQ_API_KEY not found in .env file")
        print("\n📝 Get your FREE API key:")
        print("   1. Go to https://console.groq.com/")
        print("   2. Sign up (free)")
        print("   3. Click 'API Keys' → 'Create API Key'")
        print("   4. Copy the key and add to .env file")
        return False
    
    print(f"🔑 API Key found: {api_key[:20]}...")
    print("\n🧪 Testing Groq API (Free LLaMA)...\n")
    
    try:
        headers = {
            'Authorization': f'Bearer {api_key}',
            'Content-Type': 'application/json'
        }
        
        payload = {
            'model': 'llama-3.3-70b-versatile',
            'messages': [{'role': 'user', 'content': 'Say "Hello" in one word'}],
            'max_tokens': 10
        }
        
        response = requests.post(
            'https://api.groq.com/openai/v1/chat/completions',
            json=payload,
            headers=headers,
            timeout=30
        )
        
        if response.status_code == 200:
            result = response.json()
            message = result['choices'][0]['message']['content']
            print(f"✅ Groq API is working!")
            print(f"📝 Response: {message}")
            print(f"\n💰 Model: {payload['model']} (FREE)")
            print(f"✨ You're ready to use FREE LLaMA models!")
            return True
        else:
            print(f"❌ API Error: {response.status_code}")
            print(f"📄 Response: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False

if __name__ == '__main__':
    print("🌸 ReLaunchHer - Groq API Test (Free LLaMA)\n")
    test_groq()
