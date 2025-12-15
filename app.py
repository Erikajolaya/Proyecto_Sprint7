import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="EDA Vehicles", layout="wide")

st.title("🚗 Análisis Exploratorio de Vehículos")
st.write("Esta es una aplicación de prueba para verificar que Streamlit y Plotly funcionan correctamente.")

# Datos de ejemplo
data = {
    "Marca": ["Ford", "Toyota", "BMW", "Audi"],
    "Precio": [20000, 25000, 40000, 38000]
}

df = pd.DataFrame(data)

fig = px.bar(df, x="Marca", y="Precio", title="Precio por Marca")

st.plotly_chart(fig)

