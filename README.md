# 🏛️ Institutional Market Sentiment Tracker (CrowdWisdom AI)

An automated quantitative trading pipeline that analyzes real-time market sentiment by cross-referencing retail creator content with institutional 'Smart Money' flow. 

Built for the CrowdWisdomTrading engineering assessment.

## ⚙️ Core Architecture

This project utilizes a multi-agent pipeline to extract, structure, and analyze financial data:
- **Frontend UI:** Built with Streamlit, featuring custom CSS, an institutional 'Wide' layout, and dynamic status tracking.
- **Data Source 1 (Retail Sentiment):** Integrates with the **Apify API** to scrape and parse transcripts from the top 100 YouTube videos related to the target asset.
- **Data Source 2 (Institutional Flow):** A market data module tracking simulated NSE/BSE bulk and block deals (FII/DII activity).
- **AI Brain (LLM Routing):** Powered by **OpenRouter**. Implements an `openrouter/free` load-balancing fallback strategy to ensure 100% uptime by automatically routing to the healthiest available model (Llama 3 / Gemma / DeepSeek).

## 🧠 Advanced Capabilities

- **Creator Bias Tracking:** The AI dynamically weighs the historical accuracy and sensationalism of specific financial channels.
- **Explainable AI (XAI):** Generates strict, Markdown-formatted reports detailing *why* a specific sentiment score was given based on conflicting data.
- **Confidence Scoring:** Outputs a calculated percentage of certainty based on the divergence between YouTube hype and actual FII/DII buying pressure.
- **Closed Learning Loop:** Features an interactive UI feedback mechanism allowing analysts to flag inaccurate sentiment extractions, logging errors for future LLM weight adjustments.

## 🛠️ Tech Stack
- Python 3.x
- Streamlit
- OpenRouter API (OpenAI Python Client)
- Apify API
- Pandas & Requests
