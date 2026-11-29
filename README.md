# 🏆 AI Model Ranker

An interactive web application built with **Python**, **Pandas**, and **Streamlit** that evaluates and ranks Large Language Models (LLMs) using **30,000+ crowdsourced conversational battle records** from the [LMSYS Chatbot Arena Conversations](https://huggingface.co/datasets/lmsys/chatbot_arena_conversations) dataset. Users can enter natural language queries to dynamically filter battles by domain and compare real-time model win-rate statistics.

---

## 🚀 Key Features

- **Resilient Multi-Format Data Ingestion:** Automatically parses standard JSON (`orient='records'`), newline-delimited JSON (`.jsonl`), and line-by-line fallback loading to handle malformed records gracefully.
- **Automated Domain Classification:** Extracts initial user prompts from nested conversation arrays and classifies 30,000+ entries into distinct task domains (**Coding**, **Math**, **Creative Writing**, and **General**) using keyword-matching logic.
- **Query-Driven Topic Routing:** Detects user intent from free-text input (e.g., *"python code"*, *"calculus problem"*, *"write a poem"*) and dynamically filters the underlying dataset.
- **Accurate Numeric Leaderboard Sorting:** Separates raw floating-point win rates from formatted percentage strings to ensure accurate descending ranking while filtering out low-sample noise (`battles > 5`).
- **Caching-Optimized UI:** Uses Streamlit's `@st.cache_data` decorator to cache dataset ingestion and preprocessing in memory, eliminating redundant disk I/O across user interactions.

---

## 🛠️ Tech Stack

- **Language:** Python 3.9+
- **Data Processing & Analytics:** Pandas, JSON, AST
- **Frontend & Caching:** Streamlit
- **Dataset Source:** [LMSYS Chatbot Arena Conversations (Hugging Face)](https://huggingface.co/datasets/lmsys/chatbot_arena_conversations)

---

## 📂 Project Structure

```text
ai-model-ranker/
├── app.py                              # Main Streamlit application & Pandas pipeline
├── requirements.txt                    # Project dependencies
└── README.md                           # Project documentation
