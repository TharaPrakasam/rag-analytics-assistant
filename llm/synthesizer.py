
from dotenv import load_dotenv
from openai import OpenAI
import os
from config.config import MAX_TOKENS, LLM

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=OPENAI_API_KEY)

def synthesize(sql_results, rag_result, query):
    sql_results = sql_results[:5]
    print("NEW SYNTHESIZE FUNCTION CALLED")
    prompt = f"""
    Query: {query}
    SQL Results: {sql_results}
    Reviews: {rag_result}
    """
    MAX_CONTEXT_CHARS = 8000

    prompt = prompt[:MAX_CONTEXT_CHARS]

    response = client.chat.completions.create(
        model=LLM,
        max_tokens=MAX_TOKENS,
        messages=[
            {
                "role": "system",
                "content": "You are a helpful assistant"
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content