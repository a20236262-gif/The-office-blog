# python -m venv .venv
# pip install Streamlit
# pip install streamlit_option_menu
# pip install streamlit.components.v1
# python -m streamlit hello
# python -m streamlit run PC4_duo.py

import streamlit as st
from streamlit_option_menu import option_menu
import streamlit.components.v1 as components
import pandas as pd

#st.set_page_config(
    #page_title="Fandom The Office", page_icon="📄", layout="wide"
#)

### Cargamos nuestras bases de datos
# Base de datos de los episodios
#df_episodios = pd.read_excel("Data_episodios.xlsx")
# Base de datos de los personajes
#df_personajes = pd.read_excel("Data_personajes.xlsx")

### TÍTULO DEL BLOG
#st.title("Blog hecho por fans de The Office")
#st.markdown("---")


### MENU HORIZONTAL
# Elegimos el menú horizontal para hacerlo más parecido al softward de una computadroa clásica, propia de la estética de la serie.
#opciones = option_menu(
    #menu_title="¡Bienvenido oficinista! Selecciona una sección: ", 
    #options=['Buscador de capítulos', 'Temporadas', 'Ratings', '¿Qué personaje de The Office soy?'], 
      # link de repositorio de iconos: https://icons.getbootstrap.com 
      # Default index = primera sección en mostar   
    #icons=['star-fill','star-fill', 'star-fill', 'star-fill'], 
    #menu_icon="cast", default_index=0, orientation="horizontal")

#import pandas as pd
#import streamlit as st

# Configuración de la página
#st.set_page_config(
    #page_title="The Office - Blog Oficial", page_icon="🏢", layout="wide"
#)

# --- FUNCIONES DE CARGA DE DATOS ---

@st.cache_data
def cargar_episodios():
    df = pd.read_csv("Data_episodios.csv")
    # Limpiamos espacios ocultos al inicio o final de los encabezados
    df.columns = df.columns.str.strip()
    return df
  
@st.cache_data
def cargar_personajes():
    df = pd.read_excel("Data_personajes.xlsx")
    df.columns = df.columns.str.strip()
    return df

# Carga inicial verificando que los archivos existan
try:
    df_episodios = cargar_episodios()
except Exception as e:
    st.error(
        f"Error al cargar 'Data_episodios.xlsx'. Verifica que esté subido en GitHub con ese nombre exacto. Detalle: {e}"
    )
    st.stop()

# ========================================
###    CONFIGURACIÓN DE LA PÁGINA 
# ========================================
# Establecemos el título de la página e ícono visible en la ventana de google
# Como queremos que la extensión del contenido sea en todo el espacio colocamos "Layout=wide"
st.set_page_config(
    page_title="The Office blog", page_icon="📄", layout="wide"
)

# TÍTULO
# Elegimos el título 
#st.title("The Office: Página web hecha por fans")
# El formato que viene por defercto
#st.markdown("---")
st.markdown(
    """
    <h1 style='text-align: center; font-size: 60 px; color: black; font-family: "Courier New", monospace;'>The Office: Página web hecha por fans</h1>
    """,
    unsafe_allow_html=True
)

### MENU HORIZONTAL
# Elegimos el menú horizontal para hacerlo más parecido al softward de una computadroa clásica, propia de la estética de la serie.
opciones = option_menu(
    menu_title="¡Bienvenido oficinista! Selecciona una sección: ", 
    options=['Buscador de capítulos', 'Temporadas', 'Ratings', '¿Qué personaje de The Office soy?'], 
      # link de repositorio de iconos: https://icons.getbootstrap.com 
      # Default index = primera sección en mostar   
    icons=['star-fill','star-fill', 'star-fill', 'star-fill'], 
    menu_icon="cast", default_index=0, orientation="horizontal")


# --- BARRA LATERAL (SIDEBAR) ---
#st.sidebar.title("📂 Menú del Blog")
#seccion = st.sidebar.radio(
    #"Selecciona una sección:",
    #[
        #"Buscador de capítulos",
        #"Temporadas",
        #"Ratings",
        #"Qué personaje de The Office soy",
    #],
#)



# ==============================================================================
# 1. BUSCADOR DE CAPÍTULOS
# ==============================================================================
if opciones == "Buscador de capítulos":
    st.header("🔍 Buscador de Capítulos")

    lista_titulos = df_episodios["Título"].dropna().unique().tolist()
    capitulo_elegido = st.selectbox(
        "Busca o selecciona un capítulo:", lista_titulos
    )

    if capitulo_elegido:
        info = df_episodios[df_episodios["Título"] == capitulo_elegido].iloc[0]

        col1, col2 = st.columns([1, 2])

        with col1:
            # Imagen de portada
            url_imagen = str(info["Fotos de portada"]).strip()
            if url_imagen.startswith("http"):
                st.image(url_imagen, use_container_width=True)
            else:
                st.info("Imagen de portada no disponible.")

        with col2:
            st.subheader(f"T{info['Temporada']} E{info['Capítulo']} - {info['Título']}")
            st.write(f"**Temporada:** {info['Temporada']} | **Capítulo:** {info['Capítulo']}")
            st.write(f"**Fecha de emisión:** {info['Emision']}")
            st.write(f"**Duración:** {info['Duración_min']} minutos")

            st.markdown("**Sinopsis:**")
            st.write(info["Sinopsis"])

            # Escenas destacadas (si es un link muestra botón, si es texto lo muestra directo)
            if (
                "Escenas destacadas" in info
                and pd.notna(info["Escenas destacadas"])
                and str(info["Escenas destacadas"]).strip() != ""
            ):
                escena = str(info["Escenas destacadas"]).strip()
                if escena.startswith("http"):
                    st.link_button("🎬 Ver Escenas Destacadas", escena)
                else:
                    st.write(f"**Escenas destacadas:** {escena}")

# ==============================================================================
# 2. TEMPORADAS
# ==============================================================================
elif opciones == "Temporadas":
    st.header("📺 Guía por Temporadas")

    temporadas = sorted(df_episodios["Temporada"].dropna().unique().tolist())
    temp_seleccionada = st.selectbox("Elige una temporada:", temporadas)

    # Filtramos y ordenamos por número de capítulo
    df_temp = df_episodios[
        df_episodios["Temporada"] == temp_seleccionada
    ].sort_values(by="Capítulo")

    # Cálculo de duración total de la temporada
    duracion_total = df_temp["Duración_min"].sum()
    horas = int(duracion_total // 60)
    minutos = int(duracion_total % 60)

    col_m1, col_m2 = st.columns(2)
    col_m1.metric("Cantidad de capítulos", len(df_temp))
    col_m2.metric(
        "Duración total de la temporada",
        f"{int(duracion_total)} min ({horas}h {minutos}m)",
    )

    st.subheader(f"Listado de capítulos - Temporada {temp_seleccionada}")
    columnas_tabla = [
        "Capítulo",
        "Título",
        "Duración_min",
        "Emision",
        "Ratings",
        "Sinopsis",
    ]
    st.dataframe(
        df_temp[columnas_tabla].reset_index(drop=True),
        use_container_width=True,
    )

# ==============================================================================
# 3. RATINGS
# ==============================================================================
elif opciones == "Ratings":
    st.header("⭐ Top 10 Capítulos con Mayor Rating")

    # Ordenamos descendentemente por Ratings y extraemos los 10 mejores
    top_10 = (
        df_episodios.sort_values(by="Ratings", ascending=False)
        .head(10)
        .reset_index(drop=True)
    )
    top_10.index = top_10.index + 1  # Numeración del 1 al 10

    st.subheader("Cuadro de los 10 mejores capítulos")
    columnas_top = [
        "Temporada",
        "Capítulo",
        "Título",
        "Ratings",
        "Votos",
        "Viewership",
        "Emision",
    ]
    st.table(top_10[columnas_top])

    st.subheader("📊 Gráfico de Ratings")
    try:
        st.image(
            "grafico_ratings.jpg",
            caption="Gráfico de los capítulos con más rating",
            use_container_width=True,
        )
    except FileNotFoundError:
        st.warning(
            "No se encontró 'grafico_ratings.jpg'. Súbelo a tu repositorio de GitHub junto a este código."
        )

# ==============================================================================
# 4. QUÉ PERSONAJE DE THE OFFICE SOY
# ==============================================================================
elif opciones == "¿Qué personaje de The Office soy?":
    st.header("🧠 ¿Qué personaje de The Office eres?")
    st.write(
        "Responde estas 4 preguntas para descubrir qué personaje coincide con tus respuestas."
    )

    with st.form("form_personaje"):
        p1 = st.radio(
            "1. En una reunión larga de oficina, tú prefieres:",
            [
                "A: Hacer bromas o distraer al resto",
                "B: Seguir las reglas y tomar notas seriamente",
            ],
        )

        p2 = st.radio(
            "2. Ante una crisis inesperada en el trabajo:",
            [
                "A: Entras en pánico o haces un drama",
                "B: Mantienes la calma y buscas una solución práctica",
            ],
        )

        p3 = st.radio(
            "3. Respecto a tu ambición laboral:",
            [
                "A: Quieres ser el jefe y tener el control",
                "B: Solo quieres cumplir tu horario e irte a casa",
            ],
        )

        p4 = st.radio(
            "4. En los descansos dentro de la oficina:",
            [
                "A: Te gusta socializar y chismear en la cocina",
                "B: Prefieres quedarte tranquilo en tu escritorio",
            ],
        )

        enviar = st.form_submit_button("Ver mi resultado")

    if enviar:
        # Guardamos cada letra en una variable y las unimos en una sola cadena de 4 letras
        r1 = p1[0]
        r2 = p2[0]
        r3 = p3[0]
        r4 = p4[0]
        respuesta_4_letras = r1 + r2 + r3 + r4

        st.info(f"Tu código de respuestas es: **{respuesta_4_letras}**")

        try:
            df_personajes = cargar_personajes()

            # Detectamos automáticamente la columna que contiene los códigos de 4 letras
            # (Funciona si la columna se llama 'Codigo', 'Código', 'Configuracion' o si es la segunda columna)
            col_codigo = None
            for col in df_personajes.columns:
                if col.lower() in [
                    "codigo",
                    "código",
                    "configuracion",
                    "configuración",
                    "letras",
                    "combinacion",
                ]:
                    col_codigo = col
                    break
            if col_codigo is None:
                col_codigo = df_personajes.columns[1]

            # Detectamos la columna del nombre del personaje
            col_nombre = None
            for col in df_personajes.columns:
                if col.lower() in ["personaje", "nombre", "character"]:
                    col_nombre = col
                    break
            if col_nombre is None:
                col_nombre = df_personajes.columns[0]

            # Normalizamos a mayúsculas y sin espacios para comparar sin fallos
            df_personajes[col_codigo] = (
                df_personajes[col_codigo].astype(str).str.strip().str.upper()
            )

            # Filtramos los personajes que coincidan con las 4 letras
            resultado = df_personajes[
                df_personajes[col_codigo] == respuesta_4_letras
            ]

            if not resultado.empty:
                st.success("¡Coincidencia encontrada!")
                for _, fila in resultado.iterrows():
                    st.subheader(f"🎉 Eres: {fila[col_nombre]}")
                    # Si tienes columnas extra como Descripción o Imagen en Data_personajes, también las muestra:
                    for extra_col in df_personajes.columns:
                        if extra_col not in [col_nombre, col_codigo] and pd.notna(
                            fila[extra_col]
                        ):
                            val = str(fila[extra_col]).strip()
                            if val.startswith("http"):
                                st.image(val, width=300)
                            else:
                                st.write(f"**{extra_col}:** {val}")
            else:
                st.warning(
                    f"No se encontraron personajes con la combinación '{respuesta_4_letras}' en Data_personajes.xlsx."
                )

        except Exception as e:
            st.error(
                f"Error al leer 'Data_personajes.xlsx'. Verifica que el archivo esté en GitHub. Detalle: {e}"
            )
