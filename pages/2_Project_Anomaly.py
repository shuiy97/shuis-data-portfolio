import streamlit as st
import pandas as pd
import numpy as np

from utils.data_loader import load_orders_data


st.set_page_config(page_title="Project Anomaly · Shui Portfolio", page_icon="📉", layout="wide")


def simulate_metric_series(df: pd.DataFrame) -> pd.DataFrame:
    daily = (
        df.set_index("order_date")
        .groupby(pd.Grouper(freq="D"))
        .agg(revenue=("amount", "sum"))
        .reset_index()
        .rename(columns={"order_date": "date"})
    )

    # Add some synthetic noise & anomalies for demo
    rng = np.random.default_rng(42)
    daily["baseline"] = daily["revenue"].rolling(7, min_periods=1).mean()
    daily["noise"] = rng.normal(0, daily["baseline"].std() * 0.15, len(daily))
    daily["metric"] = (daily["baseline"] + daily["noise"]).clip(lower=0)

    # Inject some obvious anomalies
    if len(daily) > 30:
        idxs = rng.choice(len(daily), size=min(5, len(daily)), replace=False)
        daily.loc[idxs[: len(idxs) // 2], "metric"] *= 0.3  # dips
        daily.loc[idxs[len(idxs) // 2 :], "metric"] *= 2.5  # spikes

    return daily[["date", "metric"]]


def detect_anomalies(series: pd.Series, window: int = 14, z_thresh: float = 2.5) -> pd.DataFrame:
    ma = series.rolling(window, min_periods=3).mean()
    std = series.rolling(window, min_periods=3).std().replace(0, np.nan)
    z = (series - ma) / std
    return pd.DataFrame(
        {
            "value": series,
            "rolling_mean": ma,
            "rolling_std": std,
            "z_score": z,
            "is_anomaly": z.abs() >= z_thresh,
        }
    )


def main():
    st.title("📉 Project Anomaly – Metric Monitoring & Alerting")
    st.markdown(
        """
Metrics rarely stay flat. The real goal is to **separate noise from true incidents**.

This page demonstrates a lightweight way to:
- Turn raw orders into a **daily business metric**
- Run a simple **rolling‑window anomaly detection**
- Show **which days** deserve a closer look
"""
    )

    df_orders = load_orders_data()
    metric_df = simulate_metric_series(df_orders)

    st.subheader("1. Metric over Time")
    st.line_chart(metric_df.set_index("date")["metric"], height=260)

    st.subheader("2. Simple Rolling Z‑Score Detector")
    col1, col2 = st.columns(2)
    with col1:
        window = st.slider("Rolling window (days)", min_value=7, max_value=30, value=14, step=1)
    with col2:
        z_thresh = st.slider("Z‑score threshold", min_value=1.5, max_value=4.0, value=2.5, step=0.1)

    det = detect_anomalies(metric_df["metric"], window=window, z_thresh=z_thresh)
    result = pd.concat([metric_df.set_index("date"), det], axis=1).reset_index()

    st.markdown("**Flagged anomalies (high absolute z‑score):**")
    anomalies = result[result["is_anomaly"]].copy()
    if anomalies.empty:
        st.success("No anomalies detected with the current parameters.")
    else:
        st.dataframe(
            anomalies[["date", "value", "z_score"]]
            .rename(columns={"value": "metric_value"})
            .sort_values("date"),
            use_container_width=True,
        )

    st.markdown("---")
    st.subheader("How I’d Productionize This")
    st.markdown(
        """
- Run this logic daily in **Airflow / dbt** and write flags to a table  
- Trigger alerts only when anomalies persist or impact **key segments**  
- Iterate on the algorithm: use **seasonal decomposition, Prophet, or ML‑based detectors** for more complex patterns
"""
    )


if __name__ == "__main__":
    main()

