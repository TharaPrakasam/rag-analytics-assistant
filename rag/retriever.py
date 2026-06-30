import numpy as np
import os
from sentence_transformers import SentenceTransformer
from dotenv import load_dotenv
from openai import OpenAI
from config.config import TOP_K_RESULT, MAX_TOKENS,EMBDEDDING_MODEL,LLM
from rag.vector_store import load_vector_db

load_dotenv()

model = SentenceTransformer(EMBDEDDING_MODEL)
index, chunks = load_vector_db()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=OPENAI_API_KEY)
def retrieve(query):
    q_emb = model.encode([query]).astype("float32")

    distances, indices = index.search(q_emb, TOP_K_RESULT)

    results = []
    for i in indices[0]:
        if i != -1:
            results.append(chunks[i]["text"])

    return results

def rag_answer(query):
    context = retrieve(query)

    prompt = f"""
    Use the following reviews to answer:

    {context}

    Question: {query}

    Provide:
    - sentiment (positive/negative/mixed)
    - key themes
    - summary
    """

    response = client.chat.completions.create(
        model=LLM,
        max_tokens=MAX_TOKENS,
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content