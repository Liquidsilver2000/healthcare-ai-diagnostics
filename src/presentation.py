import pandas as pd
import plotly.express as px
import streamlit as st

TITLE = "Healthcare AI Diagnostics"
SERIES = "Statistical diagnostics"
QUESTION = "How does the meaning of a positive call change when the condition is rarer?"
ACTION = "Compare 5% and 20% assumed prevalence at the same probability threshold."
SUMMARY = "Use fictional measurements to study classification, calibration and predictive values. All scenarios are educational population arithmetic."
DATA = "5,000 unitless measurement vectors at default scale. A and D share variation. An abstract condition is sampled from a logistic probability with Bernoulli noise. No missing values are simulated."
PREP = "Stratified splitting assigns 60% to training, 20% to sigmoid calibration and 20% to final reporting. Only A–F enter the training-only standardizer and classifier."
METHOD = "Fit logistic regression, calibrate decision scores on separate observations, then freeze the test probabilities. Compare with the constant training prevalence estimate. Changing the decision threshold or assumed prevalence reuses these scores."
INSIGHT = "When the condition is uncommon, false positives can outnumber true positives even at the same sensitivity and specificity."
LIMIT = "Rates assume stable class-conditional measurements as prevalence changes. Empty denominators are undefined (NaN). The artificial condition has no clinical interpretation."
FUTURE = "Compare reliability across additional simulated measurement shifts."
DECISION = "Assumed prevalence"
OPTIONS = ["5% assumed", "20% assumed"]
SETTING = "Decision threshold (%)"
RANGE = [5, 95, 40, 5]
SELECT = "cohort"
FILTER = "Measurement A subgroup"
DIGITS = 1


def preview(prepared):
    return prepared


def explore(raw: pd.DataFrame):
    st.plotly_chart(
        px.histogram(
            raw,
            x="D",
            color=raw.condition.astype(str),
            title="Measurement D by simulated condition",
        )
    )


def interpret(result: dict) -> str:
    scores = result["comparison"]
    return f"The selected scenario gives {scores.iloc[0, 2]:.1f}% positive predictive value at {scores.iloc[0, 0]:.1f}% sensitivity. Expected true positives per 1,000: {result['expected'][1, 1]:.1f}."
