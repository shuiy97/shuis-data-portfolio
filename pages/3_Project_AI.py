import streamlit as st
import textwrap

from utils.data_loader import load_orders_data


st.set_page_config(page_title="Project AI · Shui Portfolio", page_icon="🤖", layout="wide")


def fake_llm_summary(prompt: str) -> str:
    """Placeholder for an LLM call – here we just return a deterministic summary."""
    base = (
        "This is where an LLM would generate a tailored explanation or insight.\n\n"
        "Given the current portfolio demo, I would:\n"
        "- Summarize the key business problem\n"
        "- Translate technical metrics into plain language\n"
        "- Suggest follow‑up questions or next experiments\n"
    )
    prompt_excerpt = textwrap.shorten(prompt, width=160, placeholder="...")
    return base + f"\nPrompt excerpt: _{prompt_excerpt}_"


def main():
    st.title("🤖 Project AI – LLMs on Top of Analytics")
    st.markdown(
        """
LLMs are not a replacement for analytics, but a **layer on top**:
- They help **explain** metrics in plain language  
- They let stakeholders **query data with natural language**  
- They can draft **summaries, ticket descriptions, experiment ideas**, etc.
"""
    )

    df = load_orders_data()

    st.subheader("1. Context: Explaining the Orders Dashboard with AI")
    st.markdown(
        """
Imagine a PM opens the `Project Orders` dashboard and types:
> “Explain what happened to our revenue in the last 30 days and whether I should worry.”

I’d combine:
- Our **metrics logic** (SQL / Python)  
- A **prompt template** that adds business context  
- An **LLM** call that turns numbers into a narrative
"""
    )

    st.subheader("2. Prompt Playground (Mocked LLM Call)")
    default_prompt = (
        "You are a senior data analyst. Using the revenue and retention trends from the "
        "`Project Orders` page, write a short explanation for a product manager about "
        "how the business is doing and what they should focus on next."
    )
    user_prompt = st.text_area("Prompt to the AI assistant", value=default_prompt, height=140)

    if st.button("Generate (mocked) AI summary"):
        summary = fake_llm_summary(user_prompt)
        st.markdown("#### AI‑style Summary (Demo)")
        st.info(summary)

    st.markdown("---")
    st.subheader("How I’d Build This for Real")
    st.markdown(
        """
- Use a **feature store / analytics DB** (BigQuery, Snowflake, etc.) as the single source of truth  
- Define **guard‑railed prompt templates** with clear structure and instructions  
- Call an LLM (e.g., OpenAI / local model) through a **backend service**, not directly from the frontend  
- Log **prompts + outputs** for QA and continuous improvement  

The key is to keep **data logic** (metrics, filters, cohorts) in code / SQL, and let the LLM focus on
**language and reasoning**, not raw computation.
"""
    )


if __name__ == "__main__":
    main()

