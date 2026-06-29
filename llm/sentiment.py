from openai import OpenAI
client =OpenAI()
def analyze_reviews(query, context):
    prompt = f"""
        Analyze the reviews below.  
        Query: {query}
        Reviews: {context}
        Provide:
            - Sentiment (positive/negative/mixed)
            - Top 3 complaint themes
        """
    res = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    return res.choices[0].message.content

