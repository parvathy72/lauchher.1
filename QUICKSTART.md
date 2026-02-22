# Quick Setup Guide 🌸

## What You Need

1. **Firebase Account** (Free)
2. **OpenRouter AI Account** (Paid - needs credits)
3. **Python 3.8+**

## Step-by-Step Setup

### Step 1: Firebase Setup (5 minutes)

1. Go to https://console.firebase.google.com/
2. Click "Add project" → Name it "relaunchher" → Create
3. **Enable Authentication:**
   - Click "Authentication" → "Get started"
   - Click "Email/Password" → Enable → Save
4. **Enable Realtime Database:**
   - Click "Realtime Database" → "Create Database"
   - Choose location → "Start in test mode" → Enable
5. **Get Firebase Config:**
   - Click ⚙️ (Settings) → "Project settings"
   - Scroll to "Your apps" → Click web icon `</>`
   - Register app → Copy the config values

### Step 2: OpenRouter Setup (2 minutes)

1. Go to https://openrouter.ai/
2. Sign up / Login
3. Go to "Keys" → "Create Key" → Copy it
4. Go to "Credits" → Add credits ($5 minimum recommended)

### Step 3: Install & Configure (3 minutes)

1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Create `.env` file** (copy from `.env.example`):
   ```env
   FIREBASE_API_KEY=AIzaSy...
   FIREBASE_AUTH_DOMAIN=relaunchher-xxxxx.firebaseapp.com
   FIREBASE_PROJECT_ID=relaunchher-xxxxx
   FIREBASE_STORAGE_BUCKET=relaunchher-xxxxx.appspot.com
   FIREBASE_MESSAGING_SENDER_ID=123456789
   FIREBASE_APP_ID=1:123456789:web:abc123
   OPENROUTER_API_KEY=sk-or-v1-...
   PORT=3000
   ```

3. **Test your setup:**
   ```bash
   python test_env.py
   ```

### Step 4: Run the App

```bash
python server.py
```

Open: http://localhost:3000

## Troubleshooting

### "Module not found" error
```bash
pip install -r requirements.txt
```

### "Firebase initialization failed"
- Check your Firebase config values in `.env`
- Make sure Realtime Database is enabled (not just Firestore)

### "OpenRouter API error"
- Verify your API key is correct
- Check if you have credits in your OpenRouter account

### Port already in use
Change `PORT=3000` to `PORT=5000` in `.env`

## Testing the App

1. **Sign Up:**
   - Click "Sign up" tab
   - Fill all fields
   - Check the declaration box
   - Click "Create account"

2. **Test AI Features:**
   - Go to "AI Resume Gap"
   - Fill in details
   - Click "reframe with AI"
   - Wait for response (takes 3-5 seconds)

3. **Add Sample Data** (via Firebase Console):
   - Go to Firebase Console → Realtime Database
   - Click "+" to add data:
   
   ```json
   {
     "jobs": {
       "job1": {
         "title": "Product Manager (Returnship)",
         "company": "TechCorp",
         "mode": "remote",
         "type": "returnship",
         "tags": ["diversity", "flexible"]
       }
     },
     "mentors": {
       "mentor1": {
         "name": "Priya Sharma",
         "title": "Director of Engineering",
         "industry": "tech",
         "sessions": 5
       }
     }
   }
   ```

## Ready to Deploy?

See `README.md` for deployment instructions to Heroku or Railway.

## Need Help?

Open an issue on GitHub or check the full `SETUP_GUIDE.md`

---

Made with 💕 for women restarting their careers
