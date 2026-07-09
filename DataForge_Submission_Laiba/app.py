import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("EDA Automation App")

uploaded_file = st.file_uploader("Upload CSV File", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    st.subheader("Dataset Shape")
    st.write(df.shape)

    st.subheader("Column Names")
    st.write(df.columns.tolist())

    st.subheader("Data Types")
    st.write(df.dtypes)

    st.subheader("Missing Values")
    st.write(df.isnull().sum())

    st.subheader("Statistical Summary")
    st.write(df.describe())

    numeric_cols = df.select_dtypes(include="number").columns

    if len(numeric_cols) > 0:
        column = st.selectbox("Select Numeric Column", numeric_cols)

        fig, ax = plt.subplots()
        df[column].hist(ax=ax)
        ax.set_title(f"Histogram of {column}")
        st.pyplot(fig)