"""
Driver Feedback Sentiment Analyzer
=================================
Beginner-friendly Streamlit app that classifies driver feedback into:
Positive, Neutral, or Negative using TextBlob polarity.
"""

import sys
import os
import re
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st
from textblob import TextBlob
import plotly.express as px

# ─── Page Config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Driver Feedback Sentiment Analyzer",
    page_icon="→",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─── Theme CSS — Professional Dark Dashboard ───────────────────────────────────
st.markdown("""
<style>
    /* ── Import Google Font ── */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    /* ── Root variables ── */
    :root {
        --bg-main: #0F172A;
        --bg-card: #111827;
        --bg-sidebar: #020617;
        --bg-header-dark: #1F2937;
        --text-primary: #F9FAFB;
        --text-secondary: #D1D5DB;
        --text-muted: #94A3B8;
        --accent-primary: #38BDF8;
        --positive: #22C55E;
        --neutral: #FACC15;
        --negative: #EF4444;
        --border-color: #334155;
        --shadow: 0 12px 28px rgba(0,0,0,0.35);
        --radius: 12px;
    }

    * { font-family: 'Inter', sans-serif !important; }

    /* ── Main app background ── */
    .stApp {
        background-color: var(--bg-main) !important;
    }

    .main .block-container {
        padding-top: 2rem;
        max-width: 1200px;
    }

    /* ── Sidebar ── */
    [data-testid="stSidebar"] {
        background: var(--bg-sidebar) !important;
        border-right: 1px solid var(--border-color);
    }
    [data-testid="stSidebar"] * {
        color: var(--text-secondary) !important;
    }
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] .stMarkdown h2 {
        color: var(--text-primary) !important;
        font-size: 1.1rem;
        letter-spacing: 1px;
    }
    [data-testid="stSidebar"] hr {
        border-color: var(--border-color) !important;
    }
    [data-testid="stSidebar"] a {
        color: var(--accent-primary) !important;
    }

    /* ── Headers ── */
    h1 {
        color: var(--text-primary) !important;
        font-weight: 800 !important;
        font-size: 1.8rem !important;
        -webkit-text-fill-color: var(--text-primary) !important;
        background: none !important;
    }
    h2 {
        color: var(--text-primary) !important;
        font-weight: 700 !important;
        font-size: 1.3rem !important;
    }
    h3 {
        color: var(--text-secondary) !important;
        font-weight: 500 !important;
        font-size: 1rem !important;
    }
    p, li, label, span {
        color: var(--text-secondary) !important;
    }

    /* ── Metric Cards ── */
    [data-testid="stMetric"] {
        background: var(--bg-card);
        border-radius: var(--radius);
        padding: 0.2rem;
        box-shadow: var(--shadow);
        border: 1px solid var(--border-color);
        overflow: hidden;
    }

    [data-testid="stMetricLabel"] {
        background: var(--bg-header-dark);
        color: #FFFFFF !important;
        padding: 8px 16px !important;
        font-size: 0.7rem !important;
        font-weight: 600 !important;
        text-transform: uppercase !important;
        letter-spacing: 1.5px !important;
        margin: 0 !important;
        display: block;
    }
    [data-testid="stMetricLabel"] > div {
        color: #FFFFFF !important;
    }
    [data-testid="stMetricLabel"] p {
        color: #FFFFFF !important;
    }

    [data-testid="stMetricValue"] {
        color: var(--text-primary) !important;
        font-size: 2rem !important;
        font-weight: 700 !important;
        padding: 12px 16px 4px 16px !important;
    }

    /* ── Generic Card Styling ── */
    .stPlotlyChart, .stDataFrame, [data-testid="stTextArea"] > div {
        background: var(--bg-card);
        border-radius: var(--radius);
        box-shadow: var(--shadow);
        border: 1px solid var(--border-color);
        padding: 10px;
    }

    /* ── Text Input ── */
    textarea {
        background: #0B1220 !important;
        color: var(--text-primary) !important;
        border: 1px solid var(--border-color) !important;
        border-radius: 10px !important;
        padding: 0.8rem !important;
        line-height: 1.6 !important;
        font-size: 0.98rem !important;
    }
    textarea::placeholder { color: var(--text-muted) !important; }

    /* ── Buttons ── */
    .stButton > button {
        background: var(--accent-primary) !important;
        color: #03111F !important;
        border: 1px solid transparent !important;
        border-radius: 10px !important;
        padding: 10px 24px !important;
        font-weight: 600 !important;
        transition: all 0.2s ease !important;
    }
    .stButton > button:hover {
        background: #7DD3FC !important;
        transform: translateY(-1px) !important;
        box-shadow: 0 8px 20px rgba(56,189,248,0.25) !important;
    }

    /* ── Dividers ── */
    hr {
        border-color: var(--border-color) !important;
        margin: 1.2rem 0 !important;
    }

    /* ── Success/Warning/Error ── */
    .stAlert {
        border-radius: var(--radius);
        border: 1px solid var(--border-color) !important;
    }
    [data-testid="stAlertContainer"] [data-baseweb="notification"] {
        background: var(--bg-card) !important;
    }

    /* ── Breadcrumb ── */
    .breadcrumb {
        color: var(--text-muted);
        font-size: 0.85rem;
        margin-bottom: 1.5rem;
    }
    .breadcrumb a {
        color: var(--accent-primary);
        text-decoration: none;
    }

    /* ── Section card ── */
    .section-card {
        background: var(--bg-card);
        border-radius: var(--radius);
        box-shadow: var(--shadow);
        border: 1px solid var(--border-color);
        padding: 24px;
        margin-bottom: 20px;
    }
    .section-card-header {
        background: var(--bg-header-dark);
        color: var(--text-primary);
        padding: 11px 16px;
        border-radius: var(--radius) var(--radius) 0 0;
        margin: -24px -24px 18px -24px;
        font-weight: 600;
        font-size: 0.85rem;
        text-transform: uppercase;
        letter-spacing: 1px;
    }

    /* ── Sentiment result badges ── */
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
</style>
""", unsafe_allow_html=True)


# ─── Sidebar ────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 💬 Sentiment Analyzer")
    st.markdown("---")
    st.markdown(
        """
        Paste a driver's feedback message and click **Analyze Sentiment**.

        **Classes**
        - Positive
        - Neutral
        - Negative
        """
    )
    st.markdown("---")
    st.caption("TextBlob-powered demo")


# ─── Helpers ────────────────────────────────────────────────────────────────────
def classify_sentiment(polarity: float) -> str:
    """
    Convert TextBlob polarity score into a beginner-friendly label.
    Polarity range is [-1.0, 1.0].
    """
    if polarity > 0.1:
        return "Positive"
    if polarity < -0.1:
        return "Negative"
    return "Neutral"


def sentence_distribution(text: str) -> dict[str, int]:
    """Build sentiment counts from sentence-level polarity."""
    sentences = [s.strip() for s in re.split(r"[.!?]+", text) if s.strip()]
    if not sentences:
        sentences = [text.strip()]

    counts = {"Positive": 0, "Neutral": 0, "Negative": 0}
    for sentence in sentences:
        label = classify_sentiment(float(TextBlob(sentence).sentiment.polarity))
        counts[label] += 1
    return counts


def top_words(text: str, top_n: int = 5) -> list[tuple[str, int]]:
    """Return top N common meaningful words from feedback."""
    stop_words = {
        "the", "a", "an", "and", "or", "is", "are", "was", "were", "to", "of", "for",
        "in", "on", "at", "this", "that", "it", "very", "with", "as", "but", "be",
        "driver", "ride"
    }
    words = re.findall(r"[a-zA-Z']+", text.lower())
    filtered = [w for w in words if len(w) > 2 and w not in stop_words]
    return Counter(filtered).most_common(top_n)


def extract_insights(text: str) -> tuple[str, str]:
    """Extract lightweight complaint/praise insights using keyword matching."""
    complaint_keywords = ["late", "rude", "dirty", "slow", "rash", "unsafe", "delay", "bad", "poor"]
    praise_keywords = ["polite", "friendly", "clean", "smooth", "safe", "professional", "helpful", "good", "great"]

    lowered = text.lower()
    complaints = [k for k in complaint_keywords if k in lowered]
    praises = [k for k in praise_keywords if k in lowered]

    most_common_complaint = complaints[0].title() if complaints else "No clear complaint"
    most_praised_trait = praises[0].title() if praises else "No clear praised trait"
    return most_common_complaint, most_praised_trait


# ─── Main Content ───────────────────────────────────────────────────────────────
st.markdown('<p class="breadcrumb">🏠 <a href="#">HOME</a> &gt; SENTIMENT ANALYZER</p>', unsafe_allow_html=True)
st.markdown("# Driver Feedback Sentiment Analyzer")
st.markdown("Analyze written driver feedback and get a simple sentiment result.")
st.markdown("---")

st.markdown(
    """
    <div class="section-card">
        <div class="section-card-header">ENTER FEEDBACK</div>
    </div>
    """,
    unsafe_allow_html=True
)

# Text input only (no numerical fields)
feedback_text = st.text_area(
    "Driver feedback text",
    placeholder="Example: The driver was polite, on time, and drove very smoothly.",
    height=150,
)

analyze_clicked = st.button("Analyze Sentiment")

if analyze_clicked:
    if not feedback_text.strip():
        st.warning("Please enter feedback text before analyzing.")
    else:
        # Use TextBlob to get polarity score in the range [-1, 1]
        blob = TextBlob(feedback_text)
        sentiment_score = float(blob.sentiment.polarity)
        sentiment_label = classify_sentiment(sentiment_score)

        # Display simple results for beginners
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Sentiment Label", sentiment_label)
        with col2:
            st.metric("Sentiment Score", f"{sentiment_score:.3f}")

        badge_map = {
            "Positive": "sentiment-positive",
            "Neutral": "sentiment-neutral",
            "Negative": "sentiment-negative",
        }
        badge_class = badge_map.get(sentiment_label, "sentiment-neutral")
        st.markdown(
            f'<div class="sentiment-badge {badge_class}">Detected Sentiment: {sentiment_label}</div>',
            unsafe_allow_html=True,
        )

        if sentiment_label == "Positive":
            st.success("The feedback is mostly positive.")
        elif sentiment_label == "Negative":
            st.error("The feedback is mostly negative.")
        else:
            st.info("The feedback appears neutral.")

        st.markdown("---")
        st.markdown("## Insights & Visualizations")

        # Build lightweight analytics from the same feedback text.
        dist = sentence_distribution(feedback_text)
        freq = top_words(feedback_text, top_n=5)
        common_complaint, praised_trait = extract_insights(feedback_text)

        col_a, col_b = st.columns(2, gap="large")

        with col_a:
            st.markdown("### Sentiment Distribution")
            chart_data = {
                "Sentiment": list(dist.keys()),
                "Count": list(dist.values()),
            }
            fig = px.bar(
                chart_data,
                x="Sentiment",
                y="Count",
                color="Sentiment",
                color_discrete_map={
                    "Positive": "#22C55E",
                    "Neutral": "#FACC15",
                    "Negative": "#EF4444",
                },
            )
            fig.update_layout(
                showlegend=False,
                plot_bgcolor="#111827",
                paper_bgcolor="#111827",
                font=dict(color="#F9FAFB"),
                xaxis=dict(gridcolor="#334155"),
                yaxis=dict(gridcolor="#334155", dtick=1),
                margin=dict(l=20, r=10, t=20, b=20),
                height=280,
            )
            st.plotly_chart(fig, use_container_width=True)

        with col_b:
            st.markdown("### Top 5 Words")
            if freq:
                for word, count in freq:
                    st.markdown(f"- **{word}**: {count}")
            else:
                st.caption("Not enough text to extract frequent words.")

            st.markdown("### Key Insights")
            st.markdown(f"- **Most common complaint:** {common_complaint}")
            st.markdown(f"- **Most praised trait:** {praised_trait}")

st.markdown("---")
st.caption("Score guide: closer to 1.0 is more positive, closer to -1.0 is more negative.")
