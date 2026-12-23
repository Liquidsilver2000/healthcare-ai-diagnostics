# Healthcare AI Diagnostics

How does the meaning of a positive call change when the condition is rarer? Compare 5% and 20% assumed prevalence at the same probability threshold.

**Author** Sital Nayee · Constellations of Intelligence · Synthetic demonstration

## Executive summary

Use fictional measurements to study classification, calibration and predictive values. All scenarios are educational population arithmetic. When the condition is uncommon, false positives can outnumber true positives even at the same sensitivity and specificity.

## Data and analytical workflow

5,000 unitless measurement vectors at default scale. A and D share variation. An abstract condition is sampled from a logistic probability with Bernoulli noise. No missing values are simulated.

Stratified splitting assigns 60% to training, 20% to sigmoid calibration and 20% to final reporting. Only A–F enter the training-only standardizer and classifier. Fit logistic regression, calibrate decision scores on separate observations, then freeze the test probabilities. Compare with the constant training prevalence estimate. Changing the decision threshold or assumed prevalence reuses these scores.

```mermaid
flowchart LR
  A[Synthetic inputs] --> B[Preparation] --> C[Model and baseline] --> D[Evaluation] --> E[Scenario comparison]
```

Use Scenario controls to set the seed, scale and decision. Workflow opens nine analysis stages. The detail selector filters the plots and exported CSV. JSON records the run settings. View Case Study explains the current result.

## Installation and launch

Use Python 3.11 from the repository root. Dependencies are pinned in the requirements files.

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements-dev.txt
.\.venv\Scripts\python -m streamlit run app.py --server.port 8516
```

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m streamlit run app.py --server.port 8516
```

## Testing

Activate the environment (PowerShell: `.\.venv\Scripts\Activate.ps1`) and run from this directory. The notebook also supports a kernel started in `notebooks/`.

```sh
python -m pip check
python -m pytest -q
python -m ruff check .
python notebooks/verify.py
```

## Architecture

Streamlit serves the dashboard from `app.py` using the local `.streamlit/` theme. NumPy and pandas power `data/` and `src/`. Plotly draws interactive views. scikit-learn trains and calibrates the classifier. `tests/` exercises algorithms and UI behavior. `notebooks/` reproduces the analysis. `assets/screenshots/` contains browser evidence when captured.

## Limitations and future work

Rates assume stable class-conditional measurements as prevalence changes. Empty denominators are undefined (NaN). The artificial condition has no clinical interpretation. Compare reliability across additional simulated measurement shifts.

[Methodology](docs/methodology.md) · [Field dictionary](docs/data_dictionary.md) · [Validation report](QA_REPORT.md)

## Reproduced findings

Python 3.11, seed 42, scale 1, default decision threshold (%).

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

![Dashboard at desktop width](assets/screenshots/dashboard-desktop.png)

[Mobile dashboard](assets/screenshots/dashboard-mobile.png) · [Guided comparison](assets/screenshots/guided-comparison.png)
