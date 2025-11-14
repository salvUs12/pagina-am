import streamlit as st

st.set_page_config(page_title="amoo0o0o0o0o0r")

st.title("hola amor")
st.write("Para entrar, responde esta pregunta:")

# --- FECHA CORRECTA ---
fecha_correcta = "2024-12-03"  # <-- cámbiala por la fecha real

# Input de fecha
fecha_ingresada = st.date_input("que dia nos hicimos novios?")

# Si ingresa una fecha
if fecha_ingresada:

    # Comparar con la correcta
    if fecha_ingresada.strftime("%Y-%m-%d") == fecha_correcta:
        st.success("Correcto amor")

        st.subheader("ahora amor...")
        st.write("Prometes amarme siempre?")

        # Botones
        col1, col2 = st.columns(2)
        with col1:
            si = st.button("Sí, lo prometo")
        with col2:
            no = st.button("No kbron")

        # Si responde sí
        if si:
            st.subheader("amor...")
            st.write(""
            "no estes triste mi amor porfavor si?," \
            "realmente te amo, y me mata cuando estas triste, " \
            "ya pronto nos veremos, espero nque pronto, no dejo " \
            "de pensar en ti nisiquiera cunado estoy muy concentrado " \
            "estudiando, hasta cuando vivamos juntos se que sera " \
            "asi mi amor, espeo pronto poder decirte te amo al oido, " \
            "eres el amor de mi vida y siempre estare para ti amor")

        # Si responde no
        if no:
            st.error("XD, ash ya pues")
            st.write("querias ver que pasaba si ponias no verdad?")

    else:
        st.error("te voy a dormir amor, si no te cuerdas")
