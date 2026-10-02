import streamlit as st
import pandas as pd 
st.title("adios")

dataframe = pd.read_csv("https://raw.githubusercontent.com/Sanlarra22/ciencia-datos/refs/heads/main/titanic.csv")
st.dataframe(dataframe)
st.write(f"by Sanlarra22")
