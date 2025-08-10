# election_data_eda.py
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Election Data Cleaning & EDA", layout="wide")

st.title("🗳️ Election Data Cleaning and EDA")

# File uploader
uploaded_file = st.file_uploader("Upload Election CSV file", type=["csv"])

if uploaded_file:
    # Load data
    df = pd.read_csv(uploaded_file)
    st.subheader("📄 Raw Data")
    st.dataframe(df.head())

    # Cleaning
    st.subheader("🧹 Data Cleaning")
    st.write(f"Initial Shape: {df.shape}")

    # Handle missing values
    missing_values = df.isnull().sum()
    st.write("Missing Values per Column:")
    st.write(missing_values)

    # Drop duplicates
    df.drop_duplicates(inplace=True)

    # Fill numeric NaNs with median
    numeric_cols = df.select_dtypes(include=['float64', 'int64']).columns
    for col in numeric_cols:
        df[col].fillna(df[col].median(), inplace=True)

    # Fill categorical NaNs with mode
    categorical_cols = df.select_dtypes(include=['object']).columns
    for col in categorical_cols:
        df[col].fillna(df[col].mode()[0], inplace=True)

    st.write(f"Shape after cleaning: {df.shape}")
    st.success("Data Cleaning Completed ✅")

    # Summary stats
    st.subheader("📊 Summary Statistics")
    st.write(df.describe(include='all'))

    # EDA
    st.subheader("📈 Data Visualization")

    # Numeric columns histogram
    st.write("**Distribution of Numeric Columns**")
    for col in numeric_cols:
        fig, ax = plt.subplots()
        sns.histplot(df[col], kde=True, ax=ax)
        ax.set_title(f"Distribution of {col}")
        st.pyplot(fig)

    # Categorical column counts
    st.write("**Categorical Column Countplots**")
    for col in categorical_cols:
        fig, ax = plt.subplots()
        sns.countplot(y=df[col], order=df[col].value_counts().index, ax=ax)
        ax.set_title(f"Count of {col}")
        st.pyplot(fig)

else:
    st.info("Please upload a CSV file to proceed.")
