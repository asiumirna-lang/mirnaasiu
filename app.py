import streamlit as st
import random

st.set_page_config(page_title="Resolviendo ecuaciones", page_icon="🧮", layout="centered")

st.title("🧮 Resolviendo ecuaciones de primer grado")

# Generar aleatoriamente la ecuación ax + b = c
if "a" not in st.session_state:
    st.session_state.a = random.randint(1, 10)
    st.session_state.b = random.randint(-10, 10)
    st.session_state.c = random.randint(-10, 10)

a = st.session_state.a
b = st.session_state.b
c = st.session_state.c

st.write(f"Resuelve la ecuación: **{a}x + {b} = {c}**")

# Campo para respuesta (solo enteros)
respuesta = st.number_input("Tu respuesta para x:", step=1, format="%d")

# Botón de verificación
if st.button("Verificar"):
    solucion = (c - b) / a
    
    if respuesta == solucion:
        st.success("🎉 ¡Correcto! Bien hecho.")
        st.balloons()  # animación de globos
        # Nueva ecuación para continuar
        st.session_state.a = random.randint(1, 10)
        st.session_state.b = random.randint(-10, 10)
        st.session_state.c = random.randint(-10, 10)
    else:
        st.error("❌ Respuesta incorrecta, intenta otra vez.")
