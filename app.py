import streamlit as st

st.set_page_config(
    page_title="Centro de Bots - Sourcing",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ====== ESTILOS PERSONALIZADOS KÄRCHER ======
st.markdown("""
    <style>
        .main {
            background-color: #F2F2F2;
        }
        .css-18e3th9 {
            background-color: #FFFFFF;
        }
        .stButton > button {
            background-color: #FFD400;
            color: black;
            font-weight: bold;
            border-radius: 8px;
            padding: 0.5em 1em;
            border: none;
        }
        .stButton > button:hover {
            background-color: #e5bf00;
            color: black;
        }
    </style>
""", unsafe_allow_html=True)

# ====== SIDEBAR CON LOGO ======
st.sidebar.image("https://upload.wikimedia.org/wikipedia/commons/thumb/4/44/Karcher_Logo.svg/2560px-Karcher_Logo.svg.png", width=200)
st.sidebar.markdown("## Menú de navegación")

canal = st.sidebar.radio("Selecciona un canal:", ["#sourcing", "#governance"])

# ====== CONTENIDO PRINCIPAL ======
st.title("🤖 Centro de Automatización de Bots")
st.markdown("Automatiza tareas clave de *sourcing* y *governance* en SAP desde esta interfaz.")

st.markdown("---")

# ====== CANAL: SOURCING ======
if canal == "#sourcing":
    st.subheader("📦 Crear Info Record")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        proveedor = st.text_input("Proveedor")

    with col2:
        material = st.text_input("Material")

    with col3:
        planta = st.selectbox("Planta", ["US32", "US31", "US6C"])

    with col4:
        precio = st.number_input("Precio unitario", min_value=0.0, step=0.01)

    st.markdown(" ")
    ejecutar = st.button("🚀 Ejecutar bot de creación")

    if ejecutar:
        st.success("✅ Bot ejecutado correctamente (simulado)")

# ====== CANAL: GOVERNANCE ======
elif canal == "#governance":
    st.subheader("⚙️ Actualizar tiempos de entrega")

    archivo = st.file_uploader("📎 Sube archivo CSV", type=["csv"])

    if st.button("🚀 Ejecutar bot de actualización"):
        if archivo:
            st.success("✅ Bot ejecutado con archivo cargado (simulado)")
        else:
            st.warning("⚠️ Por favor, sube un archivo antes de ejecutar.")
