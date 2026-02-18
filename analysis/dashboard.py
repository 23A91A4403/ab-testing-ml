import streamlit as st
import json
import os

st.set_page_config(layout="wide")

st.title("A/B Testing Dashboard for ML Models")

results_path = "analysis/results.json"

if os.path.exists(results_path):
    with open(results_path, "r") as f:
        results = json.load(f)

    st.header("Model Performance")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Model A")
        st.metric("Mean Prediction", f"{results['model_A']['mean_prediction']:.4f}")
        st.metric("Mean Latency (ms)", f"{results['model_A']['mean_latency']:.2f}")
        st.caption(f"Requests: {results['model_A']['N']}")

    with col2:
        st.subheader("Model B")
        st.metric("Mean Prediction", f"{results['model_B']['mean_prediction']:.4f}")
        st.metric("Mean Latency (ms)", f"{results['model_B']['mean_latency']:.2f}")
        st.caption(f"Requests: {results['model_B']['N']}")

    st.header("Statistical Significance")

    p_value = results["p_value_latency"]
    if p_value is not None:
        st.write(f"P-value: {p_value:.4f}")
        if p_value < 0.05:
            st.success("Significant difference detected.")
        else:
            st.info("No significant difference detected.")
else:
    st.warning("Results not found. Run analysis first.")
