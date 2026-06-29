# OLIST RAG Analytics Assistant

A Streamlit application that answers natural language questions about the [OLIST Brazilian E-Commerce dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) using a hybrid SQL + RAG (Retrieval-Augmented Generation) pipeline powered by OpenAI GPT-4o.

## Architecture

```
User Query
    │
    ▼
LLM Router (GPT-4o-mini)
    │
    ├── SQL  ──▶  NL→SQL (GPT-4o-mini) ──▶ MySQL ──▶ DataFrame + Chart
    │
    ├── RAG  ──▶  FAISS Vector Search ──▶ GPT-4o-mini Sentiment Analysis
    │
    └── HYBRID ──▶ Both paths ──▶ GPT-4o-mini Synthesis
```

## Project Structure

```
rag-analytics-assistant/
├── app/
│   └── streamlit_app.py      # Main Streamlit UI
├── config/
│   └── config.py             # Central config (loaded from .env)
├── llm/
│   ├── router.py             # Query classifier (SQL / RAG / HYBRID)
│   ├── sentiment.py          # Review sentiment analysis
│   └── synthesizer.py        # Hybrid answer synthesis
├── rag/
│   ├── embedder.py           # FAISS index builder (run once)
│   ├── retriever.py          # Semantic search over reviews
│   └── vector_store.py       # FAISS index loader
├── sql/
│   ├── db_connection.py      # SQLAlchemy MySQL engine
│   └── nl_to_sql.py          # NL→SQL generation + execution
├── utils/
│   └── chart.py              # Auto-chart for SQL results
├── evaluation/
│   └── ETL.ipynb             # Data preprocessing notebook
├── requirements.txt
├── run.sh                    # Startup script
└── .env                      # API keys (not committed)
```

## Setup

### 1. Clone & create virtual environment
```bash
git clone <repo-url>
cd rag-analytics-assistant
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 2. Configure environment
```bash
cp .env.example .env
# Edit .env and set your OPENAI_API_KEY
```

### 3. Configure database
Edit `sql/db_connection.py` with your MySQL credentials:
```python
user = "your_user"
password = "your_password"
db = "olist_ecommerce"
```

### 4. Build the FAISS vector index (first time only)
```bash
python -m rag.embedder
```

### 5. Run the app
```bash
./run.sh
# or
streamlit run app/streamlit_app.py
```

Open **http://localhost:8501** in your browser.

## Environment Variables

Create a `.env` file in the project root:
```
OPENAI_API_KEY=sk-...
```

## Example Queries

| Query | Route |
|-------|-------|
| "What are the top 5 product categories by revenue?" | SQL |
| "What do customers complain about most?" | RAG |
| "List customer locations, delivered order counts, and customer reviews" | HYBRID |
