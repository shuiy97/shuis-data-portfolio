import streamlit as st
import pandas as pd

from utils.data_loader import load_orders_data


st.set_page_config(page_title="Project Orders · Shui Portfolio", page_icon="📦", layout="wide")


def show_intro():
    st.title("📦 Project Orders – E‑commerce Order Analytics")
    st.markdown(
        """
In this project, I treat a simple **orders table** as the core of many business questions:

- How fast are we **growing**?
- Who are our **best customers**?
- What does **retention** look like?
- Where in the **funnel** are we leaking?

Below is a minimal but realistic example of how I’d analyze an orders dataset in a real‑world setting.
"""
    )


def show_data_overview(df: pd.DataFrame):
    st.subheader("1. Quick Data Overview")
    st.markdown(
        f"Sample size: **{len(df):,} orders**  ·  "
        f"Date range: **{df['order_date'].min().date()} → {df['order_date'].max().date()}**  ·  "
        f"Unique customers: **{df['customer_id'].nunique():,}**"
    )

    with st.expander("Peek at raw data"):
        st.dataframe(df.head(20), use_container_width=True, hide_index=True)

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total GMV", f"${df['amount'].sum():,.0f}")
    with col2:
        st.metric("Avg Order Value", f"${df['amount'].mean():.2f}")
    with col3:
        st.metric("Orders per Customer (avg)", f"{df.groupby('customer_id')['order_id'].nunique().mean():.2f}")


def show_growth(df: pd.DataFrame):
    st.subheader("2. Revenue & Orders Over Time")
    freq = st.selectbox("Aggregation level", ["D - Daily", "W - Weekly", "M - Monthly"], index=2)
    rule = {"D - Daily": "D", "W - Weekly": "W", "M - Monthly": "MS"}[freq]

    ts = (
        df.set_index("order_date")
        .groupby(pd.Grouper(freq=rule))
        .agg(orders=("order_id", "nunique"), revenue=("amount", "sum"))
        .reset_index()
    )

    col1, col2 = st.columns(2)
    with col1:
        st.line_chart(ts.set_index("order_date")["orders"], height=260)
        st.caption("Orders over time")
    with col2:
        st.line_chart(ts.set_index("order_date")["revenue"], height=260)
        st.caption("Revenue over time")

    st.markdown(
        """
**What I look for:**
- Is growth **steady, spiky, or flat**?
- Are there **seasonal patterns** (e.g., weekends, campaigns)?
- Do **orders and revenue** move together, or is AOV changing?
"""
    )


def show_retention(df: pd.DataFrame):
    st.subheader("3. Simple Cohort‑Style Retention View")

    df["order_month"] = df["order_date"].dt.to_period("M").dt.to_timestamp()
    first_order = df.groupby("customer_id")["order_month"].min().rename("cohort_month")
    df = df.join(first_order, on="customer_id")

    pivot = (
        df.assign(month_offset=lambda x: ((x["order_month"].dt.year - x["cohort_month"].dt.year) * 12)
                  + (x["order_month"].dt.month - x["cohort_month"].dt.month))
        .query("month_offset >= 0")
        .groupby(["cohort_month", "month_offset"])["customer_id"]
        .nunique()
        .reset_index()
    )

    cohort_sizes = pivot.query("month_offset == 0")[["cohort_month", "customer_id"]].rename(
        columns={"customer_id": "cohort_size"}
    )
    retention = pivot.merge(cohort_sizes, on="cohort_month")
    retention["retention_rate"] = retention["customer_id"] / retention["cohort_size"]

    heatmap_data = retention.pivot(
        index="cohort_month", columns="month_offset", values="retention_rate"
    ).sort_index(ascending=True)

    st.dataframe(
        heatmap_data.style.format("{:.0%}").background_gradient(cmap="Blues"),
        use_container_width=True,
    )

    st.markdown(
        """
Even a simple cohort table already answers:
- How many users reorder after **1, 2, 3 months**?
- Are newer cohorts **healthier** than older ones?
- Where should we invest (e.g., **activation vs. reactivation**)?
"""
    )


def main():
    show_intro()
    df = load_orders_data()

    tab_overview, tab_growth, tab_retention = st.tabs(
        ["🔍 Overview", "📈 Growth", "♻️ Retention"]
    )

    with tab_overview:
        show_data_overview(df)
    with tab_growth:
        show_growth(df)
    with tab_retention:
        show_retention(df)


if __name__ == "__main__":
    main()

