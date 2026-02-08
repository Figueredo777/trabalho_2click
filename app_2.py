import streamlit as st
import pandas as pd

st.set_page_config(page_title="Eventos", layout="wide")

st.title("Eventos")

df = pd.read_csv("evento_01.csv", sep=";")

categoria = st.sidebar.text_input("Categoria")
tipo = st.sidebar.text_input("Tipo")
data = st.sidebar.text_input("Data (YYYY-MM-DD)")
busca = st.sidebar.text_input("Buscar evento")

df_filtrado = df.copy()

if categoria:
    df_filtrado = df_filtrado[df_filtrado["Categoria"].str.contains(categoria, case=False, na=False)]

if tipo:
    df_filtrado = df_filtrado[df_filtrado["Tipo"].str.contains(tipo, case=False, na=False)]

if data:
    df_filtrado = df_filtrado[(df_filtrado["Inicio"] == data) | (df_filtrado["Fim"] == data)]

if busca:
    df_filtrado = df_filtrado[df_filtrado["Evento"].str.contains(busca, case=False, na=False)]

st.dataframe(df_filtrado)