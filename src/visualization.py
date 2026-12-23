import numpy as np
import pandas as pd
import streamlit as st
import plotly.express as px
from sklearn.metrics import precision_recall_curve, roc_curve
from src.evaluation import counts, rates, ratio


def charts(result: dict, view: pd.DataFrame, stage: str):
    cm = counts(view.condition, view.predicted)
    st.plotly_chart(
        px.histogram(
            view,
            x="probability",
            color=view.condition.astype(str),
            nbins=36,
            barmode="overlay",
            labels={"color": "Condition"},
            title="Calibrated probability on held-out records",
        )
    )
    st.plotly_chart(
        px.imshow(
            cm,
            text_auto=True,
            x=["Negative call", "Positive call"],
            y=["Condition absent", "Condition present"],
            color_continuous_scale="Teal",
            title="Observed test counts · selected cohort",
        )
    )
    st.dataframe(
        pd.DataFrame(cm, index=["Absent", "Present"], columns=["Negative call", "Positive call"])
    )
    if stage == "Evaluation" and view.condition.nunique() == 2:
        fpr, tpr, _ = roc_curve(view.condition, view.probability)
        precision, recall, _ = precision_recall_curve(view.condition, view.probability)
        st.plotly_chart(
            px.line(
                x=fpr,
                y=tpr,
                labels={"x": "False-positive rate", "y": "Sensitivity"},
                title="ROC · selected cohort",
            )
        )
        st.plotly_chart(
            px.line(
                x=recall,
                y=precision,
                labels={"x": "Recall", "y": "Precision"},
                title="Precision–recall · selected cohort",
            )
        )

        def operating_point(threshold):
            matrix = counts(view.condition, view.probability >= threshold)
            tn, _, fn, _ = matrix.ravel()
            return {**rates(matrix), "NPV (%)": 100 * ratio(tn, tn + fn)}

        sweep = pd.DataFrame(
            [operating_point(t) for t in np.linspace(0, 1, 51)],
            index=np.linspace(0, 1, 51),
        )
        st.plotly_chart(
            px.line(
                sweep,
                title="Rates by decision threshold",
                labels={"index": "Threshold", "value": "Percent"},
            )
        )
    if stage == "Simulation":
        st.write(
            "Expected counts per 1,000 at the selected prevalence · entire test cohort operating rates"
        )
        st.dataframe(
            pd.DataFrame(
                result["expected"],
                index=["Absent", "Present"],
                columns=["Negative call", "Positive call"],
            )
        )
