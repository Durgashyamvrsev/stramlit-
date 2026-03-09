import streamlit as st
import pandas as pd
import numpy as np



st.title("Student Result Dashboard")

name = st.text_input("Student Name")

marks = st.slider("Enter Marks",0,100)

if st.button("Check Result"):
    if marks >= 40:
        st.success("Passed")
    else:
        st.error("Failed")

# allow the user to upload a CSV; if none provided, use random data
uploaded = st.file_uploader("Upload CSV file with at least two numeric columns", type="csv")
if uploaded is not None:
    try:
        data = pd.read_csv(uploaded)
        st.write("Using uploaded data")
    except Exception as e:
        st.error(f"Failed to read file: {e}")
        data = None
else:
    # give option for number of random rows
    rows = st.sidebar.slider("Number of random rows", min_value=5, max_value=100, value=20)
    data = pd.DataFrame(
        np.random.randn(rows, 3),
        columns=["A", "B", "C"],
    )
    st.write("Using randomly generated data")

# ensure `data` is not None before plotting

st.bar_chart(data)

st.line_chart(data)

st.write("### Scatter Plot A vs B")
st.scatter_chart(data[['A','B']])
