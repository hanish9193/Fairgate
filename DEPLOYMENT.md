# FairGate Deployment Guide

Production deployment instructions for the FairGate platform.

## Pre-Deployment Checklist

- [ ] All tests passing locally
- [ ] Firebase Firestore configured with RLS
- [ ] Google Gemini API fully enabled
- [ ] Environment variables documented
- [ ] Security review completed
- [ ] Performance benchmarks met
- [ ] Monitoring configured
- [ ] Backups enabled

## Architecture Diagram

```
┌─────────────────────────────────────────────────┐
│              Frontend (Vercel)                   │
│  Next.js 16 + React + SWR                       │
│  https://fairgate.vercel.app                    │
└────────────────────┬────────────────────────────┘
                     │ HTTP/HTTPS
                     │
┌────────────────────▼────────────────────────────┐
│            API Gateway / Cloud Run               │
│         FastAPI Backend (Python)                 │
│    https://fairgate-backend.run.app              │
└────────┬───────────────┬──────────────┬──────────┘
         │               │              │
         │               │              │
    ┌────▼────┐   ┌──────▼──────┐  ┌──▼────────┐
    │Firebase  │   │   Google    │  │ Logging & │
    │Firestore │   │   Gemini    │  │Monitoring│
    │Database  │   │   API       │  │ (Sentry) │
    └──────────┘   └─────────────┘  └──────────┘
```

## Step 1: Frontend Deployment (Vercel)

### Option 1: Using Vercel CLI

```bash
# Login to Vercel
vercel login

# Link project
vercel link

# Set environment variables
vercel env add NEXT_PUBLIC_API_URL
# Input: https://fairgate-backend.run.app/api
vercel env add NEXT_PUBLIC_FIREBASE_API_KEY
vercel env add NEXT_PUBLIC_FIREBASE_AUTH_DOMAIN
# ... add all NEXT_PUBLIC_* variables

# Deploy to production
vercel deploy --prod
```

### Option 2: GitHub Integration

1. Push code to GitHub
2. Go to [Vercel Dashboard](https://vercel.com/dashboard)
3. Click "New Project"
4. Select GitHub repo
5. Add environment variables:
   - `NEXT_PUBLIC_API_URL` → `https://fairgate-backend.run.app/api`
   - All Firebase configuration
6. Click Deploy

### Verify Frontend Deployment

```bash
# Test frontend is live
curl https://your-deployment.vercel.app

# Should return HTML content
```

## Step 2: Backend Deployment (Google Cloud Run)

### Prerequisites

```bash
# Install Google Cloud SDK
# https://cloud.google.com/sdk/docs/install

# Login
gcloud auth login

# Set project
gcloud config set project YOUR_PROJECT_ID
```

### Build and Deploy

```bash
# Option 1: Direct deployment (automatic container build)
gcloud run deploy fairgate-backend \
  --source . \
  --region us-central1 \
  --memory 512Mi \
  --cpu 1 \
  --timeout 3600 \
  --allow-unauthenticated \
  --set-env-vars \
    FIREBASE_PROJECT_ID=your-project-id,\
    FIREBASE_API_KEY=your-api-key,\
    GOOGLE_API_KEY=your-gemini-key

# Option 2: Using Docker
cd backend

# Build image
docker build -t us-central1-docker.pkg.dev/$PROJECT_ID/fairgate/backend:latest .

# Push to artifact registry
docker push us-central1-docker.pkg.dev/$PROJECT_ID/fairgate/backend:latest

# Deploy
gcloud run deploy fairgate-backend \
  --image us-central1-docker.pkg.dev/$PROJECT_ID/fairgate/backend:latest \
  --region us-central1 \
  --memory 512Mi \
  --allow-unauthenticated \
  --set-env-vars FIREBASE_PROJECT_ID=your-project-id
```

### Get Backend URL

```bash
# After deployment completes
gcloud run services list

# Output will show your service URL
# https://fairgate-backend-xxxxx.run.app
```

### Create Backend Dockerfile

```dockerfile
# backend/Dockerfile
FROM python:3.10-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Set environment
ENV PYTHONUNBUFFERED=1

# Run FastAPI
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8080"]
```

### Verify Backend Deployment

```bash
# Test API endpoint
curl https://fairgate-backend-xxxxx.run.app/docs

# Should show Swagger API documentation
```

## Step 3: Database Setup

### Firebase Firestore Security Rules

```javascript
// firestore.rules
rules_version = '2';

service cloud.firestore {
  match /databases/{database}/documents {
    
    // Decisions collection - read-only for API
    match /decisions/{document=**} {
      allow read: if request.auth != null || request.ip in [
        '0.0.0.0/0'  // Your Cloud Run IP range
      ];
      allow write: if false;  // API only
    }
    
    // Certificates collection
    match /certificates/{document=**} {
      allow read: if true;
      allow write: if request.auth != null && request.auth.token.admin == true;
    }
    
    // Audit logs collection
    match /audit_logs/{document=**} {
      allow read: if request.auth != null;
      allow write: if false;  // API only
    }
  }
}
```

### Deploy Rules

```bash
firebase deploy --only firestore:rules
```

## Step 4: Monitoring & Logging

### Enable Cloud Logging

```bash
# Logs are automatically sent to Cloud Logging
# View in Cloud Console: Cloud Run → fairgate-backend → Logs
```

### Setup Sentry for Error Tracking

```bash
# Install Sentry in backend
pip install sentry-sdk

# Install Sentry in frontend
pnpm add @sentry/nextjs
```

Add to backend/main.py:
```python
import sentry_sdk

sentry_sdk.init(
    dsn="https://your-sentry-dsn@sentry.io/project-id",
    traces_sample_rate=1.0,
    environment="production"
)
```

Add to app/layout.tsx:
```typescript
import * as Sentry from "@sentry/nextjs";

Sentry.init({
  dsn: process.env.NEXT_PUBLIC_SENTRY_DSN,
  environment: process.env.NODE_ENV,
  tracesSampleRate: 1.0,
});
```

### Setup Performance Monitoring

```bash
# Google Cloud Monitoring is built-in
# Enable in Cloud Console → Monitoring

# Create custom dashboards for:
# - API response times
# - Error rates
# - Decision evaluation performance
# - Bias detection accuracy
```

## Step 5: Domain Setup

### Add Custom Domain to Vercel

1. Go to Vercel Project Settings → Domains
2. Add your domain (e.g., fairgate.example.com)
3. Add DNS records shown in Vercel
4. Wait for DNS propagation (up to 48 hours)

### Configure Cloud Run Domain

```bash
# Verify domain ownership in Google Cloud Console
# Add domain mapping to Cloud Run service
gcloud run domain-mappings create \
  --service=fairgate-backend \
  --domain api.fairgate.example.com \
  --region=us-central1
```

## Step 6: SSL/TLS Certificates

### Vercel

- Automatic SSL with Let's Encrypt
- Renewed automatically

### Cloud Run

- Automatic SSL with Google-managed certificate
- No additional setup needed

### Custom Domain Certificate

```bash
# Using certbot with Cloud Run
certbot certonly \
  --dns-google \
  -d fairgate.example.com

# Or use managed certificate in Google Cloud
gcloud compute ssl-certificates create fairgate-cert \
  --certificate=path/to/cert.pem \
  --private-key=path/to/key.pem
```

## Step 7: Scaling Configuration

### Vercel Auto-scaling

- Automatic, no configuration needed
- Supports millions of requests per day

### Cloud Run Scaling

```bash
gcloud run services update fairgate-backend \
  --region us-central1 \
  --min-instances 1 \
  --max-instances 10 \
  --concurrency 50
```

## Step 8: Cost Optimization

### Vercel
- Free tier: 100 GB bandwidth/month
- Pro tier: $20/month
- Enterprise tier: Custom pricing

### Cloud Run
- Free tier: 2M requests/month
- Pay-as-you-go: ~$0.40 per million requests
- Storage: $0.05/GB/month

### Firebase
- Free tier: 1GB storage
- Pricing by read/write operations

### Cost Reduction Tips

```bash
# Reduce Cloud Run memory if not needed
gcloud run services update fairgate-backend \
  --memory 256Mi  # Down from 512Mi

# Set min instances to 0 for dev
gcloud run services update fairgate-backend \
  --min-instances 0

# Archive old audit logs to Cloud Storage
# Implement retention policy in Firestore
```

## Step 9: Backup & Disaster Recovery

### Firestore Backups

```bash
# Enable automatic backups
gcloud firestore databases update --backup-location us

# Manual backup
gcloud firestore databases backups create --database '(default)'
```

### Application Code Backups

```bash
# GitHub is your backup
# Ensure branch protection enabled
# Setup auto-backups to Cloud Storage
gsutil mb gs://fairgate-backups/
gcloud builds submit --config backup-config.yaml
```

## Step 10: Performance Optimization

### Frontend Optimization

```bash
# Build analysis
ANALYZE=true pnpm build

# Optimize images
npm install -D sharp
npx next-optimize-images

# Enable compression
# Add to next.config.js
compress: true
```

### Backend Optimization

```python
# Enable caching
from functools import lru_cache

@lru_cache(maxsize=1000)
def expensive_calculation(x):
    return x ** 2

# Use async for I/O operations
async def get_decisions():
    # Non-blocking database queries
    return await db.get_decisions()
```

## Monitoring Dashboard

Create a monitoring dashboard:

```bash
gcloud monitoring dashboards create --config-from-file=dashboard.json
```

Monitor these metrics:
- API response times (< 500ms target)
- Error rates (< 0.1% target)
- Decision evaluation throughput
- Bias detection accuracy
- Cost tracking

## Rollback Procedure

### If Something Goes Wrong

```bash
# Vercel rollback
vercel rollback

# Cloud Run rollback to previous revision
gcloud run deploy fairgate-backend \
  --region us-central1 \
  --revision=<previous-revision-id>
```

## Post-Deployment Checklist

After deployment:

- [ ] Frontend loads at custom domain
- [ ] Backend API responds on custom domain
- [ ] Decision stream shows real data
- [ ] Hiring demo evaluates candidates
- [ ] Audit logging works
- [ ] Certificates generate
- [ ] Firebase RLS protecting data
- [ ] SSL certificates valid
- [ ] Performance metrics good
- [ ] No errors in logs
- [ ] Monitoring alerts configured
- [ ] Backups running
- [ ] Team has access

## Monitoring Commands

```bash
# Check Cloud Run logs
gcloud run logs read fairgate-backend --region us-central1 --limit 50

# Check Cloud Run metrics
gcloud monitoring time-series list \
  --filter='metric.type="run.googleapis.com/request_count"'

# Check Firestore usage
gcloud firestore databases describe --database '(default)'
```

## Update Procedure

### Deploy New Version

```bash
# Frontend
git push origin main  # Vercel auto-deploys

# Backend
gcloud run deploy fairgate-backend \
  --source . \
  --region us-central1
```

### Zero-downtime Deployment

Cloud Run handles this automatically:
1. New revision deployed
2. Traffic gradually shifted
3. Old revision available for rollback

## Security Hardening

### Production Security Checklist

- [ ] Enable HTTPS for all endpoints
- [ ] Setup WAF (Web Application Firewall)
- [ ] Enable DDoS protection (Google Cloud Armor)
- [ ] Setup API rate limiting
- [ ] Enable audit logging
- [ ] Regular security scans
- [ ] Secrets in environment variables (not code)
- [ ] Database encryption at rest
- [ ] Network segmentation
- [ ] Access control reviewed

### Implement Rate Limiting

```bash
gcloud compute security-policies create fairgate-policy
gcloud compute security-policies rules create 100 \
  --security-policy=fairgate-policy \
  --action=rate-based-ban \
  --rate-limit-options=enforce-on-key=IP,rate-limit-threshold-count=1000,rate-limit-threshold-interval-sec=60,ban-duration-sec=600
```

## Disaster Recovery Plan

### Recovery Time Objectives (RTO)
- Frontend: < 1 hour (redeploy from GitHub)
- Backend: < 5 minutes (rollback or redeploy)
- Database: < 24 hours (restore from backup)

### Recovery Point Objectives (RPO)
- Code: Real-time (GitHub)
- Database: Hourly (Firestore backups)
- Configuration: Real-time (Environment variables in GCP)

## Success Metrics

### Performance
- Page load time: < 3 seconds
- API response time: < 500ms
- 99.9% uptime
- < 0.1% error rate

### Business
- Zero data loss incidents
- Complete audit trail
- Regulatory compliance
- User trust established

---

**Deployment complete! FairGate is now live.**
