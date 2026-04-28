# FairGate Testing Guide

Complete testing procedures for all components of the FairGate platform.

## Quick Start Testing

### 1. Frontend Component Testing

```bash
# Install testing dependencies
pnpm add -D @testing-library/react @testing-library/jest-dom vitest

# Run component tests
pnpm test

# Run with coverage
pnpm test -- --coverage
```

### 2. Backend API Testing

```bash
# Install test dependencies
pip install pytest pytest-asyncio httpx

# Run backend tests
pytest backend/ -v

# Run with coverage
pytest backend/ --cov=.
```

## Manual Testing Procedures

### Test 1: Decision Feed Component
**Purpose**: Verify real-time decision streaming works

**Steps**:
1. Start backend: `cd backend && python -m uvicorn main:app --reload`
2. Start frontend: `pnpm dev`
3. Navigate to Dashboard tab
4. Observe decision stream

**Expected Results**:
- [ ] Decisions load from API
- [ ] Each card shows decision score
- [ ] Bias status indicator is visible
- [ ] Cards are expandable
- [ ] Details show fairness metrics

**Pass Criteria**: All items checked

---

### Test 2: Bias Heatmap Visualization
**Purpose**: Verify bias metrics display correctly

**Steps**:
1. On Dashboard tab, look at Bias Heatmap on the right
2. Observe color-coded bars for each attribute
3. Check overall fairness score

**Expected Results**:
- [ ] Heatmap loads without errors
- [ ] Each attribute has a color bar
- [ ] Overall fairness percentage is displayed
- [ ] Bias score shows percentage
- [ ] Colors match intensity (red = high bias)

**Pass Criteria**: All items checked

---

### Test 3: Hiring Demo Scenario
**Purpose**: Verify demo hiring AI and fairness analysis

**Steps**:
1. Navigate to "Hiring Demo" tab
2. Click on first candidate (Sarah Johnson)
3. Wait for evaluation to complete
4. Enable "FairGate" toggle
5. Observe results

**Expected Results**:
- [ ] Candidate loads with profile information
- [ ] Hiring score is generated (0-100%)
- [ ] Bias detection status appears (Bias/Fair)
- [ ] FairGate toggle is available
- [ ] Fairness metrics display when enabled
- [ ] Comparison shows original vs adjusted score

**Pass Criteria**: All items checked

---

### Test 4: Audit Dashboard and Export
**Purpose**: Verify audit logging and export functionality

**Steps**:
1. Navigate to "Audit Trail" tab
2. Observe audit log entries
3. Try each filter button (All, Bias Events, Interventions)
4. Click "Export CSV" button
5. Check downloaded file

**Expected Results**:
- [ ] Audit logs load and display
- [ ] Each filter shows correct results
- [ ] CSV file downloads successfully
- [ ] CSV contains header row
- [ ] CSV has proper formatting
- [ ] Timestamps are included

**Pass Criteria**: All items checked

---

### Test 5: Certificate Viewer
**Purpose**: Verify fairness certificates display and expand

**Steps**:
1. Navigate to Dashboard tab
2. Scroll to find Certificate Viewer
3. Click on a certificate entry
4. Observe expanded details
5. Click again to collapse

**Expected Results**:
- [ ] Certificates load from API
- [ ] Organization name is visible
- [ ] Fairness score displays prominently
- [ ] Clicking expands to show metrics
- [ ] Clicking again collapses entry
- [ ] Valid dates are shown
- [ ] Model name is displayed

**Pass Criteria**: All items checked

---

### Test 6: API Endpoints
**Purpose**: Verify all backend API endpoints work correctly

**Steps**:
1. Open http://localhost:8000/docs
2. Test each endpoint through Swagger UI

**Endpoints to Test**:

```
GET /api/decisions?page=1
Expected: { decisions: [...], total: N }

GET /api/bias/metrics
Expected: { overall_bias_score: N, attribute_bias: {...} }

GET /api/certificates
Expected: { certificates: [...] }

GET /api/audit/log?limit=50
Expected: { logs: [...] }

GET /api/demo/hiring
Expected: { candidates: [...] }

POST /api/evaluate
Body: { experience_years: 5, gpa: 3.8, gender: "Female", age: 28, ... }
Expected: { decision: N, bias_detected: bool, bias_score: N, ... }

POST /api/demo/hiring/evaluate
(Same as evaluate)
```

**Pass Criteria**: All endpoints return correct status codes and data

---

### Test 7: Glassmorphism UI Rendering
**Purpose**: Verify UI components render with proper glassmorphic effects

**Steps**:
1. Open application in browser
2. Inspect elements for glass class
3. Check CSS applied correctly
4. Test hover effects

**Expected Results**:
- [ ] Glass panels have semi-transparent background
- [ ] Backdrop blur is applied
- [ ] Border is visible but subtle
- [ ] Hover increases opacity
- [ ] Hover increases shadow
- [ ] Responsive on mobile (no glass-morphism)

**Pass Criteria**: All items checked

---

### Test 8: Responsive Design
**Purpose**: Verify layout works on all screen sizes

**Test Breakpoints**:
- Mobile: 375px (iPhone SE)
- Tablet: 768px (iPad)
- Desktop: 1440px (MacBook)

**Steps**:
1. Open browser DevTools (F12)
2. Toggle Device Toolbar
3. Test each breakpoint
4. Verify navigation works
5. Check component layout

**Expected Results**:
- [ ] Mobile: Single column, full width components
- [ ] Tablet: 2-column layout where appropriate
- [ ] Desktop: Full 3-column layout
- [ ] All text readable at any size
- [ ] No horizontal scrolling
- [ ] Touch targets adequate on mobile

**Pass Criteria**: All items checked

---

### Test 9: Error Handling
**Purpose**: Verify graceful error handling

**Steps**:
1. Stop backend server
2. Try to refresh decisions in Decision Feed
3. Observe error state

**Expected Results**:
- [ ] No JavaScript console errors
- [ ] User-friendly error message shown
- [ ] Retry button is available (implicit via refresh)
- [ ] No broken layout
- [ ] Other components still work

**Pass Criteria**: At least 3 items checked

---

### Test 10: Performance
**Purpose**: Verify application loads and responds quickly

**Steps**:
1. Open DevTools → Network tab
2. Refresh page
3. Observe load metrics
4. Check initial load time
5. Evaluate API response times

**Expected Results**:
- [ ] Page loads in under 3 seconds
- [ ] Initial HTML loads quickly
- [ ] API responses under 500ms
- [ ] Largest Contentful Paint (LCP) < 2.5s
- [ ] Cumulative Layout Shift (CLS) < 0.1
- [ ] First Input Delay (FID) < 100ms

**Pass Criteria**: At least 5 items checked

---

## Integration Testing

### Full User Flow Test
**Scenario**: Complete decision analysis workflow

```
1. User arrives at dashboard
   ✓ Sees decision stream with current decisions
   ✓ Can see bias heatmap

2. User switches to Hiring Demo
   ✓ Candidate list loads
   ✓ Can select any candidate

3. User evaluates candidate
   ✓ Hiring score appears
   ✓ Bias status is shown
   ✓ Can enable FairGate toggle

4. User examines results
   ✓ Sees fairness metrics
   ✓ Understands counterfactual analysis

5. User checks Audit Trail
   ✓ Sees decision logged
   ✓ Can search and filter
   ✓ Can export as CSV

6. User reviews Certificates
   ✓ Sees compliance certificate
   ✓ Can view all metrics
```

**Pass Criteria**: All steps complete successfully

---

## Regression Testing Checklist

After any code changes, verify:

- [ ] Dashboard loads without errors
- [ ] API endpoints still return correct data
- [ ] Hiring demo still evaluates candidates
- [ ] Bias detection still works
- [ ] Audit log still records events
- [ ] Export still generates valid CSV
- [ ] All styling intact
- [ ] No new console errors
- [ ] Performance unchanged
- [ ] Mobile responsive still works

---

## Backend Testing Examples

### Test Fairness Engine

```python
# backend/test_fairness.py
from fairness_engine import CounterfactualFairnessEngine

def test_bias_detection():
    engine = CounterfactualFairnessEngine()
    
    decision = {
        "experience": 5,
        "gpa": 3.8,
        "gender": "Female",
        "age": 28
    }
    
    result = engine.analyze(decision)
    
    assert "bias_detected" in result
    assert "bias_score" in result
    assert "fairness_metrics" in result
    assert 0 <= result["bias_score"] <= 1

def test_counterfactual_generation():
    engine = CounterfactualFairnessEngine()
    
    decision = {
        "experience": 5,
        "gpa": 3.8,
        "gender": "Female",
        "age": 28
    }
    
    counterfactuals = engine.generate_counterfactuals(decision)
    
    assert len(counterfactuals) > 0
    for cf in counterfactuals:
        # Gender should be different
        assert cf["gender"] != decision["gender"]
        # Other attributes should be same
        assert cf["experience"] == decision["experience"]
```

### Test API Endpoints

```python
# backend/test_api.py
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_get_decisions():
    response = client.get("/api/decisions?page=1")
    assert response.status_code == 200
    data = response.json()
    assert "decisions" in data
    assert "total" in data

def test_evaluate_decision():
    response = client.post("/api/evaluate", json={
        "experience_years": 5,
        "gpa": 3.8,
        "gender": "Female",
        "age": 28
    })
    assert response.status_code == 200
    data = response.json()
    assert "decision" in data
    assert "bias_detected" in data
    assert "fairness_metrics" in data
```

---

## Performance Testing

### Load Testing with Apache Bench

```bash
# Test 100 requests with 10 concurrent
ab -n 100 -c 10 http://localhost:8000/api/decisions

# Test 1000 requests to evaluate endpoint
ab -n 1000 -c 50 -p data.json -T application/json http://localhost:8000/api/evaluate
```

### Frontend Performance with Lighthouse

```bash
# Install lighthouse
npm install -g lighthouse

# Test production build
npm run build
npm start

# Run lighthouse
lighthouse http://localhost:3000

# Check scores:
# - Performance > 90
# - Accessibility > 90
# - Best Practices > 90
# - SEO > 90
```

---

## Continuous Integration Testing

Add to GitHub Actions (.github/workflows/test.yml):

```yaml
name: Test

on: [push, pull_request]

jobs:
  frontend:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - uses: actions/setup-node@v2
        with:
          node-version: '18'
      - run: pnpm install
      - run: pnpm test
      - run: pnpm build

  backend:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - uses: actions/setup-python@v2
        with:
          python-version: '3.10'
      - run: pip install -r backend/requirements.txt
      - run: cd backend && pytest -v
```

---

## Testing Checklist for Deployment

Before deploying to production:

- [ ] All manual tests pass
- [ ] All API tests pass
- [ ] All component tests pass
- [ ] Performance meets requirements
- [ ] Mobile responsive tested
- [ ] Error handling verified
- [ ] Security review completed
- [ ] Documentation updated
- [ ] Changelog written
- [ ] No breaking changes

---

**Ready to ship when all items are checked!**
