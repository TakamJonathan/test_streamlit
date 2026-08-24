import streamlit as st
import pandas as pd

st.title('Dashboard by Takam Jonathan')

data = pd.read_csv('dataset/produits.csv')

st.sidebar.title('Filters')

city = st.sidebar.selectbox(
    'City', data['nom ville'].unique()
    )
category = st.sidebar.selectbox(
    'Category', data['nom categorie'].unique()
    )

data = data[
    (data['nom ville'] == city) &
    (data['nom categorie']== category)
]

st.write(data)