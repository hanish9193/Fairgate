# FairGate - START HERE

## YOU HAVE 30 SECONDS TO SEE THE DEMO

### Step 1: Run the App
```bash
pnpm dev
```

### Step 2: Open Browser
Go to: **http://localhost:3000**

### Step 3: See the Bias
- FairGate is DISABLED (red button)
- Click any candidate
- Notice: Male candidates = HIRED, Female candidates = REJECTED
- **Same qualifications. Different outcomes.**

### Step 4: Toggle FairGate ON
- Click the red "FairGate DISABLED" button
- It turns green
- Click the same candidate again
- Watch: Counterfactual analysis runs → Bias detected → Decision adjusted
- **Now they get a fair evaluation.**

---

## YOU HAVE 3 MINUTES FOR THE JUDGE DEMO

### Read This
→ **DEMO_SCRIPT.md** (has every word you need to say)

### Follow This Timeline
- **0:00-0:45**: Show the discrimination (pause and let it sink in)
- **0:45-1:45**: Toggle FairGate ON, show bias detection
- **1:45-2:30**: Show scale (multiple candidates, patterns)
- **2:30-3:00**: Pitch the vision

### Practice This
1. Read the script out loud (5 times)
2. Time yourself with a stopwatch (aim for 2:50-3:00)
3. Record yourself and watch (check for pacing and clarity)
4. Practice the pause at 0:45 (judges need to feel the discrimination)

---

## YOU HAVE UNLIMITED TIME TO UNDERSTAND IT

### The Innovation
**Counterfactual Fairness** — Mathematical proof that an AI discriminates.

How it works:
1. Original input → AI output captured
2. Flip sensitive attributes (gender, age, race)
3. Send to AI again → counterfactual output
4. Compare: if different, bias detected ✓

### Why This Matters
- Other tools detect bias AFTER harm (too late)
- FairGate **intercepts and blocks** bias in real-time
- Generates compliance certificates
- Works with ANY AI (black-box access only)

### Why You'll Win
- **Clear problem**: Documented gender bias in hiring AI
- **Novel solution**: Counterfactual fairness (mathematical proof)
- **Live demo**: Working code showing detection + correction
- **Elegant presentation**: 3 minutes, maximum impact

---

## FILE STRUCTURE

```
/vercel/share/v0-project/
├── app/page.tsx                 ← Main page (entry point)
├── components/
│   ├── DemoHiring.tsx          ← The full demo (THIS IS THE STAR)
│   └── Header.tsx              ← Clean header
├── DEMO_SCRIPT.md              ← YOUR SCRIPT (read this)
├── HACKATHON_READY.md          ← Full checklist
├── START_HERE.md               ← This file
└── backend/                    ← Production FastAPI server (optional)
    ├── main.py
    ├── fairness_engine.py
    └── firebase_service.py
```

---

## THREE WAYS TO USE THIS

### OPTION 1: Judge Demo (3 minutes)
1. `pnpm dev`
2. Open http://localhost:3000
3. Follow DEMO_SCRIPT.md word-for-word
4. **Win.**

### OPTION 2: Interactive Walkthrough (10 minutes)
1. Run the app
2. Click through candidates
3. Toggle FairGate ON/OFF
4. Show judges how it works hands-on

### OPTION 3: Deep Dive (30+ minutes)
1. Show the demo
2. Walk through how counterfactual fairness works mathematically
3. Show backend code (fairness_engine.py)
4. Discuss deployment (Cloud Run, Firebase)
5. Answer questions

---

## KEY PHRASES (MEMORIZE THESE)

Repeat these three times during your demo:

1. **"Same candidate. Same qualifications. Different outcomes."**
   - Shows the problem clearly
   - After showing Sarah REJECTED and Alex HIRED

2. **"Counterfactual fairness proves the bias."**
   - Explains the novel solution
   - After showing the analysis panel

3. **"Any AI. Any decision. Zero discrimination."**
   - The pitch
   - At the end (2:30-3:00)

---

## PRACTICE CHECKLIST

- [ ] Read DEMO_SCRIPT.md completely
- [ ] Run `pnpm dev` and open the app
- [ ] Click through a few candidates
- [ ] Practice the demo out loud (3 times minimum)
- [ ] Time yourself (aim for 2:50-3:00)
- [ ] Practice the pause at 0:45 (2-3 seconds of silence)
- [ ] Record yourself and watch
- [ ] Ask a friend to listen and give feedback
- [ ] You're ready to present

---

## IF YOU ONLY READ ONE DOCUMENT

Read **DEMO_SCRIPT.md**. It has every word. Every pause. Every gesture. Follow it exactly.

---

## IF SOMETHING BREAKS

The demo is self-contained on the frontend. No backend server needed.

If the candidates don't load:
- Refresh the browser
- Check browser console (F12) for errors
- The data is hardcoded in DemoHiring.tsx

If the FairGate toggle doesn't work:
- Check that JavaScript is enabled
- Try a different browser (Chrome works great)
- Refresh and try again

---

## FINAL WORDS

You're not presenting a tool. You're showing judges that bias in AI is solvable.

The demo proves it.

3 minutes. 6 candidates. 1 toggle. That's all it takes to show that counterfactual fairness works.

**Go win this.** 🚀

