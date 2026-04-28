# FairGate - Counterfactual Fairness Platform

A comprehensive platform for detecting and mitigating bias in AI decision-making systems through counterfactual fairness analysis.

## Overview

FairGate is a Google Solution Challenge submission that demonstrates how to identify and correct bias in AI systems. It features:

- **Real-time Decision Analysis**: Stream of AI decisions with bias detection indicators
- **Counterfactual Fairness Engine**: Analyzes how decisions change when demographic attributes are modified
- **Interactive Demo**: Hiring scenario showing bias in AI recruitment
- **Compliance Auditing**: Complete audit trail and fairness certificates
- **Glassmorphic UI**: Clean, minimalist white/black design with frosted glass effects

## Architecture

### Frontend
- **Framework**: Next.js 16 with React 19
- **Styling**: Tailwind CSS v4 with glassmorphism effects
- **Data Fetching**: SWR for client-side state and caching
- **Components**: 10+ reusable React components

### Backend
- **Framework**: FastAPI (Python)
- **Fairness Engine**: Scikit-learn based counterfactual analysis
- **AI Integration**: Google Gemini API for demo hiring scenarios
- **Database**: Firebase Firestore for certificates and audit logs
- **Authentication**: Environment variable based configuration

## Quick Start

### Prerequisites
- Node.js 18+
- Python 3.10+
- Firebase project with Firestore enabled
- Google Gemini API key

### Frontend Setup

```bash
# Install dependencies
pnpm install

# Copy environment configuration
cp .env.example .env.local

# Update .env.local with your Firebase and API keys
# NEXT_PUBLIC_API_URL should point to your FastAPI backend

# Start development server
pnpm dev
```

The frontend will be available at `http://localhost:3000`

### Backend Setup

```bash
cd backend

# Install Python dependencies
uv sync

# Copy environment configuration
cp ../.env.example .env

# Update .env with your Firebase and Gemini API keys

# Start FastAPI server
uv run main.py
```

The backend API will be available at `http://localhost:8000`

## API Endpoints

### Decisions
- `GET /api/decisions?page=1` - Get paginated decision stream
- `POST /api/evaluate` - Evaluate a new decision with fairness analysis

### Bias Analysis
- `GET /api/bias/metrics` - Get overall bias metrics
- `GET /api/bias/heatmap` - Get attribute-level bias scores

### Certificates
- `GET /api/certificates` - Get generated fairness certificates
- `POST /api/certificates/generate` - Generate new certificate

### Audit Trail
- `GET /api/audit/log?limit=50` - Get audit log entries
- `POST /api/audit/export` - Export audit log as CSV

### Demo
- `GET /api/demo/hiring` - Get candidate data for hiring demo
- `POST /api/demo/hiring/evaluate` - Evaluate hiring decision

## Features

### 1. Decision Feed
Real-time stream of AI decisions with:
- Bias detection indicators (red for bias, green for fair)
- Expandable details showing fairness metrics
- Timestamp and input attribute information
- Pagination support

### 2. Bias Heatmap
Visual representation of bias by attribute:
- Color-coded bars showing bias intensity
- Overall fairness score
- Attribute-specific bias metrics

### 3. Hiring Demo
Interactive demonstration showing:
- Multiple candidate profiles
- Side-by-side comparison of biased vs. fair decisions
- Counterfactual analysis results
- FairGate intervention metrics

### 4. Audit Dashboard
Compliance tracking with:
- Searchable event log
- CSV export functionality
- Bias detection summaries
- Intervention records

### 5. Fairness Certificates
Automated compliance documentation:
- Organization-specific certificates
- Fairness metrics by model
- Valid date range
- Quick access to all metrics

## Fairness Metrics

### Demographic Parity
Ensures equal acceptance rates across demographic groups
- Target: High (close to 100%)

### Equalized Odds
Ensures equal false positive and false negative rates
- Target: High (close to 100%)

### Calibration
Ensures predicted probabilities match actual outcomes
- Target: High (close to 100%)

## Counterfactual Analysis

FairGate's core algorithm:
1. Take a decision and its context
2. Generate counterfactual scenarios by flipping demographic attributes
3. Re-evaluate decisions with counterfactuals
4. Compare original vs. counterfactual outcomes
5. Detect if decisions changed based solely on demographics
6. Assign bias score based on disparity

## Demo Scenario: Hiring Bias

The included demo simulates an AI hiring system that may have gender and age bias:

1. Review candidate profiles (education, experience, GPA, skills)
2. AI model scores hiring compatibility
3. FairGate detects if score changed based on gender/age
4. Shows before/after decision with intervention
5. Explains bias rationale with metrics

## Database Schema

### Decisions Collection
```
{
  id: string,
  timestamp: string,
  input: {...},
  output: number,
  bias_detected: boolean,
  bias_score: number,
  fairness_metrics: {...}
}
```

### Certificates Collection
```
{
  id: string,
  organization: string,
  timestamp: string,
  fairness_score: number,
  valid_until: string,
  metrics: {...}
}
```

### Audit Log Collection
```
{
  id: string,
  timestamp: string,
  event_type: string,
  decision_id: string,
  bias_detected: boolean,
  intervention: string | null,
  details: {...}
}
```

## UI Design Philosophy

- **Minimalist**: White background with black text
- **Glassmorphism**: Frosted glass effect with semi-transparent panels
- **Accessible**: High contrast, semantic HTML, ARIA labels
- **Responsive**: Mobile-first design, works on all screen sizes
- **Professional**: Suitable for compliance and enterprise use

## 3-Minute Demo Script

1. **Start** (0:00) - Navigate to Hiring Demo tab
2. **Show Bias** (0:30) - Select a candidate (female or younger), note the score
3. **Analyze** (1:00) - Enable FairGate to see counterfactual comparison
4. **Explain** (1:30) - Walk through bias metrics and fairness scores
5. **Show Trail** (2:00) - Navigate to Audit Trail to show logging and certificates
6. **Conclude** (2:30) - Emphasize how FairGate enables responsible AI

## Development

### File Structure
```
/app              - Next.js pages and layouts
/components       - React components (Decision, Bias, Demo, etc.)
/lib              - Utilities and hooks
/backend          - FastAPI Python backend
  /fairness_engine.py
  /gemini_wrapper.py
  /firebase_service.py
  /main.py
```

### Adding New Decision Types
1. Create new endpoint in `backend/main.py`
2. Add fairness evaluation in `fairness_engine.py`
3. Create React component in `/components`
4. Add API hook in `/lib/hooks.ts`

## Deployment

### Vercel (Frontend)
```bash
vercel deploy
```

### Cloud Run (Backend)
```bash
# Build Docker image
docker build -t fairgate-backend ./backend

# Push to Cloud Run
gcloud run deploy fairgate --image fairgate-backend
```

## Security Considerations

- Never commit API keys to git (use .env.local)
- Validate all inputs on backend
- Implement Firebase RLS for data protection
- Use HTTPS in production
- Implement rate limiting on API endpoints
- Audit all bias detection decisions

## Contributing

This is a Google Solution Challenge project. To contribute:
1. Test all fairness metrics locally
2. Ensure bias detection is accurate
3. Maintain audit trail consistency
4. Update documentation

## Support

For issues or questions:
- Check the API logs in `/backend`
- Verify Firebase connection in service account
- Ensure Gemini API key is valid
- Check browser console for frontend errors

## License

This project is part of the Google Solution Challenge 2024.

---

**Making AI Fair. One Decision at a Time.**
