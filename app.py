import streamlit as st
import pandas as pd
import joblib
import sys

# Asegurar que el modulo personalizado pueda ser importado
from preprocesamiento import ImputadorPorRegimen

# Configuración de la página
st.set_page_config(
    page_title="Predicción de Rendimiento de Reactor",
    page_icon="🧪",
    layout="centered"
)

st.title("🧪 Control de Proceso Químico")
st.write("Introduce los parámetros de operación para estimar el rendimiento porcentual del reactor.")

# Cargar el modelo
@st.cache_resource
def cargar_modelo():
    return joblib.load('modelo_regresion_lineal.joblib')

try:
    modelo = cargar_modelo()
except Exception as e:
    st.error(f"Error al cargar el modelo: {e}")
    st.stop()

# Formulario de entrada
with st.form("parametros_form"):
    st.subheader("Parámetros de Entrada")
    
    operating_regime = st.selectbox(
        "Régimen de Operación (operating_regime)",
        options=['A', 'B'],
        help="Régimen operativo actual del reactor."
    )
    
    reactor_temp = st.number_input(
        "Temperatura del Reactor (°C) (reactor_temp)",
        min_value=150.0, max_value=210.0, value=182.8, step=0.1
    )
    
    reactor_pressure = st.number_input(
        "Presión del Reactor (bar) (reactor_pressure)",
        min_value=10.0, max_value=20.0, value=15.6, step=0.1
    )
    
    feed_flow_rate = st.number_input(
        "Flujo de Alimentación (L/h) (feed_flow_rate)",
        min_value=50.0, max_value=150.0, value=99.6, step=0.1
    )
    
    coolant_flow_rate = st.number_input(
        "Flujo de Refrigerante (L/h) (coolant_flow_rate)",
        min_value=50.0, max_value=100.0, value=78.5, step=0.1
    )
    
    submit_button = st.form_submit_button("Estimar Rendimiento")

if submit_button:
    # Estructurar los datos tal como los espera el Pipeline
    datos_entrada = pd.DataFrame([{
        'operating_regime': operating_regime,
        'reactor_temp': reactor_temp,
        'reactor_pressure': reactor_pressure,
        'feed_flow_rate': feed_flow_rate,
        'coolant_flow_rate': coolant_flow_rate
    }])
    
    # Realizar predicción
    prediccion = modelo.predict(datos_entrada)[0]
    
    # Mostrar resultados
    st.success("¡Predicción completada con éxito!")
    st.metric(label="Rendimiento Estimado (yield_pct)", value=f"{prediccion:.3f} %")
