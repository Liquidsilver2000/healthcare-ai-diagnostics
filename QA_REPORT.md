# Healthcare AI Diagnostics · quality review

**READY FOR OWNER REVIEW** · 2026-12-21 · Windows x64, CPython 3.11.16. Independent source copy, one freshly installed project environment and a fresh notebook kernel. No Git revision was created. Linux execution was outside the observed environment.

| Check | Expected | Observed | Status | Evidence |
|---|---|---|---|---|
| installation | Install from pinned development requirements | pip install -r requirements-dev.txt | PASS | requirements-dev.txt |
| dependencies | Compatible installation | python -m pip check | PASS | No broken requirements found |
| syntax | Compilable Python | python -m compileall -q app.py src data tests | PASS | Source tree |
| pytest | Project-specific assertions pass | 5 passed in 2.66s | PASS | tests/ |
| ruff | Clean static checks | python -m ruff check . | PASS | Source and notebook |
| notebook | Generation through guided evaluation executes | Fresh kernel executed exploratory_analysis.ipynb | PASS | notebooks/verify.py |
| results | Fixed-sample comparison | Seed 42, scale 1; current and guided settings below | PASS | src/model.py |
| launch | Local service responds | http://127.0.0.1:8516 | PASS | Streamlit health endpoint |
| desktop | 1440 × 900 workflow and modal | All stages; Escape, focus return, close control and page width | PASS | assets/screenshots/dashboard-desktop.png |
| mobile | 390 × 844 workflow and modal | All stages; Escape, focus return, close control and page width | PASS | assets/screenshots/dashboard-mobile.png |
| server_log | No uncaught application error | Inspected server output | PASS | Isolated launch |

## Numerical audit

In the hand-counted example, 2 TP and 1 FP give 66.67% PPV. At 5% prevalence, 80% sensitivity and 90% specificity imply 40 TP and 95 FP per 1,000. For the 1,000 test rows the observed operating rates imply 18.45% PPV at 5% assumed prevalence.

```text
5000 generated rows
5% assumed
The selected scenario gives 18.4% positive predictive value at 61.6% sensitivity. Expected true positives per 1,000: 30.8.
                     Sensitivity (%)  Specificity (%)  PPV (%)
Calibrated logistic          61.5658          85.6745  18.4467
Training prevalence           0.0000         100.0000      NaN
20% assumed
The selected scenario gives 51.8% positive predictive value at 61.6% sensitivity. Expected true positives per 1,000: 123.1.
                     Sensitivity (%)  Specificity (%)  PPV (%)
Calibrated logistic          61.5658          85.6745  51.7936
Training prevalence           0.0000         100.0000      NaN
```

## Interaction and repository review

AppTest changes the seed, decision and detail selection, visits every stage, then verifies the restored default KPIs. Export tests compare selected keys and values after a CSV round trip and parse the JSON settings. Browser checks use reduced motion and verify page width at each stage. The source copy runs without neighboring projects, credentials or downloaded runtime data. Local documentation and screenshot links are relative.

## Findings

No blocking failure remains in the executed checks.

The earlier cross-project placeholder tests and results are superseded. Remaining modeling limits: Rates assume stable class-conditional measurements as prevalence changes. Empty denominators are undefined (NaN). The artificial condition has no clinical interpretation.

## Browser downloads and boundaries

Chromium changed the decision to **20% assumed** and selected **A < 0**. The downloaded JSON reproduced the three displayed metrics (61.6, 85.7, 51.8). All 527 downloaded CSV rows matched a fresh calculation, including column values, ordering and IDs. Reset restored the original three values and the All selection.

Scale 0.5 with seed 0 generated 2,500 records. Scale 2 with seed 99999 generated 10,000. The most stressful decision option ran at both ends of the numerical control. The output contained 500 and 2,000 detail rows respectively.

## Reproduction

Windows 11 build 26300, AMD64. Run these commands from this project’s root using its installed environment. The clean-source audit used the same interpreter against a temporary copy.

```powershell
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m ruff check .
.\.venv\Scripts\python.exe notebooks/verify.py
.\.venv\Scripts\python.exe -m streamlit run app.py --server.address 127.0.0.1 --server.port 8516
```

All relative Markdown file links and the three PNG dimensions were verified. The application disables Streamlit usage telemetry in its local config. Desktop and mobile denote Chromium viewport sizes. Native mobile devices, screen readers and Linux were outside the test matrix.
