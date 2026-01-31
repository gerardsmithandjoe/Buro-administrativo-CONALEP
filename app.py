import streamlit as st
import pandas as pd
from datetime import datetime

# Título y Estilo
st.set_page_config(page_title="Buró CONALEP Tlalpan 2", page_icon="🛡️")
st.title("🛡️ Buró de Información - CONALEP Tlalpan 2")

# --- LÓGICA DE DATOS SIMPLE ---
# Esto crea una tabla vacía si no existe
if 'db' not in st.session_state:
    st.session_state.db = pd.DataFrame(columns=["Matricula", "Nombre", "Area", "Estatus", "Nota", "Fecha"])

# --- MENÚ LATERAL ---
menu = st.sidebar.selectbox("Acción", ["Consultar Alumno", "Registrar Anomalía (Solo Personal)"])

# --- MÓDULO DE REGISTRO ---
if menu == "Registrar Anomalía (Solo Personal)":
    st.header("📝 Registro de Reporte")
    with st.form("registro"):
        mat = st.text_input("Matrícula")
        nom = st.text_input("Nombre del Alumno")
        area = st.selectbox("Área", ["Química", "Electromecánica", "Informática", "Control Escolar"])
        est = st.select_slider("Estatus", options=["VERDE", "AMARILLO", "ROJO"])
        nota = st.text_area("Descripción (Material pendiente, citatorio, etc.)")
        if st.form_submit_button("Guardar Registro"):
            nuevo = {"Matricula": mat, "Nombre": nom, "Area": area, "Estatus": est, "Nota": nota, "Fecha": datetime.now()}
            st.session_state.db = pd.concat([st.session_state.db, pd.DataFrame([nuevo])], ignore_index=True)
            st.success("¡Registrado con éxito!")

# --- MÓDULO DE CONSULTA ---
else:
    st.header("🔍 Consulta de Estatus")
    busqueda = st.text_input("Ingresa la Matrícula del alumno:")
    
    if busqueda:
        resultado = st.session_state.db[st.session_state.db['Matricula'] == busqueda]
        if not resultado.empty:
            ultimo_estado = resultado.iloc[-1]
            if ultimo_estado['Estatus'] == "ROJO":
                st.error(f"❌ BLOQUEADO: El alumno tiene un reporte en {ultimo_estado['Area']}")
                st.warning(f"Detalle: {ultimo_estado['Nota']}")
                st.button("🖨️ Imprimir Servicio Social (DESHABILITADO)", disabled=True)
            else:
                st.success("✅ ALUMNO SOLVENTE")
                st.button("🖨️ Generar Documento de Servicio Social")
        else:
            st.info("Alumno no encontrado en el buró (Sin deudas).")
