# ReLaunchHer Setup Guide 🌸

## Quick Start

### Prerequisites
- Python 3.8 or higher
- Firebase account
- OpenRouter AI account

### Step-by-Step Setup

#### 1. Clone the Repository
```bash
git clone <your-repo-url>
cd relaunchher
```

#### 2. Install Python Dependencies
```bash
pip install -r requirements.txt
```

#### 3. Firebase Configuration

**A. Create Firebase Project:**
1. Go to https://console.firebase.google.com/
2. Click "Add project"
3. Enter project name: "relaunchher"
4. Disable Google Analytics (optional)
5. Click "Create project"

**B. Enable Authentication:**
1. In Firebase Console, go to "Authentication"
2. Click "Get started"
3. Click "Email/Password"
4. Enable it and click "Save"

**C. Create Firestore Database:**
1. Go to "Firestore Database"
2. Click "Create database"
3. Select "Start in test mode" (for development)
4. Choose a location
5. Click "Enable"

**D. Get Firebase Config:**
1. Go to Project Settings (gear icon)
2. Scroll to "Your apps" section
3. Click the web icon (</>)
4. Register your app
5. Copy the config values

**E. Generate Service Account Key:**
1. Go to Project Settings > Service Accounts
2. Click "Generate new private key"
3. Save the JSON file securely (DON'T commit to Git!)
4. Open the JSON file and copy:
   - `project_id`
   - `private_key`
   - `client_email`

#### 4. OpenRouter AI Setup

1. Go to https://openrouter.ai/
2. Sign up or log in
3. Go to "Keys" section
4. Click "Create Key"
5. Copy your API key
6. Add credits to your account (Settings > Credits)

#### 5. Environment Variables

Create `.env` file in the root directory:

```bash
cp .env.example .env
```

Edit `.env` and fill in your values:

```env
# Firebase Web Config (from step 3D)
FIREBASE_API_KEY=AIzaSyXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
FIREBASE_AUTH_DOMAIN=your-project.firebaseapp.com
FIREBASE_PROJECT_ID=your-project-id
FIREBASE_STORAGE_BUCKET=your-project.appspot.com
FIREBASE_MESSAGING_SENDER_ID=123456789012
FIREBASE_APP_ID=1:123456789012:web:abcdef123456

# Firebase Service Account (from step 3E)
FIREBASE_CLIENT_EMAIL=firebase-adminsdk-xxxxx@your-project.iam.gserviceaccount.com
FIREBASE_PRIVATE_KEY="-----BEGIN PRIVATE KEY-----\nYOUR_PRIVATE_KEY_HERE\n-----END PRIVATE KEY-----\n"

# OpenRouter AI (from step 4)
OPENROUTER_API_KEY=sk-or-v1-xxxxxxxxxxxxxxxxxxxxxxxxxxxxx

# Server Port
PORT=3000
```

**Important:** Keep the quotes around FIREBASE_PRIVATE_KEY and ensure `\n` characters are preserved.

#### 6. Run the Application

```bash
python server.py
```

Open your browser and go to: http://localhost:3000

## Testing the Application

### 1. Sign Up
- Click "Sign up" tab
- Fill in all fields
- Check the declaration checkbox
- Click "Create account"

### 2. Test AI Features
- Go to "AI Resume Gap"
- Fill in your career break details
- Click "reframe with AI"
- Wait for AI-generated response

### 3. Test Job Discovery
- Go to "Job Discovery"
- Note: Initially empty (add jobs via API or Firebase Console)

### 4. Test Peer Support
- Go to "Peer Support"
- Write a post
- Click "post"

## Adding Sample Data

### Add Sample Jobs (via Firebase Console)

1. Go to Firestore Database
2. Click "Start collection"
3. Collection ID: `jobs`
4. Add document with fields:
   ```
   title: "Product Manager (Returnship)"
   company: "TechCorp"
   mode: "remote"
   type: "returnship"
   tags: ["diversity", "flexible"]
   createdAt: (current timestamp)
   ```

### Add Sample Mentors

Collection ID: `mentors`
Document fields:
```
name: "Priya Sharma"
title: "Director of Engineering"
industry: "tech"
sessions: 5
createdAt: (current timestamp)
```

## Troubleshooting

### Error: "Firebase Admin SDK initialization failed"
- Check your FIREBASE_PRIVATE_KEY format
- Ensure it's wrapped in quotes
- Verify `\n` characters are present

### Error: "OpenRouter API unavailable"
- Verify your API key is correct
- Check if you have credits in your OpenRouter account
- Test API key at https://openrouter.ai/keys

### Error: "Port 3000 already in use"
- Change PORT in .env file to another port (e.g., 5000)
- Or kill the process using port 3000

### Firebase Authentication not working
- Verify Email/Password is enabled in Firebase Console
- Check FIREBASE_API_KEY is correct
- Ensure your domain is authorized in Firebase Console

## Deployment

### Deploy to Heroku

```bash
# Install Heroku CLI
# Login to Heroku
heroku login

# Create app
heroku create relaunchher

# Set environment variables
heroku config:set FIREBASE_API_KEY=your_key
heroku config:set FIREBASE_AUTH_DOMAIN=your_domain
# ... set all other variables

# Deploy
git push heroku main
```

### Deploy to Railway

1. Go to https://railway.app/
2. Click "New Project"
3. Select "Deploy from GitHub repo"
4. Connect your repository
5. Add environment variables in Settings
6. Deploy

## Security Checklist

- [ ] `.env` file is in `.gitignore`
- [ ] Firebase service account key is not committed
- [ ] Firestore security rules are configured
- [ ] OpenRouter API key is kept secret
- [ ] CORS is properly configured for production

## Support

For issues or questions, please open an issue on GitHub.

---

Made with 💕 for women restarting their careers
