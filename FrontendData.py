import streamlit as st
import requests
import pandas as pd

# Configuración de la API
url_api = "http://localhost:5050/imputar"

# Interfaz gráfica de Streamlit
st.title("Imputación de datos")

# Cargar archivo
uploaded_file = st.file_uploader("Cargar archivo de datos", type=["csv"])

if uploaded_file is not None:
    # Leer archivo
    df = pd.read_csv(uploaded_file)

    # Seleccionar columna
    columna = st.selectbox("Seleccionar columna", df.columns)

    # Seleccionar método de imputación
    metodo = st.selectbox("Seleccionar método de imputación", ["media", "mediana", "interpolacion_lineal", "media_geometrica", "media_cuadratica", "media_armonica", "cero"])

    # Botón para imputar datos
    if st.button("Imputar datos"):
        # Hacer solicitud a la API
        response = requests.post(url_api, files={"archivo": uploaded_file}, data={"columna": columna, "metodo": metodo})

        # Verificar si la solicitud fue exitosa
        if response.status_code == 200:
            # Obtener resultados
            resultados = response.json()
            st.write("Elementos vacíos:")
            st.write(resultados["elementos_vacios"])
            # Mostrar resultados
            st.write("Estadísticas antes de imputar:")
            st.write(resultados["estadisticas_antes"])
            st.write("Estadísticas después de imputar:")
            st.write(resultados["estadisticas_despues"])
        else:
            st.error("Error al imputar datos")
