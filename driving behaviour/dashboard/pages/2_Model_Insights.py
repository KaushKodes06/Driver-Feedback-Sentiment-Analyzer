"""
Sentiment Insights
==================
Simple educational page explaining TextBlob polarity and thresholds.
"""

import streamlit as st
import pandas as pd
from textblob import TextBlob

st.set_page_config(page_title="Sentiment Insights", page_icon="→", layout="wide")

st.markdown(
    """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
    :root {
        --bg-main: #0F172A;
        --bg-card: #111827;
        --bg-sidebar: #020617;
        --text-primary: #F9FAFB;
        --text-secondary: #D1D5DB;
        --accent: #38BDF8;
        --positive: #22C55E;
        --neutral: #FACC15;
        --negative: #EF4444;
        --border: #334155;
        --radius: 12px;
        --shadow: 0 12px 28px rgba(0,0,0,0.35);
    }
    * { font-family: 'Inter', sans-serif !important; }
    .stApp { background: var(--bg-main) !important; }
    .main .block-container { max-width: 1200px; padding-top: 2rem; }
    [data-testid="stSidebar"] { background: var(--bg-sidebar) !important; border-right: 1px solid var(--border); }
    [data-testid="stSidebar"] * { color: var(--text-secondary) !important; }
    h1, h2, h3 { color: var(--text-primary) !important; -webkit-text-fill-color: var(--text-primary) !important; }
    p, li, span { color: var(--text-secondary) !important; }
    .stDataFrame, [data-testid="stAlertContainer"] [data-baseweb="notification"] {
        background: var(--bg-card) !important;
        border: 1px solid var(--border) !important;
        border-radius: var(--radius) !important;
        box-shadow: var(--shadow);
    }
    hr { border-color: var(--border) !important; }
</style>
""",
    unsafe_allow_html=True,
)


def classify_sentiment(polarity: float) -> str:
    """Map polarity value to Positive / Neutral / Negative."""
    if polarity > 0.1:
        return "Positive"
    if polarity < -0.1:
        return "Negative"
    return "Neutral"


st.title("🧠 Sentiment Insights")
st.write("This app uses TextBlob polarity to estimate sentiment from feedback text.")

st.markdown("### How scoring works")
st.markdown(
    """
- Polarity range is from `-1.0` to `1.0`
- `> 0.1` is **Positive**
- `< -0.1` is **Negative**
- Between `-0.1` and `0.1` is **Neutral**
"""
)

st.markdown("### Try sample feedback")
examples = [
    "Great ride, very smooth and professional.",
    "It was okay, nothing special.",
    "Terrible experience, very rude behavior.",
]

rows = []
for text in examples:
    score = float(TextBlob(text).sentiment.polarity)
    rows.append(
        {
            "feedback": text,
            "sentiment_label": classify_sentiment(score),
            "sentiment_score": round(score, 3),
        }
    )

st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)

st.markdown("### Tips")
st.info(
    "TextBlob is quick and simple for demos. For production projects, consider training your own sentiment model on domain-specific feedback."
)
