import streamlit as st
import plotly.express as px
import pandas as pd


st.title("Gastos territoriales - 2024")

gastos = pd.read_parquet('gastos_2024_limpio.parquet')

gastos = gastos[gastos['Código DANE'] % 1000 != 0]

deptos = gastos['Departamento'].unique()
depto = st.selectbox("Seleccione un departamento", deptos)
gastos = gastos[gastos['Departamento'] == depto]
ents = gastos['Entidad'].unique()
ent = st.selectbox("Seleccione una entidad", ents)
gastos = gastos[gastos['Entidad'] == ent]

fig = px.treemap(
    gastos,
    path=[px.Constant('Obligaciones')] + [f"col_{i}" for i in range(1, 11)],
    values='Obligaciones')

st.plotly_chart(fig)