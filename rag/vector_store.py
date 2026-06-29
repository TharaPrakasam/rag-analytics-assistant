import faiss
import pickle
from pathlib import Path

# project root 
BASE_DIR = Path(__file__).resolve().parent.parent

INDEX_PATH = BASE_DIR / "olist_reviews.index"
CHUNKS_PATH = BASE_DIR / "olist_reviews_chunks.pkl"

def load_vector_db():

    print("Loading FAISS index from:", INDEX_PATH)

    if not INDEX_PATH.exists():
        raise FileNotFoundError(f"Missing index at {INDEX_PATH}")

    index = faiss.read_index(str(INDEX_PATH))

    with open(CHUNKS_PATH, "rb") as f:
        chunks = pickle.load(f)

    return index, chunks