"""
Project Overview Page
=====================
Presentation-friendly overview for the Driver Feedback Sentiment Analyzer.
"""

from pathlib import Path

import streamlit as st

st.set_page_config(page_title="Project Overview", page_icon="→", layout="wide")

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
        --text-muted: #94A3B8;
        --accent: #38BDF8;
        --border: #334155;
        --radius: 12px;
        --shadow: 0 12px 28px rgba(0,0,0,0.35);
    }

    * { font-family: 'Inter', sans-serif !important; }
    .stApp { background: var(--bg-main) !important; }
    .main .block-container { max-width: 1200px; padding-top: 2rem; }

    [data-testid="stSidebar"] {
        background: var(--bg-sidebar) !important;
        border-right: 1px solid var(--border);
    }
    [data-testid="stSidebar"] * { color: var(--text-secondary) !important; }

    h1, h2, h3 {
        color: var(--text-primary) !important;
        -webkit-text-fill-color: var(--text-primary) !important;
    }
    p, li, span {
        color: var(--text-secondary) !important;
        line-height: 1.7 !important;
    }
    hr { border-color: var(--border) !important; margin: 1.2rem 0 !important; }

    .section-card {
        background: var(--bg-card);
        border: 1px solid var(--border);
        border-radius: var(--radius);
        padding: 1rem 1.2rem;
        box-shadow: var(--shadow);
        margin-bottom: 1rem;
    }
</style>
""",
    unsafe_allow_html=True,
)


def get_readme_content() -> tuple[bool, str]:
    """Return whether README exists and its content/fallback markdown."""
    project_root = Path(__file__).resolve().parents[2]
    readme_path = project_root / "README.md"

    if readme_path.exists():
        return True, readme_path.read_text(encoding="utf-8")

    fallback = """
### 🎯 Project Objective
- Analyze driver feedback text using NLP-based sentiment analysis.
- Classify each feedback item as **Positive**, **Neutral**, or **Negative**.
- Provide quick insights that help teams monitor service quality.

### ✨ Features
- Real-time sentiment classification for single feedback text
- CSV-based bulk analysis of feedback
- Sentiment label + sentiment score output
- Visual summaries for presentation/demo use

### ⚙️ How It Works
1. **Input**: Driver feedback text (manual input or CSV upload)
2. **Sentiment Analysis**: TextBlob computes polarity score (`-1` to `1`)
3. **Output**: Sentiment class + score with simple insights
"""
    return False, fallback


# ─── Header ─────────────────────────────────────────────────────────────────────
st.markdown("# 📘 Project Overview")
st.markdown("### **Driver Feedback Sentiment Analyzer**")
st.markdown(
    """
This project analyzes written driver feedback using sentiment analysis (**NLP**).
It classifies feedback into **Positive**, **Neutral**, or **Negative** and helps generate
useful insights for monitoring service quality and user experience.
"""
)

st.markdown("<br>", unsafe_allow_html=True)

# ─── Summary & Tech Stack ───────────────────────────────────────────────────────
left_col, right_col = st.columns([1.6, 1], gap="large")

with left_col:
    st.markdown("## 🧾 Project Description")
    st.markdown(
        """
- Built as a clean, presentation-ready Streamlit dashboard
- Focuses on understanding tone in driver feedback quickly
- Designed to be beginner-friendly and easy to extend
"""
    )

with right_col:
    st.markdown("## 🛠️ Tech Stack")
    st.markdown(
        """
- **Python**
- **Streamlit**
- **TextBlob** (sentiment analysis)
- **Pandas**
- **Plotly / Matplotlib** (visualization)
"""
    )

st.markdown("<br>", unsafe_allow_html=True)

# ─── README Section ─────────────────────────────────────────────────────────────
has_readme, readme_markdown = get_readme_content()
st.markdown("## 📄 README Content")

if has_readme:
    st.info("Loaded content from `README.md`.")
else:
    st.warning("`README.md` not found. Showing formatted project summary instead.")

with st.container():
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.markdown(readme_markdown)
    st.markdown("</div>", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ─── Workflow Section ───────────────────────────────────────────────────────────
st.markdown("## 🔄 How It Works")
c1, c2, c3 = st.columns(3, gap="large")

with c1:
    st.markdown(
        """
### 1) Input
- Driver feedback text
- Manual entry or CSV upload
"""
    )
with c2:
    st.markdown(
        """
### 2) Analyze
- TextBlob computes polarity score
- Threshold rules map score to class
"""
    )
with c3:
    st.markdown(
        """
### 3) Output
- Sentiment label
- Sentiment score
- Dashboard insights for demo/presentation
"""
    )
