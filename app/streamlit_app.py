import streamlit as st
import sys
from pathlib import Path

# Setup project root path for imports
ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.append(str(ROOT_DIR))

import numpy as np
from llm.router import route_query
from sql.nl_to_sql import generate_sql, execute_sql
from rag.retriever import retrieve
from llm.sentiment import analyze_reviews
from llm.synthesizer import synthesize
from utils.chart import generate_chart

st.set_page_config(page_title="OLIST Analytics Assistant", layout="wide")
st.title("OLIST Analytics Assistant")
query = st.text_input("Ask your question")

if query:

    # Route query
    route = route_query(query) 
    st.info(f" Route selected: **{route}**")

    sql_result = None
    rag_result = None
    
    # 2. SQL path
    if route in ["SQL", "HYBRID"]:
        try:
            sql = generate_sql(query)

            # Execute SQL and get DataFrame
            df = execute_sql(sql)
            sql_result = df.to_string(index=False)

            st.dataframe(df)
            fig = generate_chart(df)

            if fig is not None:
                st.plotly_chart(fig, use_container_width=True)
            
        except Exception as e: 
            st.error(f"SQL Error: {e}") 
            sql_result = f"SQL pipeline failed: {e}"
    # 3. RAG path
    if route in ["RAG", "HYBRID"]:
        try:
            
            context = retrieve(query)
            if context:
                rag_result = analyze_reviews(query, context)
                st.subheader("RAG Insights")
                st.write(rag_result)
            else:
                st.warning("No RAG context found.")
                rag_result = None

        except Exception as e:
            st.error(f"RAG Error: {e}")
            rag_result = None

    # 4. Hybrid synthesis (ONLY if needed)
    if route == "HYBRID":
        try:
            st.subheader("Final Answer")
            final = synthesize(
                sql_results=str(sql_result) if sql_result is not None else "",
                rag_result=rag_result if rag_result else "",
                query=query
            )       
            st.success(final)
        except Exception as e:
            st.error(f"Synthesis Error: {e}")
            
            
