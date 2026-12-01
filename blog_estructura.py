# python -m venv .venv
# pip install Streamlit
# pip install streamlit_option_menu
# pip install streamlit.components.v1
# python -m streamlit hello
# python -m streamlit run PC4_duo.py

#import streamlit as st
#from streamlit_option_menu import option_menu
#import streamlit.components.v1 as components
#import pandas as pd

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

import pandas as pd
import streamlit as st

# Configuración básica de la página
st.set_page_config(
    page_title="The Office - Blog & Enciclopedia", page_icon="🏢", layout="wide"
)

# --- CARGA DE BASES DE DATOS ---
# Usamos @st.cache_data para que la página cargue rápido y no lea el Excel en cada clic


@st.cache_data
def cargar_capitulos():
    # Cambia 'datos_the_office.xlsx' por el nombre exacto de tu archivo (o usa pd.read_csv si es .csv)
    df = pd.read_excel("datos_the_office.xlsx")
    # Limpiamos espacios accidentales en los nombres de las columnas
    df.columns = df.columns.str.strip()
    return df


@st.cache_data
def cargar_personajes():
    # Asegúrate de que este Excel tenga al menos las columnas: 'Personaje', 'Codigo', 'Descripcion' (opcional) e 'Imagen' (opcional)
    df_pers = pd.read_excel("personajes.xlsx")
    df_pers.columns = df_pers.columns.str.strip()
    return df_pers


try:
    df_capitulos = cargar_capitulos()
except Exception as e:
    st.error(
        f"No se pudo cargar la base de datos de capítulos. Revisa el nombre del archivo. Error: {e}"
    )
    st.stop()

# --- MENÚ LATERAL (NAVEGACIÓN) ---
st.sidebar.title("📂 Menú de Navegación")
seccion = st.sidebar.radio(
    "Ir a la sección:",
    [
        "Buscador de capítulos",
        "Temporadas",
        "Ratings",
        "Qué personaje de The Office soy",
    ],
)

st.title("🏢 Dunder Mifflin: Blog Oficial de The Office")
st.markdown("---")

# ==============================================================================
# SECCIÓN 1: BUSCADOR DE CAPÍTULOS
# ==============================================================================
if seccion == "Buscador de capítulos":
    st.header("🔍 Buscador de Capítulos")

    # Filtro por texto o selector desplegable
    lista_titulos = df_capitulos["Título"].dropna().unique().tolist()
    capitulo_seleccionado = st.selectbox(
        "Selecciona o escribe el nombre de un capítulo:", lista_titulos
    )

    if capitulo_seleccionado:
        # Filtrar la fila del capítulo elegido
        info = df_capitulos[
            df_capitulos["Título"] == capitulo_seleccionado
        ].iloc[0]

        col1, col2 = st.columns([1, 2])

        with col1:
            # Mostrar imagen de portada
            url_foto = str(info["Fotos de portada"])
            if url_foto.startswith("http"):
                st.image(url_foto, use_container_width=True)
            else:
                st.info("Imagen de portada no disponible.")

        with col2:
            st.subheader(f"{info['Título']}")
            st.write(f"**Temporada:** {info['Temporada']}")
            st.write(f"**Duración:** {info['Duración_min']} minutos")
            st.write(f"**Fecha de emisión:** {info['Emision']}")
            st.write(f"**Rating IMDb:** ⭐ {info['Ratings']} ({info['Votos']} votos)")

            st.markdown("**Sinopsis:**")
            st.write(info["Sinopsis"])

            # Invitados (si existen)
            if pd.notna(info["Invitados"]) and str(info["Invitados"]).strip() != "":
                st.write(f"**Invitados especiales:** {info['Invitados']}")

            # Escenas destacadas
            if (
                pd.notna(info["Escenas destacadas"])
                and str(info["Escenas destacadas"]).strip() != ""
            ):
                st.write(f"**Escenas destacadas:** {info['Escenas destacadas']}")

            # Link de Bloopers
            link_blooper = str(info["Bloopers"])
            if link_blooper.startswith("http"):
                st.link_button("🎬 Ver Bloopers en YouTube", link_blooper)
            else:
                st.caption("No hay enlace de bloopers disponible para este capítulo.")


# ==============================================================================
# SECCIÓN 2: TEMPORADAS
# ==============================================================================
elif seccion == "Temporadas":
    st.header("📺 Guía por Temporadas")

    temporadas_disponibles = sorted(
        df_capitulos["Temporada"].dropna().unique().tolist()
    )
    temp_elegida = st.selectbox(
        "Elige una temporada:", temporadas_disponibles
    )

    # Filtrar capítulos de esa temporada
    df_temp = df_capitulos[df_capitulos["Temporada"] == temp_elegida]

    # Calcular duración total
    duracion_total_min = df_temp["Duración_min"].sum()
    horas = int(duracion_total_min // 60)
    minutos_restantes = int(duracion_total_min % 60)

    # Mostrar métricas resumidas
    col_m1, col_m2 = st.columns(2)
    col_m1.metric("Total de capítulos", len(df_temp))
    col_m2.metric(
        "Duración total de la temporada",
        f"{int(duracion_total_min)} min ({horas}h {minutos_restantes}m)",
    )

    st.subheader(f"Listado de capítulos - Temporada {temp_elegida}")
    # Mostramos una tabla limpia con las columnas principales de la temporada
    columnas_mostrar = [
        "Título",
        "Duración_min",
        "Emision",
        "Ratings",
        "Sinopsis",
    ]
    st.dataframe(
        df_temp[columnas_mostrar].reset_index(drop=True),
        use_container_width=True,
    )


# ==============================================================================
# SECCIÓN 3: RATINGS
# ==============================================================================
elif seccion == "Ratings":
    st.header("⭐ Top 10 Capítulos con Mejor Rating")

    # Ordenar de mayor a menor según la columna 'Ratings' y tomar los 10 primeros
    top_10 = (
        df_capitulos.sort_values(by="Ratings", ascending=False)
        .head(10)
        .reset_index(drop=True)
    )
    # Ajustar el índice para que empiece en 1 en lugar de 0
    top_10.index = top_10.index + 1

    st.subheader("Cuadro de los 10 mejores episodios")
    columnas_top = [
        "Título",
        "Temporada",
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
            caption="Top capítulos con mayor rating",
            use_container_width=True,
        )
    except FileNotFoundError:
        st.warning(
            "No se encontró el archivo 'grafico_ratings.jpg'. Asegúrate de subirlo a GitHub en la misma carpeta que app.py."
        )


# ==============================================================================
# SECCIÓN 4: QUÉ PERSONAJE DE THE OFFICE SOY
# ==============================================================================
elif seccion == "Qué personaje de The Office soy":
    st.header("🧠 Test: ¿Qué personaje de The Office eres?")
    st.write(
        "Responde estas 4 preguntas para descubrir qué empleado de Dunder Mifflin coincide contigo."
    )

    with st.form("cuestionario_personaje"):
        # Pregunta 1
        p1 = st.radio(
            "1. En una reunión de trabajo interminable, tú prefieres:",
            [
                "A: Hacer bromas o distraer a tus compañeros",
                "B: Tomar notas rigurosas y seguir las reglas al pie de la letra",
            ],
        )

        # Pregunta 2
        p2 = st.radio(
            "2. Si surge un problema urgente en la oficina, ¿cómo reaccionas?",
            [
                "A: Entras en pánico o haces un drama gigante",
                "B: Mantienes la calma y buscas la salida más lógica",
            ],
        )

        # Pregunta 3
        p3 = st.radio(
            "3. ¿Cómo describirías tu ambición profesional?",
            [
                "A: Quiero ser el jefe y tener el control absoluto",
                "B: Solo quiero cumplir mi horario, cobrar e irme a casa",
            ],
        )

        # Pregunta 4
        p4 = st.radio(
            "4. En tu tiempo libre dentro de la oficina:",
            [
                "A: Socializas con todo el mundo en la cocina",
                "B: Prefieres estar en tu escritorio sin que nadie te moleste",
            ],
        )

        boton_enviar = st.form_submit_button("Descubrir mi personaje")

    if boton_enviar:
        # Extraer la primera letra ('A' o 'B') de cada respuesta y unirlas en una variable
        letra_1 = p1[0]
        letra_2 = p2[0]
        letra_3 = p3[0]
        letra_4 = p4[0]

        codigo_usuario = letra_1 + letra_2 + letra_3 + letra_4
        st.info(f"Tu combinación obtenida es: **{codigo_usuario}**")

        try:
            df_personajes = cargar_personajes()
            # Aseguramos que la columna de código esté en mayúsculas y sin espacios
            df_personajes["Codigo"] = (
                df_personajes["Codigo"].astype(str).str.strip().str.upper()
            )

            # Filtrar personajes cuya configuración de 4 letras coincida con codigo_usuario
            coincidencias = df_personajes[
                df_personajes["Codigo"] == codigo_usuario
            ]

            if not coincidencias.empty:
                st.success("¡Encontramos tu coincidencia en Dunder Mifflin!")
                for _, row in coincidencias.iterrows():
                    st.subheader(f"🎉 Eres: {row['Personaje']}")
                    if "Descripcion" in row and pd.notna(row["Descripcion"]):
                        st.write(row["Descripcion"])
                    if "Imagen" in row and str(row["Imagen"]).startswith(
                        "http"
                    ):
                        st.image(row["Imagen"], width=300)
            else:
                st.warning(
                    f"Ningún personaje en la base de datos tiene asignada exactamente la combinación {codigo_usuario}."
                )

        except Exception as e:
            st.error(
                f"Error al leer la base de datos de personajes ('personajes.xlsx'). Verifica que tenga una columna llamada 'Personaje' y otra llamada 'Codigo'. Detalle: {e}"
            )
