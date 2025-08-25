# app.py

import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Set page config
st.set_page_config(page_title="Banking Risk Analysis", layout="wide")

# Title
st.title("Banking Risk Analysis Dashboard")

# Load dataset
@st.cache_data
def load_data():
    data = pd.read_csv("Banking.csv")  # Replace with your dataset path
    return data

df = load_data()

# Sidebar menu
st.sidebar.header("Options")
analysis_type = st.sidebar.radio("Choose Analysis Type:", ["Numerical Analysis", "Categorical Analysis"])

# Numerical Analysis
if analysis_type == "Numerical Analysis":
    st.subheader("Numerical Feature Analysis")
    numeric_columns = df.select_dtypes(include=['int64', 'float64']).columns.tolist()
    
    selected_num_col = st.selectbox("Select Numerical Column:", numeric_columns)
    
    if selected_num_col:
        st.write(df[selected_num_col].describe())
        fig, ax = plt.subplots()
        sns.histplot(df[selected_num_col], kde=True, ax=ax)
        ax.set_title(f"Distribution of {selected_num_col}")
        st.pyplot(fig)

# Categorical Analysis
else:
    st.subheader("Categorical Feature Analysis")
    categorical_columns = df.select_dtypes(include=['object']).columns.tolist()
    
    selected_cat_col = st.selectbox("Select Categorical Column:", categorical_columns)
    
    if selected_cat_col:
        st.write(df[selected_cat_col].value_counts())
        fig, ax = plt.subplots()
        sns.countplot(x=selected_cat_col, data=df, ax=ax)
        ax.set_title(f"Count Plot of {selected_cat_col}")
        st.pyplot(fig)

# Footer
st.markdown("---")
st.markdown("Developed by Sirisha")
