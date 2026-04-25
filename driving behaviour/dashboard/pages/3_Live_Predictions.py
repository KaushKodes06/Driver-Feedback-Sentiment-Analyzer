"""
Live Predictions (Sentiment)
============================
Single-text sentiment analyzer page for driver feedback.
"""

import streamlit as st
from textblob import TextBlob

st.set_page_config(page_title="Live Sentiment", page_icon="→", layout="wide")

st.markdown(
    """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
    :root {
        --bg-main: #0F172A;
        --bg-card: #111827;
        --bg-sidebar: #020617;
        --bg-header: #1F2937;
        --text-primary: #F9FAFB;
        --text-secondary: #D1D5DB;
        --text-muted: #94A3B8;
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
    p, label, span { color: var(--text-secondary) !important; }
    [data-testid="stTextArea"] > div, [data-testid="stMetric"] {
        background: var(--bg-card) !important;
        border: 1px solid var(--border) !important;
        border-radius: var(--radius) !important;
        box-shadow: var(--shadow);
    }
    textarea {
        background: #0B1220 !important;
        color: var(--text-primary) !important;
        border: 1px solid var(--border) !important;
        border-radius: 10px !important;
        line-height: 1.6 !important;
    }
    textarea::placeholder { color: var(--text-muted) !important; }
    .stButton > button {
        background: var(--accent) !important;
        color: #03111F !important;
        border: none !important;
        border-radius: 10px !important;
        font-weight: 600 !important;
    }
    .sentiment-badge {
        border-radius: 10px;
        padding: 14px 16px;
        font-weight: 700;
        border: 1px solid;
        margin-top: 12px;
        display: inline-block;
    }
    .sentiment-positive {
        color: var(--positive) !important;
        background: rgba(34, 197, 94, 0.10);
        border-color: rgba(34, 197, 94, 0.35);
    }
    .sentiment-neutral {
        color: var(--neutral) !important;
        background: rgba(250, 204, 21, 0.10);
        border-color: rgba(250, 204, 21, 0.35);
    }
    .sentiment-negative {
        color: var(--negative) !important;
        background: rgba(239, 68, 68, 0.10);
        border-color: rgba(239, 68, 68, 0.35);
    }
    hr { border-color: var(--border) !important; margin: 1.2rem 0 !important; }
</style>
""",
    unsafe_allow_html=True,
)


def classify_sentiment(polarity: float) -> str:
    """Convert TextBlob polarity into a simple sentiment class."""
    if polarity > 0.1:
        return "Positive"
    if polarity < -0.1:
        return "Negative"
    return "Neutral"


st.title("🎯 Live Sentiment Analyzer")
st.write("Enter one feedback message and get the sentiment label and score.")

feedback_text = st.text_area(
    "Driver feedback",
    placeholder="Example: Driver was friendly and arrived on time.",
    height=150,
)

if st.button("Analyze"):
    if not feedback_text.strip():
        st.warning("Please enter feedback text first.")
    else:
        polarity = float(TextBlob(feedback_text).sentiment.polarity)
        label = classify_sentiment(polarity)

        c1, c2 = st.columns(2)
        c1.metric("Sentiment Label", label)
        c2.metric("Sentiment Score", f"{polarity:.3f}")

        badge_map = {
            "Positive": "sentiment-positive",
            "Neutral": "sentiment-neutral",
            "Negative": "sentiment-negative",
        }
        badge_class = badge_map.get(label, "sentiment-neutral")
        st.markdown(
            f'<div class="sentiment-badge {badge_class}">Detected Sentiment: {label}</div>',
            unsafe_allow_html=True,
        )

        if label == "Positive":
            st.success("This feedback is mostly positive.")
        elif label == "Negative":
            st.error("This feedback is mostly negative.")
        else:
            st.info("This feedback appears neutral.")
