import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="Shui · Data Portfolio",
    page_icon="📊",
    layout="wide",
)


def main() -> None:
    # ---- SIDEBAR ----
    with st.sidebar:
        st.image(
            "https://avatars.githubusercontent.com/u/000000?v=4",
            caption="Shui · Data Professional",
        )
        st.markdown("### 👋 Hi, I’m **Shui**")
        st.markdown(
            "- Focus: **Data Analytics / BI / ML**  \n"
            "- Skills: **SQL · Python · Pandas · Streamlit**  \n"
            "- This app: A quick **project portfolio** for interviews"
        )
        st.markdown("---")
        st.markdown("Use the navigation in the left sidebar (`Pages`) to browse projects.")

    # ---- HEADER ----
    st.title("📊 Shui’s Data Portfolio")
    st.markdown(
        "Welcome! This is a lightweight **Streamlit** portfolio showcasing how I think "
        "about data problems end‑to‑end: from **business questions**, to **data design**, "
        "to **analysis & modeling**, and finally **communication**."
    )

    # ---- ABOUT ME SECTION ----
    col1, col2 = st.columns([1.2, 1])
    with col1:
        st.subheader("About Me")
        st.markdown(
            """
I enjoy turning messy business processes into **clean datasets, clear metrics, and simple dashboards**.

**What I’m good at:**
- Framing ambiguous problems into **answerable questions**
- Writing **clean, production‑ready SQL & Python**
- Designing **simple but insightful dashboards**
- Communicating results to **non‑technical stakeholders**

**What this portfolio shows:**
- `Project Orders` – Cohort / retention & basic business funnel on order data  
- `Project Anomaly` – Detecting abnormal patterns in metrics over time  
- `Project AI` – Using LLMs / ML to add intelligence on top of data
"""
        )
    with col2:
        st.subheader("Quick Info")
        st.markdown(
            """
- Location: _Your City_  
- Role: _Data Analyst / Data Scientist_  
- Open to: **Full‑time / Contract / Remote**
"""
        )

    # ---- HOW TO USE ----
    st.markdown("---")
    st.subheader("How to Navigate This Portfolio")
    st.markdown(
        """
1. Use the **left sidebar** → `Pages` to switch between projects.  
2. Each project page contains:
   - **Context** – business problem and success metric  
   - **Data** – sample schema & data assumptions  
   - **Analysis / Model** – how I approach the solution  
   - **Takeaways** – what I’d highlight in interviews  
3. The `data/` & `utils/` folders contain **reusable, production‑style code**.
"""
    )

    st.info(
        "Tip for interviewers: You can read the project narratives on each page "
        "without running any heavy computation. The code is intentionally simple "
        "to keep the focus on **thinking and communication**."
    )


if __name__ == "__main__":
    main()

