"""
Test OpenRouter API Key
"""

import os
import requests
from dotenv import load_dotenv

load_dotenv()

def test_openrouter():
    api_key = os.getenv('OPENROUTER_API_KEY')
    
    if not api_key:
        print("❌ OPENROUTER_API_KEY not found in .env file")
        return False
    
    print(f"🔑 API Key found: {api_key[:20]}...")
    print("\n🧪 Testing OpenRouter API...\n")
    
    try:
        headers = {
            'Authorization': f'Bearer {api_key}',
            'Content-Type': 'application/json',
            'HTTP-Referer': 'https://relaunchher.com',
            'X-Title': 'ReLaunchHer'
        }
        
        payload = {
            'model': 'google/gemini-2.0-flash-exp:free',
            'messages': [{'role': 'user', 'content': 'Say "Hello" in one word'}],
            'max_tokens': 10
        }
        
        response = requests.post(
            'https://openrouter.ai/api/v1/chat/completions',
            json=payload,
            headers=headers,
            timeout=30
        )
        
        if response.status_code == 200:
            result = response.json()
            message = result['choices'][0]['message']['content']
            print(f"✅ OpenRouter API is working!")
            print(f"📝 Response: {message}")
            print(f"\n💰 Credits info:")
            print(f"   Model used: {payload['model']}")
            return True
        else:
            print(f"❌ API Error: {response.status_code}")
            print(f"📄 Response: {response.text}")
            
            if response.status_code == 401:
                print("\n⚠️  Invalid API key. Please check:")
                print("   1. Go to https://openrouter.ai/keys")
                print("   2. Verify your API key is correct")
                print("   3. Update OPENROUTER_API_KEY in .env file")
            elif response.status_code == 402:
                print("\n⚠️  Insufficient credits. Please:")
                print("   1. Go to https://openrouter.ai/credits")
                print("   2. Add credits to your account")
            
            return False
            
    except requests.exceptions.Timeout:
        print("❌ Request timeout. Check your internet connection.")
        return False
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False

if __name__ == '__main__':
    print("🌸 ReLaunchHer - OpenRouter API Test\n")
    test_openrouter()
