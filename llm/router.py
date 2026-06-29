from openai import OpenAI
client = OpenAI()

def route_query(prompt: str) -> str:
   
    system_prompt = """
            You are a routing engine.
            Classify the query into exactly one:
            SQL, RAG, HYBRID
            Rules:
            - Output ONLY one word
            - No explanation """
    res = client.chat.completions.create(
        model="gpt-4o-mini",
        temperature=0.7,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": prompt}
        ]
    )
    route = res.choices[0].message.content.strip().upper()
    if route not in {"SQL", "RAG", "HYBRID"}:
        return "HYBRID"
    return route