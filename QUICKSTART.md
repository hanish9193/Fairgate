# FairGate Quick Start Guide

Get FairGate running in 5 minutes.

## Prerequisites

- Node.js 18+
- Python 3.10+
- pnpm (or npm)

## Step 1: Install Frontend (2 minutes)

```bash
cd /path/to/fairgate
pnpm install
cp .env.example .env.local

# Edit .env.local:
# NEXT_PUBLIC_API_URL=http://localhost:8000/api
# NEXT_PUBLIC_FIREBASE_API_KEY=demo-key
# (Keep demo values for local testing)

pnpm dev
# → Open http://localhost:3000
```

## Step 2: Install Backend (2 minutes)

```bash
cd backend
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

pip install -r requirements.txt
cp ../.env.example .env

# Edit .env:
# FIREBASE_PROJECT_ID=demo-project
# (Keep demo values for local testing)

python -m uvicorn main:app --reload --port 8000
# → Open http://localhost:8000/docs
```

## Step 3: Try the Demo (1 minute)

1. Frontend: http://localhost:3000
2. Click "Hiring Demo" tab
3. Select a candidate (e.g., "Sarah Johnson")
4. See hiring score
5. Enable "FairGate" toggle to see bias analysis

## Done!

You now have FairGate running locally:
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs

## What to Explore

### 1. Dashboard Tab
- Decision stream with real-time updates
- Bias heatmap visualization
- Fairness certificates
- System status

### 2. Hiring Demo Tab
- 6 diverse candidates
- Hiring scoring AI
- Before/after FairGate comparison
- Counterfactual bias analysis

### 3. Audit Trail Tab
- Complete decision log
- Bias detection events
- CSV export
- Compliance information

## Common Commands

```bash
# Frontend
pnpm dev          # Start development server
pnpm build        # Build for production
pnpm test         # Run tests
pnpm lint         # Check linting

# Backend
python -m uvicorn main:app --reload    # Development
python -m uvicorn main:app              # Production
pytest backend/ -v                       # Run tests
```

## Troubleshooting

### Frontend Can't Connect to Backend
```bash
# Check .env.local
NEXT_PUBLIC_API_URL=http://localhost:8000/api

# Check backend is running
curl http://localhost:8000/docs
```

### Backend Port Conflict
```bash
# Check what's on port 8000
lsof -i :8000

# Use different port
python -m uvicorn main:app --port 8001
```

### Python Module Errors
```bash
# Reinstall dependencies
pip install --upgrade -r requirements.txt
```

## File Structure

```
fairgate/
├── app/               # Next.js pages
├── components/        # React components
├── lib/              # Utilities
├── backend/          # FastAPI backend
├── public/           # Static files
├── README.md         # Full documentation
├── SETUP.md          # Detailed setup
└── DEPLOYMENT.md     # Production guide
```

## Next Steps

1. **Setup Guide**: See [SETUP.md](./SETUP.md) for Firebase integration
2. **Testing**: See [TESTING.md](./TESTING.md) for test procedures
3. **Deployment**: See [DEPLOYMENT.md](./DEPLOYMENT.md) for production
4. **Full Docs**: See [PROJECT_SUMMARY.md](./PROJECT_SUMMARY.md) for complete overview

## Demo Script (3 minutes)

```
0:00 - Show Dashboard, decide stream
0:30 - Click Hiring Demo tab
1:00 - Select Patricia Martinez (older female)
1:15 - Enable FairGate toggle
1:30 - Explain bias metrics
1:45 - Show Audit Trail
2:00 - Conclude: FairGate enables responsible AI
```

## Key Features

✓ Real-time decision analysis
✓ Counterfactual fairness engine
✓ Interactive hiring demo
✓ Complete audit trail
✓ Fairness certificates
✓ Glassmorphic UI design
✓ Production-ready code
✓ Comprehensive documentation

## Support

- Check browser console (F12) for frontend errors
- Check terminal for backend errors
- Read SETUP.md for detailed troubleshooting
- Review TESTING.md for test procedures

---

**Ready to build fair AI? Let's go!**
