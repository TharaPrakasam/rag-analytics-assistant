from openai import OpenAI
from sql.db_connection import get_engine
from sqlalchemy import inspect
import pandas as pd

# Function to get the database schema as a string
def get_schema():
    engine = get_engine()
    inspector = inspect(engine)
    schema = ""
    for table in inspector.get_table_names():
        schema += f"\nTABLE {table}:\n"
        columns = inspector.get_columns(table)
        for col in columns:
            schema += f"- {col['name']}\n"
    return schema


# Function to generate SQL query from natural language query
def generate_sql(nl_query):
    #call get_schema to get the database schema
    schema = get_schema()
    prompt = f"""
    You are a senior data analyst and SQL expert.
    Database Schema:
        {schema if schema else "NO SCHEMA FOUND"}
    User Question:
        {nl_query}
    Rules:
        - Return ONLY SQL
        - No explanations
        - If schema is empty, return: SELECT 1;
        - Never use SQL reserved keywords as table aliases.
        - Avoid aliases such as: or, and, order, group, select, where, join, etc.
        - Use short aliases like oi, r, p, c, o.
    """
    
    client = OpenAI()
    response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {
            "role": "system",
            "content": "You are a helpful assistant that converts natural language queries into SQL queries."
        },
        {
            "role": "user",
            "content": prompt.format(schema=schema, question=nl_query)
        }
    ]
    )
    sql_query = response.choices[0].message.content.strip()
    sql_query = sql_query.replace("```sql", "").replace("```", "").strip()
    return sql_query


# Function to execute SQL query and return results as a DataFrame
def execute_sql(sql_query):
    engine = get_engine()
    df = pd.read_sql_query(sql_query, engine)
    return df
