# 💬 Driver Feedback Sentiment Analyzer

A beginner-friendly Streamlit app that analyzes written driver feedback and classifies it as **Positive**, **Neutral**, or **Negative** using **TextBlob**.

![Python](https://img.shields.io/badge/Python-3.9+-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red?logo=streamlit)
![TextBlob](https://img.shields.io/badge/TextBlob-Sentiment-orange)

---

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Architecture](#architecture)
- [Quick Start](#quick-start)
- [Project Structure](#project-structure)
- [Dashboard Pages](#dashboard-pages)
- [Testing](#testing)
- [Tech Stack](#tech-stack)

---

## 🎯 Overview

This project focuses on sentiment analysis for ride feedback text.  
It is designed to be simple to read, run, and extend for beginners.

Core behavior:
- Take feedback text input
- Compute TextBlob polarity score (`-1.0` to `1.0`)
- Convert score into:
  - **Positive** (`> 0.1`)
  - **Neutral** (`-0.1` to `0.1`)
  - **Negative** (`< -0.1`)

---

## ✨ Features

- **Single-feedback analysis** in the main app
- **Live sentiment page** for quick text testing
- **CSV feedback explorer** for bulk sentiment analysis
- **Sentiment insights page** explaining scores and thresholds
- **Download analyzed CSV** with sentiment label + score
- **Clean Streamlit UI** with beginner-friendly flow

---

## 🏗️ Architecture

```text
Feedback Text / CSV
        ↓
TextBlob Sentiment (Polarity)
        ↓
Label Mapping (Positive / Neutral / Negative)
        ↓
Streamlit UI (App + Explorer + Insights + Live)
```

---

## 🚀 Quick Start

### Option 1: One-Click (Windows)

```bash
run.bat
```

### Option 2: Manual Setup

```bash
# 1. Create virtual environment
python -m venv venv
venv\Scripts\activate     # Windows
# source venv/bin/activate  # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt

# 3. Launch Streamlit app
streamlit run dashboard/app.py
```

The app opens at **http://localhost:8501**

---

## 📁 Project Structure

```text
driving behaviour/
├── dashboard/
│   ├── app.py                    # Main sentiment analyzer (single text)
│   └── pages/
│       ├── 1_Data_Explorer.py    # CSV feedback sentiment explorer
│       ├── 2_Model_Insights.py   # Sentiment scoring explanation
│       └── 3_Live_Predictions.py # Live single-text sentiment page
├── src/                          # Legacy modules from earlier version
├── tests/
├── requirements.txt
├── run.bat
└── README.md
```

---

## 📊 Dashboard Pages

1. **💬 Main App (`dashboard/app.py`)**  
   Enter driver feedback text and view sentiment label + score.

2. **🔍 Data Explorer**  
   Upload a CSV containing a `feedback` column and analyze sentiment in bulk.

3. **🧠 Sentiment Insights**  
   Understand polarity thresholds with sample examples.

4. **🎯 Live Predictions**  
   Quickly test one feedback message at a time.

---

## 🧪 Testing

```bash
# Run all tests
pytest tests/ -v
```

> Note: Some existing tests may belong to the previous driving-behavior ML pipeline.

---

## 🛠️ Tech Stack

- Python 3.9+
- Streamlit
- TextBlob
- pandas
- Plotly
- pytest

---

## 📄 License

This project is for educational and demonstration purposes.
