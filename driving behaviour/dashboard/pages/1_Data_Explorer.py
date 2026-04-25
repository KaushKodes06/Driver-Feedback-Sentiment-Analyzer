"""
Data Explorer (Sentiment)
=========================
Beginner-friendly page to inspect feedback text with TextBlob sentiment.
"""

import streamlit as st
import pandas as pd
import plotly.express as px
from textblob import TextBlob

st.set_page_config(page_title="Feedback Explorer", page_icon="→", layout="wide")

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
    [data-testid="stSidebar"] h2 { color: var(--text-primary) !important; }
    h1, h2, h3 { color: var(--text-primary) !important; -webkit-text-fill-color: var(--text-primary) !important; }
    p, label, span, li { color: var(--text-secondary) !important; }
    [data-testid="stMetric"], .stDataFrame, .stPlotlyChart {
        background: var(--bg-card) !important;
        border: 1px solid var(--border) !important;
        border-radius: var(--radius) !important;
        box-shadow: var(--shadow);
    }
    [data-testid="stMetricLabel"] { color: var(--text-muted) !important; }
    [data-testid="stMetricValue"] { color: var(--text-primary) !important; }
    [data-testid="stFileUploader"] section, [data-testid="stCodeBlock"] {
        background: var(--bg-card) !important;
        border: 1px solid var(--border) !important;
        border-radius: var(--radius) !important;
    }
    .stDownloadButton > button, .stButton > button {
        background: var(--accent) !important;
        color: #03111F !important;
        border-radius: 10px !important;
        border: none !important;
        font-weight: 600 !important;
    }
    hr { border-color: var(--border) !important; margin: 1.2rem 0 !important; }
</style>
""",
    unsafe_allow_html=True,
)


def classify_sentiment(polarity: float) -> str:
    """Map TextBlob polarity score to a simple label."""
    if polarity > 0.1:
        return "Positive"
    if polarity < -0.1:
        return "Negative"
    return "Neutral"


def analyze_text(text: str) -> tuple[str, float]:
    """Return (label, score) for one feedback sentence."""
    score = float(TextBlob(text).sentiment.polarity)
    return classify_sentiment(score), score


st.title("🔍 Feedback Explorer")
st.write("Upload a CSV with a feedback column to analyze sentiment in bulk.")

st.markdown("### Expected format")
st.code("feedback\nThe driver was very polite.\nRide was okay, nothing special.", language="text")

uploaded = st.file_uploader("Upload CSV file", type=["csv"])

if uploaded:
    df = pd.read_csv(uploaded)

    if "feedback" not in df.columns:
        st.error("CSV must contain a column named 'feedback'.")
        st.stop()

    # Keep only non-empty text rows to avoid confusing beginners.
    work = df.copy()
    work["feedback"] = work["feedback"].fillna("").astype(str)
    work = work[work["feedback"].str.strip() != ""].copy()

    if work.empty:
        st.warning("No non-empty feedback rows found.")
        st.stop()

    # Sentiment analysis for each row.
    labels = []
    scores = []
    for txt in work["feedback"]:
        label, score = analyze_text(txt)
        labels.append(label)
        scores.append(score)

    work["sentiment_label"] = labels
    work["sentiment_score"] = scores

    st.subheader("Overview")
    c1, c2, c3 = st.columns(3)
    c1.metric("Rows analyzed", len(work))
    c2.metric("Average score", f"{work['sentiment_score'].mean():.3f}")
    c3.metric("Most common label", work["sentiment_label"].mode().iloc[0])

    st.subheader("Sentiment distribution")
    counts = work["sentiment_label"].value_counts().reset_index()
    counts.columns = ["sentiment_label", "count"]
    fig = px.bar(
        counts,
        x="sentiment_label",
        y="count",
        color="sentiment_label",
        color_discrete_map={"Positive": "#22C55E", "Neutral": "#FACC15", "Negative": "#EF4444"},
    )
    fig.update_layout(
        showlegend=False,
        plot_bgcolor="#111827",
        paper_bgcolor="#111827",
        font=dict(color="#F9FAFB"),
        xaxis=dict(gridcolor="#334155"),
        yaxis=dict(gridcolor="#334155"),
    )
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Analyzed feedback")
    st.dataframe(work[["feedback", "sentiment_label", "sentiment_score"]], use_container_width=True)

    st.download_button(
        "Download analyzed CSV",
        data=work.to_csv(index=False),
        file_name="feedback_with_sentiment.csv",
        mime="text/csv",
    )
else:
    st.info("Upload a CSV to begin.")
