import pandas as pd
import streamlit as st
import datetime

# URL pública del dataset Titanic (reemplaza la ruta local de Google Colab)
titanic_link = 'https://raw.githubusercontent.com/mwaskom/seaborn-data/master/titanic.csv'
titanic_data = pd.read_csv(titanic_link)

st.title("My First Streamlit App")
sidebar = st.sidebar
sidebar.title("This is the sidebar.")
sidebar.write("You can add any elements to the sidebar.")

today = datetime.date.today()
today_date = st.date_input('Current date', today)
st.success('Current date: `%s`' % (today_date))

st.header("Dataset")
agree = st.checkbox("Show DataSet Overview ?")
if agree:
    st.dataframe(titanic_data)

# Dataset with this selection
selected_town = st.radio(
    "Select Embark Town",
    titanic_data['embark_town'].dropna().unique()
)
st.write("Selected Embark Town:", selected_town)
st.write(titanic_data.query("embark_town == @selected_town"))
st.markdown("___")

# Selection
optionals = st.expander("Optional Configurations", expanded=True)
fare_min = optionals.slider(
    "Minimum Fare",
    min_value=float(titanic_data['fare'].min()),
    max_value=float(titanic_data['fare'].max()),
    value=float(titanic_data['fare'].min())
)
fare_max = optionals.slider(
    "Maximum Fare",
    min_value=float(titanic_data['fare'].min()),
    max_value=float(titanic_data['fare'].max()),
    value=float(titanic_data['fare'].max())
)

subset_fare = titanic_data[
    (titanic_data['fare'] <= fare_max) & (fare_min <= titanic_data['fare'])
]
st.write(f"Number of Records With Fare Between {fare_min} and {fare_max}: {subset_fare.shape[0]}")

st.dataframe(subset_fare)