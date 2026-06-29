import plotly.express as px
import streamlit as st
def generate_chart(df):

    if df is None:
        return None

    if len(df.columns) < 2:
        st.warning(f"Need at least 2 columns, got {len(df.columns)} to create chart")
        return None

    fig = px.bar(
        df,
        x=df.columns[0],
        y=df.columns[1]
    )

    return fig