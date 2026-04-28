# FairGate Setup Guide

Complete step-by-step instructions to run FairGate locally and deploy to production.

## Prerequisites

### Required Software
- Node.js 18.x or higher
- Python 3.10 or higher
- pnpm or npm
- Git
- A terminal/command line

### Required Accounts
- Google Cloud Project with Gemini API enabled
- Firebase project with Firestore enabled
- Vercel account (for deployment)

## Part 1: Firebase Setup (Required)

1. **Create Firebase Project**
   - Go to [Firebase Console](https://console.firebase.google.com)
   - Click "Add project"
   - Name it "FairGate"
   - Enable Google Analytics (optional)

2. **Enable Firestore Database**
   - In Firebase Console, go to "Firestore Database"
   - Click "Create database"
   - Start in production mode
   - Choose your nearest region

3. **Create Service Account**
   - Go to Project Settings → Service Accounts
   - Click "Generate new private key"
   - Save the JSON file as `firebase-key.json` in backend folder

4. **Get Firebase Configuration**
   - Go to Project Settings → General
   - Under "Your apps", create a Web app
   - Copy the Firebase config object
   - You'll need these values for .env.local

## Part 2: Google Gemini API Setup

1. **Enable Gemini API**
   - Go to [Google Cloud Console](https://console.cloud.google.com)
   - Select your Firebase project
   - Enable the "Google Generative AI API"

2. **Create API Key**
   - Go to Credentials
   - Click "Create Credentials" → "API Key"
   - Copy the API key (restrict it to Generative AI API)

## Part 3: Frontend Setup

```bash
# 1. Install dependencies
cd /path/to/fairgate
pnpm install

# 2. Create .env.local
cp .env.example .env.local

# 3. Edit .env.local with your values:
# NEXT_PUBLIC_API_URL=http://localhost:8000/api
# FIREBASE_API_KEY=your_firebase_api_key
# FIREBASE_AUTH_DOMAIN=your-project.firebaseapp.com
# FIREBASE_PROJECT_ID=your-project-id
# FIREBASE_STORAGE_BUCKET=your-project.appspot.com
# FIREBASE_MESSAGING_SENDER_ID=your-sender-id
# FIREBASE_APP_ID=your-app-id

# 4. Start dev server
pnpm dev

# Frontend will be at http://localhost:3000
```

## Part 4: Backend Setup

```bash
# 1. Navigate to backend
cd backend

# 2. Create Python environment
python3 -m venv venv

# 3. Activate environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Create .env file
cp ../.env.example .env

# 6. Edit .env with your Firebase and Gemini API keys:
# FIREBASE_API_KEY=your_firebase_api_key
# FIREBASE_PROJECT_ID=your-project-id
# GOOGLE_API_KEY=your_gemini_api_key
# FIREBASE_AUTH_DOMAIN=your-project.firebaseapp.com
# etc.

# 7. Set Firebase key file path
export GOOGLE_APPLICATION_CREDENTIALS=./firebase-key.json

# 8. Start FastAPI server
python -m uvicorn main:app --reload --port 8000

# Backend will be at http://localhost:8000
# API docs at http://localhost:8000/docs
```

## Part 5: Verify Installation

1. **Check Frontend**
   - Open http://localhost:3000
   - See FairGate dashboard

2. **Check Backend**
   - Open http://localhost:8000/docs
   - Should see Swagger API documentation
   - Try calling `/api/demo/hiring` endpoint

3. **Check Connection**
   - Go to Demo tab in frontend
   - Click on a candidate
   - Should see decision analysis

## Part 6: Initialize Firestore Data

The backend will auto-create Firestore collections on first use. To seed demo data:

```bash
# In backend directory
python -c "from firebase_service import init_demo_data; init_demo_data()"
```

## Troubleshooting

### Backend Won't Start
```bash
# Check Python version
python3 --version  # Should be 3.10+

# Reinstall dependencies
pip install --upgrade -r requirements.txt

# Check for port conflict
lsof -i :8000  # See what's on port 8000
```

### Frontend Can't Connect to Backend
```bash
# Verify API URL in .env.local
NEXT_PUBLIC_API_URL=http://localhost:8000/api

# Check CORS in backend/main.py
# Should include http://localhost:3000

# Test with curl
curl http://localhost:8000/api/demo/hiring
```

### Firebase Connection Issues
```bash
# Verify credentials file path
export GOOGLE_APPLICATION_CREDENTIALS=./firebase-key.json

# Check file permissions
ls -la firebase-key.json

# Verify project ID in .env
FIREBASE_PROJECT_ID=your-actual-project-id
```

### Gemini API Errors
```bash
# Verify API is enabled
# Go to Google Cloud Console → APIs & Services → Enabled APIs
# Should show "Google Generative AI API"

# Check API key
echo $GOOGLE_API_KEY  # Should not be empty

# Try test call
python -c "from gemini_wrapper import HiringAI; print(HiringAI.evaluate(...))"
```

## Part 7: Running Tests

```bash
# Frontend tests
pnpm test

# Backend tests
pytest backend/ -v

# Manual testing
# 1. Go to http://localhost:3000/demo
# 2. Click candidates and verify scores load
# 3. Check /audit tab for logging
# 4. Check /dashboard for metrics
```

## Part 8: Deployment to Vercel (Frontend)

```bash
# 1. Create Vercel account at vercel.com

# 2. Connect GitHub repo
vercel link

# 3. Add environment variables
vercel env add NEXT_PUBLIC_API_URL

# 4. Deploy
vercel deploy --prod

# Your site will be live at vercel-generated-url.vercel.app
```

## Part 9: Deployment to Cloud Run (Backend)

```bash
# 1. Enable Cloud Run in Google Cloud Console

# 2. Create Dockerfile in backend/
cat > backend/Dockerfile << 'EOF'
FROM python:3.10
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8080"]
EOF

# 3. Build and deploy
gcloud run deploy fairgate-backend \
  --source backend \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated

# 4. Update frontend .env.local
NEXT_PUBLIC_API_URL=https://fairgate-backend-xxxxx.run.app/api
```

## Running the 3-Minute Demo

### Setup
1. Ensure both frontend and backend are running
2. Open http://localhost:3000
3. Navigate to "Hiring Demo" tab

### Demo Script (3 minutes)
```
TIME  | ACTION
-----|-----------------------------------
0:00 | Start at Dashboard, show decision stream
0:30 | Click on "Hiring Demo" tab
1:00 | Select a female candidate
1:15 | Show decision score (may be lower)
1:30 | Enable FairGate toggle
1:45 | Show counterfactual comparison
2:00 | Explain bias metrics
2:15 | Navigate to Audit tab
2:30 | Show certificate and compliance info
2:45 | Conclude: FairGate enables responsible AI
3:00 | End
```

## Production Checklist

- [ ] Firebase Firestore with proper RLS enabled
- [ ] Environment variables set in Vercel
- [ ] Environment variables set in Cloud Run
- [ ] HTTPS enforced
- [ ] Rate limiting configured
- [ ] Audit logging enabled
- [ ] Database backups configured
- [ ] Error monitoring setup (Sentry)
- [ ] Performance monitoring enabled
- [ ] API documentation updated

## Support

For issues:
1. Check browser console (Frontend)
2. Check terminal (Backend) 
3. Check Firebase Firestore (Database)
4. Read SETUP.md troubleshooting section
5. Check GitHub issues

---

Happy deploying!
