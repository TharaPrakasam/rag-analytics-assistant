
from dotenv import load_dotenv
from openai import OpenAI
import os

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=OPENAI_API_KEY)

def synthesize(sql_results, rag_result, query):
    print("NEW SYNTHESIZE FUNCTION CALLED")
    prompt = f"""
    Query: {query}
    SQL Results: {sql_results}
    Reviews: {rag_result}
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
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