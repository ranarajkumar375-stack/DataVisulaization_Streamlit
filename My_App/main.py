import streamlit as st
import pandas as pd
from pathlib import Path

st.title("New App sales of a company")

# Read CSV file
csv_path = Path(__file__).parent / "sales.csv"
df = pd.read_csv(csv_path)

# Display dataset
st.subheader("Dataset")
st.dataframe(df)

# Display dataset shape
st.subheader("Dataset Shape")
st.write(df.shape)

# Display rows and columns separately
st.write("Total Rows:", df.shape[0])
st.write("Total Columns:", df.shape[1])