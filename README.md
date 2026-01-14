# Shui's Data Portfolio

A lightweight, interview‑friendly **Streamlit** app showcasing how I approach data problems end‑to‑end: from raw events and orders tables to metrics, analytics, anomaly detection, and AI‑assisted narratives.

## Structure

- `app.py`: Home page / About Me, with links to all projects
- `pages/1_Project_Orders.py`: E‑commerce orders analytics (growth, cohorts, retention)
- `pages/2_Project_Anomaly.py`: Simple anomaly detection on metrics over time
- `pages/3_Project_AI.py`: How I would layer LLMs on top of analytics
- `utils/data_loader.py`: Reusable data loading logic
- `data/orders_sample.csv`: Small demo dataset for local runs

## How to Run Locally

```bash
# 1. (Optional but recommended) create a virtualenv
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Launch the Streamlit app
streamlit run app.py
```

Streamlit will open the app in your browser. Use the **sidebar navigation** to switch between projects.

## Notes for Interviewers

- The code is intentionally simple and readable, closer to **teaching / communication** code than heavy production code.
- Real‑world versions of these projects would live on top of a **data warehouse / lakehouse** and be orchestrated with tools like **Airflow / dbt**.
- I’m happy to walk through how I would scale each example, add tests, or connect it to your stack.
