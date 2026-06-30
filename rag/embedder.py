import pickle

import pandas as pd
from sentence_transformers import SentenceTransformer

import faiss
from sql.db_connection import get_engine
from config.config import EMBDEDDING_MODEL,CHUNK_SIZE

def chunk_text(text, chunk_size):
    words = text.split()
    chunks = []
    for i in range(0, len(words), chunk_size):
        chunk = " ".join(words[i:i+chunk_size])
        chunks.append(chunk)
    return chunks

def build_index():
    engine = get_engine()
    reviews_df = pd.read_sql_table(
        "order_reviews",
        con=engine
    )

    reviews_df['review_comment_message'] = (
        reviews_df['review_comment_message']
        .astype(str)
        .str.strip()
    )

    chunked_reviews = []

    for idx, row in reviews_df.iterrows():
        review_id = row['review_id']
        text = row['review_comment_message']
        
        chunks = chunk_text(text, CHUNK_SIZE)
        
        for chunk_num, chunk in enumerate(chunks):
            chunked_reviews.append({
                "review_id": review_id,
                "chunk_id": f"{review_id}_{chunk_num}",
                "text": chunk
            })
            
    chunks_df = pd.DataFrame(chunked_reviews)

    model = SentenceTransformer(EMBDEDDING_MODEL)

    texts = chunks_df['text'].tolist()

    embeddings = model.encode(
        texts,
        show_progress_bar=True,
        convert_to_numpy=True,
        batch_size=16
    )

    print("Embeddings generated")

    embeddings = embeddings.astype("float32")

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(dimension)
    index.add(embeddings)

    faiss.write_index(index, "olist_reviews.index")

    with open("olist_reviews_chunks.pkl", "wb") as f:
        pickle.dump(chunked_reviews, f)

    print("Chunks saved successfully")

if __name__ == "__main__":
    build_index()