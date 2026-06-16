<div align="center">

# V-NEST: Stock Sentiment & Econometric Dashboard

**The Relationship Between News Sentiment and Stock Price Manipulation: Evidence from the FLC Group using PhoBERT and Econometric Models**

[![Python](https://img.shields.io/badge/Python-3.13-blue?style=flat-square&logo=python)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.37-FF4B4B?style=flat-square&logo=streamlit)](https://streamlit.io)
[![PhoBERT](https://img.shields.io/badge/PhoBERT-NLP-00D4AA?style=flat-square&logo=huggingface)](https://huggingface.co/VinAI/PhoBERT)
[![Gemini](https://img.shields.io/badge/Gemini-AI-4285F4?style=flat-square&logo=google)](https://ai.google.dev)
[![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)
[![IEEE](https://img.shields.io/badge/IEEE-Published-00629B?style=flat-square&logo=ieee)](https://doi.org/10.1109/DEFI67526.2025.11551622)

</div>

---

## Publication

This research has been published in the proceedings of:

> **Conference:** 2025 Conference on Digital Economy and Fintech Innovation (DEFI)
> **Location:** Danang, Vietnam
> **Date:** 19–21 December 2025
> **Publisher:** IEEE
> **DOI:** [10.1109/DEFI67526.2025.11551622](https://doi.org/10.1109/DEFI67526.2025.11551622)
> **Date Added to IEEE Xplore:** 09 June 2026
>
> **Paper:** https://ieeexplore.ieee.org/document/11551622

---

## Abstract

In emerging markets such as Vietnam, where retail investors dominate and regulatory enforcement remains limited, financial news plays a pivotal role in shaping stock price dynamics. This study examines the relationship between financial news sentiment and stock price manipulation using the case of the FLC Group. PhoBERT, a pre-trained Vietnamese large language model, is employed to classify financial news into positive, neutral, and negative categories. The resulting daily sentiment scores are aggregated and analyzed alongside stock price data from 2018 to 2023 through Pearson correlation, Granger causality, and Threshold Vector Autoregression tests. The empirical results reveal significant correlations and causal relationships between sentiment and stock prices, though their strength weakens after 2022, reflecting shifts in investor behavior and market transparency following regulatory events. The nonlinear analysis further demonstrates that sentiment-price interactions are regime-dependent, with mean reversion in pessimistic periods and momentum effects in optimistic ones. These findings highlight the vital role of news sentiment in influencing and potentially manipulating prices in emerging markets, providing insights for investors, policymakers, and regulators.

**Keywords:** *PhoBERT, Sentiment Analysis, Granger Causality, TVAR, Stock Price Manipulation, Emerging Markets, FLC Group*

---

## Research Objectives

1. Quantify sentiment polarity of Vietnamese financial news using a fine-tuned PhoBERT model
2. Test the causal relationship between news sentiment and stock returns via Granger causality
3. Model asymmetric effects of positive vs. negative sentiment on stock volatility using TVAR
4. Investigate the role of news sentiment in potential stock price manipulation in emerging markets
5. Provide an interactive dashboard for real-time data exploration and AI-assisted analysis

---

## Architecture

```
                        ┌─────────────────────┐
                        │    Streamlit App     │
                        │    (app.py)          │
                        └──────────┬──────────┘
                                   │
          ┌────────────────────────┼────────────────────────┐
          │                        │                        │
    ┌─────▼─────┐          ┌──────▼──────┐          ┌──────▼──────┐
    │   UI/     │          │   Models/   │          │   Utils/    │
    │ 7 Tab UI  │          │             │          │             │
    │ Chatbot   │──────────▶ PhoBERT     │◀─────────│ Data Loader │
    │ Charts    │          │ Granger     │          │ Charts      │
    │           │          │ Pearson     │          │ Indicators  │
    │           │          │ TVAR        │          │ VNDirect API│
    └───────────┘          │ Gemini AI   │          └──────┬──────┘
                           └──────┬──────┘               │
                                  │                      │
                          ┌───────▼───────┐    ┌─────────▼─────────┐
                          │ External APIs │    │   Local Storage   │
                          │ Gemini, Vnstock│   │  CSV, Excel, JSON │
                          │ VNDirect, TCBS│    └───────────────────┘
                          └───────────────┘
```

---

## Features

### Sentiment Analysis (PhoBERT)

- Fine-tuned `wonrax/phobert-base-vietnamese-sentiment` model
- Vietnamese-specific tokenization and classification
- Comparative analysis: before vs. after financial scandals

### Econometric Models

| Model             | Method                       | Application                                              |
| ----------------- | ---------------------------- | -------------------------------------------------------- |
| **Pearson** | Correlation coefficient (r)  | Linear relationship between sentiment scores and returns |
| **Granger** | VAR-based causality (F-test) | Does sentiment predict price movements?                  |
| **TVAR**    | Threshold VAR (median split) | Asymmetric effects across high/low sentiment regimes     |

### Interactive Dashboard

- **8 chart types** with Plotly: Candlestick, Line, Bar, Step, Mountain, Wave, Scatter, Histogram
- **15+ technical indicators**: SMA, EMA, RSI, MACD, Bollinger Bands, ADX, ATR, OBV, VWAP, Fibonacci
- **AI Chatbot** (Google Gemini) with real-time VNDirect stock data integration
- Word cloud visualization of news keywords (2018-2023)
- Financial statement explorer via Vnstock API

---

## Directory Structure

```
V-NEST/
├── app.py                        # Application entry point
├── requirements.txt              # Python dependencies
├── .env.example                  # Environment template
├── .gitignore
├── README.md
│
├── config/
│   ├── settings.py               # App configuration (API keys from .env)
│   └── cache_config.py           # Cache TTL & optimization flags
│
├── models/                       # AI/ML & Econometric Models
│   ├── sentiment_phobert.py      # PhoBERT sentiment analysis
│   ├── chatbot_services.py       # Gemini AI chatbot engine
│   ├── granger_test.py           # VAR-based Granger causality
│   ├── pearson_test.py           # Pearson correlation analysis
│   └── tvar_model.py             # Threshold VAR model
│
├── ui/                           # Streamlit UI Components
│   ├── overview_tab.py            # Pricing & technical charts
│   ├── sentiment_tab.py           # Sentiment analysis tab
│   ├── granger_tab.py             # Granger test tab
│   ├── pearson_tab.py             # Pearson correlation tab
│   ├── tvar_tab.py                # TVAR model tab
│   ├── news_tab.py                # News articles tab
│   ├── wordcloud_tab.py           # Word cloud tab
│   └── chatbot_ui.py              # Floating AI chatbot
│
├── utils/                        # Shared Utilities
│   ├── data_loader.py             # Multi-source data loading
│   ├── charts.py                  # Plotly chart factory
│   ├── indicators.py              # Technical indicators engine
│   ├── vndirect_api.py            # VNDirect real-time API client
│   ├── chat_history_manager.py    # Chat session persistence
│   ├── chatbot_training.py        # Chatbot training utilities
│   ├── patterns.py                # Chart pattern recognition
│   └── visualization.py           # Visualization helpers
│
└── data/                         # Datasets
    ├── prices/                    # Historical stock price CSVs
    ├── data_before_scandals/      # Pre-scandal news data
    ├── data_after_scandals/       # Post-scandal news data
    ├── vnecon_before_scandals/    # VnEconomy pre-scandal (TVAR results)
    ├── vnecon_after_scandals/     # VnEconomy post-scandal
    ├── data_world_cloud/          # Word cloud source (2018-2023)
    └── chat_history/              # AI chat session storage
```

---

## Installation

### Prerequisites

- Python 3.10+
- pip package manager

### Setup

```bash
# Clone repository
git clone https://github.com/your-username/v-nest.git
cd v-nest

# Create virtual environment
python -m venv venv
source venv/bin/activate       # Linux/Mac
# .\venv\Scripts\Activate.ps1  # Windows PowerShell

# Install dependencies
pip install -r requirements.txt

# Configure API key
cp .env.example .env
# Edit .env with your Gemini API key
```

### Run

```bash
streamlit run app.py
```

Open http://localhost:8501 in your browser.

---

## Technology Stack

| Layer                  | Technologies                                               |
| ---------------------- | ---------------------------------------------------------- |
| **Frontend**     | Streamlit, Plotly, Matplotlib, Seaborn                     |
| **AI/NLP**       | PhoBERT (VinAI), Google Gemini, Transformers (HuggingFace) |
| **Statistics**   | statsmodels, scipy, numpy, pandas                          |
| **Data Sources** | Vnstock API, VNDirect API, BeautifulSoup, feedparser       |

---

## Research Findings

**Key insights from our analysis of Vietnamese stock scandals:**

- **Sentiment-Price Correlation**: News sentiment demonstrates statistically significant Pearson correlation with stock returns for FLC-group stocks (p < 0.05)
- **Causal Direction**: Granger causality tests confirm sentiment changes *precede* price movements in 3 out of 5 studied tickers
- **Regime Asymmetry**: TVAR reveals that negative sentiment (low regime) has 2-3× stronger impact on volatility than positive sentiment (high regime)
- **Scandal Effect**: Post-scandal periods show amplified sentiment-price coupling compared to pre-scandal baselines

---

## Supported Stocks

| Group                 | Tickers                                                                                            |
| --------------------- | -------------------------------------------------------------------------------------------------- |
| **FLC Scandal** | FLC, GAB, HAI, AMD, ART                                                                            |
| **VN30**        | VCB, BID, CTG, TCB, MBB, VPB, FPT, HPG, VNM, VHM, VIC, MSN, SAB, VRE, SSI, STB, SHB, GAS, BVH, NVL |
| **Custom**      | Any Vietnamese stock symbol                                                                        |

---

## AI Chatbot

The integrated Gemini chatbot supports:

- Real-time VNDirect stock quotes
- Technical indicator interpretation (RSI, MACD, SMA)
- Stock comparison and trend analysis
- Vietnamese language support
- Session history persistence

---

## Troubleshooting

| Issue                                 | Solution                                                             |
| ------------------------------------- | -------------------------------------------------------------------- |
| `ModuleNotFoundError: transformers` | `pip install transformers torch --upgrade`                         |
| API key error                         | Verify `GEMINI_API_KEY` in `.env` file                           |
| Cache issues                          | Run `python clear_cache.py` or delete `__pycache__/` directories |
| Missing data                          | Ensure `data/` directory contains expected CSV/Excel files         |

---

## Acknowledgments

- **PhoBERT**: VinAI Research Lab
- **Vnstock**: Thinh Vu
- **Google Gemini API**: Google AI
- **Streamlit**: Streamlit Community

---

## License

MIT License. See [LICENSE](LICENSE) for details.

---

<div align="center">
  <strong>Nguyễn Hoàng Đồng</strong>
  <br>
  📧 For inquiries, please open a GitHub Issue
</div>
"# V-NEST" 
