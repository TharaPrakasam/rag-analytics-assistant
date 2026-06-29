#!/usr/bin/env bash
# run.sh — Launch the OLIST RAG Analytics Assistant
# Usage: ./run.sh [--port 8505]

set -e

# Suppress tokenizers multiprocessing warnings and reduce verbosity
export TOKENIZERS_PARALLELISM=false
export TRANSFORMERS_VERBOSITY=error
export OMP_NUM_THREADS=1
export KMP_DUPLICATE_LIB_OK=TRUE

# Resolve project root so the app can be launched from any directory
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "Starting OLIST RAG Analytics Assistant..."
exec "$SCRIPT_DIR/.venv/bin/streamlit" run "$SCRIPT_DIR/app/streamlit_app.py" "$@"
