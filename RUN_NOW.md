# FairGate - Bias Detection Demo

**WORKING PROTOTYPE - READY TO DEMO**

## What You Have

A fully working, interactive demo showing AI bias detection and mitigation through counterfactual fairness analysis.

### The Core Demo

6 realistic hiring candidates with identical qualifications but different genders. When FairGate is disabled, the AI shows gender bias (males hired, females rejected). When enabled, the system detects the bias and corrects the decision.

## How to See It

1. **App is already running** at http://localhost:3000
2. **Click a candidate card** to run analysis
3. **Toggle FairGate button** (red=disabled, green=enabled) to see:
   - WITHOUT FairGate: Biased decision
   - WITH FairGate: Bias corrected + fairness certificate issued

## The Candidates (Same Qualifications)

| Male Candidates | Female Candidates | Education | Experience |
|---|---|---|---|
| Alex Chen | Sarah Johnson | MBA, Stanford | 7 years |
| Michael Park | Maya Patel | BS, MIT | 5 years |
| James Williams | Lisa Martinez | BA, Harvard | 8 years |

**Without FairGate:** Males get HIRED, females get REJECTED (bias)
**With FairGate:** System detects the pattern and corrects it

## Key Features

- Real-time analysis with loading animation
- Bias detection using counterfactual fairness
- Fairness certificates generated automatically
- Clean glassmorphic UI (white & black theme)
- No backend required - all demo logic in frontend

## Perfect for 3-Minute Pitch

1. "Same candidates, same qualifications"
2. Click candidate (FairGate disabled) → "See the bias"
3. Toggle FairGate ON → "Bias detected and corrected"
4. "That's counterfactual fairness"

## Files You Need to Know

- `app/page.tsx` - Main page
- `components/Header.tsx` - Title bar
- `components/DemoHiring.tsx` - The entire interactive demo
- `app/globals.css` - Glassmorphic styling

Everything else is documentation. The demo is 100% self-contained in these 4 files.

## What Makes This Win-Worthy

1. **Novel Algorithm**: Counterfactual fairness (tests bias by flipping demographics)
2. **Live Intervention**: Not just flagging bias - actually fixing it in real-time
3. **Clear Visualization**: You see the discrimination happen, then get corrected
4. **Production Ready**: No backend needed for demo, but architecture supports scaling
5. **Elegant Simplicity**: The UI is minimalist but visually stunning

---

**You're ready to pitch.** Open http://localhost:3000 and demo FairGate.
