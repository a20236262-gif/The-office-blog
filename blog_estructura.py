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

# ==========================================
#            CARGA DE DATOS
# ==========================================

# Base de datos de los episodios
@st.cache_data
def cargar_episodios():
    df = pd.read_csv("Data_episodios.csv")
    # Limpiamos espacios ocultos al inicio o final de los encabezados
    df.columns = df.columns.str.strip()
    return df

# Base de datos de los personajes  
@st.cache_data
def cargar_personajes():
    df = pd.read_excel("Data_personajes.xlsx")
    df.columns = df.columns.str.strip()
    return df

# Base de datos de los bloopers por temporada
@st.cache_data
def cargar_bloopers():
    df = pd.read_csv("Data_bloopers.csv")
    df.columns = df.columns.str.strip()
    return df

# Base datos de los momentos musicales
@st.cache_data
def cargar_musical():
    df = pd.read_csv("Data_musical.csv")
    df.columns = df.columns.str.strip()
    return df

# Base de datos de las plataformas en que está la serie
@st.cache_data
def cargar_plataformas():
    df = pd.read_csv("Data_plataformas.csv")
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
#      CONFIGURACIÓN DE LA PÁGINA 
# ========================================
# Establecemos el título de la página e ícono visible en la ventana de google
# Como queremos que la extensión del contenido sea en todo el espacio colocamos "Layout=wide"
# Buscamos los íconos en Bootstrap: https://icons.getbootstrap.com/
st.set_page_config(
    page_title="The Office blog", page_icon="📄", layout="wide"
)

# TÍTULO ------------------------------
# Elegimos el título "The Office: Página web hecha por fans" 
# Configuramos el formato con "markdown" para establecer una tipografía acorde a la serie "Courier New"
st.markdown(
    """
    <h1 style='text-align: center; font-size: 60 px; color: black; font-family: "Courier New", monospace;'>The Office: Página web hecha por fans</h1>
    """,
    unsafe_allow_html=True
)

# MENU HORIZONTAL ----------------------------
# Elegimos el menú horizontal para hacerlo más parecido al softward de una computadroa clásica, propia de la estética de la serie.
opciones = option_menu(
    menu_title="¡Bienvenido oficinista! Selecciona una sección: ", 
    options=['Buscador de capítulos', 'Guía de temporadas', 'Ratings', '¿Qué personaje de The Office soy?'], 
      # link de repositorio de iconos: https://icons.getbootstrap.com 
      # Default index = primera sección en mostar   
    icons=['search','star-fill', 'graph-up-arrow', 'person-vcard-fill'], 
    menu_icon="pc-display-horizontal", default_index=0, orientation="horizontal")


# ==============================================================================
# 1. BUSCADOR DE CAPÍTULOS
# ==============================================================================
 # Establecemos condicionales para cada sección, siendo la primera "Buscador de capítulos"
if opciones == "Buscador de capítulos":
    # Definimos las características estéticas del subtítulo de la primera sección con st.markdown:
       # etiqueta <h3> para definirlo como subtítulo pequeño
       # Estilo de la fuente "Courier New" por su similitud a la tipografía del logo de la serie.
    st.markdown(
        """<h3 style='font-family: "Courier New", monospace;'>🔍 Buscador de Capítulos</h3>""",
        unsafe_allow_html=True
    )
 # Buscador ------------------------------------- 
    # Filtramos filas válidas para evitar errores con valores vacíos
    df_validos = df_episodios.dropna(subset=["Título", "Temporada", "Episodio"]).copy()

    # Creamos una etiqueta con el formato T1 E1 - Título
    df_validos["Etiqueta"] = df_validos.apply(
        # axis=1 para que la operación recorra a lo largo de la fila
        lambda row: f"T{int(row['Temporada'])} E{int(row['Episodio'])} - {row['Título']}",
        axis=1
    )

    lista_opciones = df_validos["Etiqueta"].unique().tolist()
    capitulo_elegido = st.selectbox(
        "Busca y selecciona un capítulo:", lista_opciones
    )

    if capitulo_elegido:
        info = df_validos[df_validos["Etiqueta"] == capitulo_elegido].iloc[0]
        
    
    # Dividimos el espacio de la pantalla en dos columnas: col1 y col2
        # Establecemos los tamaños de las columnas en proporción de 1.5 y 2
        col1, col2 = st.columns([1.5, 2])
    
    # Columna 1: Imagen ---------------------------------
        with col1:
            # Imagen de portada
            # 
            url_imagen = str(info["Fotos de portada"]).strip()
            if url_imagen.startswith("http"):
                st.image(url_imagen, use_container_width=True)
            else:
                st.info("Imagen de portada no disponible.")
    # Columna 2: Información ---------------------------
        with col2:           
            # Establecemos dicha información en cada fila con f'string.
            # En la 1ra fila irá el título elegido, recogido de la columna ['Título'] con slicing
            # usamos la función st.title para que tenga un tamaño predominante
            st.title(f"{info['Título']}")
            # En la 2da fila irá la Temporada y Número de episodio
            # lo establecemos un sub-encabezado con Streamlit
            # Para que la información corresponda al capitulo elegido, evocamos por columnas: ['Temporada'] y ['Capítulo'] con slicing.
            st.subheader(f"Temporada {info['Temporada']} | Episodio{info['Episodio']}")
            # En la 3ra y 4ta fila irá la fecha de emisión y duración del episodio
            # usamos la función st.write para que tenga tamaño y formato de texto
            st.write(f"**Fecha de emisión:** {info['Emision']}")
            st.write(f"**Duración:** {info['Duración_min']} minutos")
            # En la 5ta fila irá el subtítulo "Sinopsis"
            st.markdown("**Sinopsis:**")
            # Y por separado, en la 6ta fila el contenido de la columna sinopsis de la base de datos.
            st.write(info["Sinopsis"])
            
            # Escena Destacada ---------------------------------
            # si es en la base de datos, dicha fila cuenta con contenido en la columna "Escenas destacadas"
            # un link muestrará un botón, si es texto lo muestra directo)
            if (
                "Escenas destacadas" in info
                and pd.notna(info["Escenas destacadas"])
            ):
                escena = str(info["Escenas destacadas"]).strip()
                if escena.startswith("http"):
                    st.markdown("**🎬 Escenas Destacadas:**")
                    st.video(escena, width=360)
                    
# ==============================================================================
# 2. GUÍA DE TEMPORADAS
# ==============================================================================
 # Establecemos condicionales para cada sección, siendo la segunda "Guía de temporadas"
elif opciones == "Guía de temporadas":
    # Definimos las características estéticas del subtítulo de la segunda sección con st.markdown:
       # etiqueta <h3> para definirlo como subtítulo pequeño
       # Estilo de la fuente "Courier New" por su similitud a la tipografía del logo de la serie.
    st.markdown(
        """<h3 style='font-family: "Courier New", monospace;'>⭐ Guía por Temporadas</h3>""",
        unsafe_allow_html=True
    )
 # Buscador -------------------------------------------     
    
    temporadas = sorted(df_episodios["Temporada"].dropna().unique().tolist())
    temp_seleccionada = st.selectbox("Elige una temporada:", temporadas)

 # Filtramos la información ---------------------------
    # Ordenamos los episodios por temporada
    df_temp = df_episodios[
        df_episodios["Temporada"] == temp_seleccionada
    ].sort_values(by="Episodio")

    # Calculamos la duración total de la temporada 
    duracion_total = df_temp["Duración_min"].sum()
    horas = int(duracion_total // 60)
    minutos = int(duracion_total % 60)

 # Organizamos el espacio -----------------------------
    # dividimos el ancho de la pantalla en dos columnas: col_1 y col_2
    col_1, col_2 = st.columns(2)
    # en col_1 colocamo un indicador (métrica) 
    # el cual indicará el texto "Cantidad de capítulos" y el conteo (len) de los capitulos 
    col_1.metric("Cantidad de capítulos", len(df_temp))
    # en col_2 colocamo un indicador (métrica) 
    # el cual indicará el texto "Duración total de la temporada" 
    # y la sumatoria previa de la duración en minutos (duracion_total) y horas (horas + minutos)
    col_2.metric(
        "Duración total de la temporada",
        f"{int(duracion_total)} min ({horas}h {minutos}m)",
    )
 
 # Creamos una tabla ---------------------------------------
    st.subheader(f"Listado de capítulos - Temporada {temp_seleccionada}")
    # Contenido de la tabla
    # Contendrá el episodio, título, duración en minutos, rating, imagen.
    columnas_tabla = [
        "Episodio",
        "Título",
        "Duración_min",
        "Emision",
        "Ratings",
        "Fotos de portada",
    ]
    st.dataframe(
        df_temp[columnas_tabla].reset_index(drop=True),
        # altura de la tabla ajustada al contenido, para evitar desplazamiento vertical interno en la tabla
        height="content",
        # medida del alto de la fila de la tabla, para agrandar las imágenes
        row_height=90,
        column_config={
        "Fotos de portada": st.column_config.ImageColumn(
            "Portada",
            help="Imagen de portada del capítulo",
            width="medium"
        ),
    },
    use_container_width=True,
    # ocultamos los índices de las filas
    hide_index=True,
)
 # ---
        # Función auxiliar para extraer el ID de YouTube y obtener su portada
                #def obtener_miniatura_youtube(url):
                    #if pd.isna(url):
                        #return None
                    #url_str = str(url).strip()
                    #if not url_str:
                        #return None

                    #match = re.search(
                        #r"(?:v=|/v/|/embed/|/shorts/|youtu\.be/)([A-Za-z0-9_-]{11})",
                        #url_str,
                    #)
                    #if match:
                        #video_id = match.group(1)
                        #return f"https://img.youtube.com/vi/{video_id}/hqdefault.jpg"
                    #return None

st.divider()

        # 1. Momento musical de la temporada (Data_musical)
        st.subheader(f"🎵 Momento musical - Temporada {temp_seleccionada}")
        musical_temp = df_musical[df_musical["Temporada"] == temp_seleccionada]

        if not musical_temp.empty:
            for _, fila_m in musical_temp.iterrows():
                col_m_img, col_m_info = st.columns([1, 2])
                with col_m_img:
                    miniatura_m = obtener_miniatura_youtube(fila_m.get("Canción"))
                    if miniatura_m:
                        st.image(miniatura_m, use_container_width=True)
                    else:
                        st.info("Sin portada de YouTube disponible.")
                with col_m_info:
                    nombre_cancion = (
                        str(fila_m["Nombre"]).strip()
                        if "Nombre" in fila_m and pd.notna(fila_m["Nombre"])
                        else "Sin nombre"
                    )
                    capitulo_m = (
                        str(fila_m["Capítulo"]).strip()
                        if "Capítulo" in fila_m and pd.notna(fila_m["Capítulo"])
                        else "Sin capítulo"
                    )
                    st.write(f"**Nombre:** {nombre_cancion}")
                    st.write(f"**Capítulo:** {capitulo_m}")
                    if (
                        "Canción" in fila_m
                        and pd.notna(fila_m["Canción"])
                        and str(fila_m["Canción"]).strip().startswith("http")
                    ):
                        st.link_button("Ver en YouTube", str(fila_m["Canción"]).strip())
        else:
            st.info("No hay momentos musicales registrados para esta temporada.")

        st.divider()

st.divider()

        # Momento musical de la temporada (Data_musical.csv)
        st.markdown("### 🎵 Momento musical")
        musical_temp = df_musical[df_musical["Temporada"] == temp_seleccionada]

        if not musical_temp.empty:
            for _, fila_m in musical_temp.iterrows():
                nombre_cancion = (
                    str(fila_m["Nombre"]).strip()
                    if "Nombre" in fila_m and pd.notna(fila_m["Nombre"])
                    else "Sin nombre"
                )
                capitulo_m = (
                    str(fila_m["Capítulo"]).strip()
                    if "Capítulo" in fila_m and pd.notna(fila_m["Capítulo"])
                    else "Sin capítulo"
                )
                st.write(f"**Nombre:** {nombre_cancion}")
                st.write(f"**Capítulo:** {capitulo_m}")

                if "Canción" in fila_m and pd.notna(fila_m["Canción"]):
                    cancion_url = str(fila_m["Canción"]).strip()
                    if cancion_url.startswith("http"):
                        st.video(cancion_url, width=360)
        else:
            st.info("No hay momentos musicales registrados para esta temporada.")

        st.divider()

        # Bloopers de la temporada (Data_bloopers.csv)
        st.markdown("### 🎬 Bloopers")
        bloopers_temp = df_bloopers[df_bloopers["Temporada"] == temp_seleccionada]

        if not bloopers_temp.empty:
            for _, fila_b in bloopers_temp.iterrows():
                if "Link de los bloopers" in fila_b and pd.notna(fila_b["Link de los bloopers"]):
                    blooper_url = str(fila_b["Link de los bloopers"]).strip()
                    if blooper_url.startswith("http"):
                        st.video(blooper_url, width=360)
        else:
            st.info("No hay bloopers registrados para esta temporada.")

# ==============================================================================
# 3. RATINGS
# ==============================================================================
# Establecemos condicionales para cada sección, siendo la tercera "Ratings"
elif opciones == "Ratings":
    # Definimos las características estéticas del subtítulo de la tercera sección con st.markdown:
       # etiqueta <h3> para definirlo como subtítulo pequeño
       # Estilo de la fuente "Courier New" por su similitud a la tipografía del logo de la serie.
    st.markdown(
        """<h3 style='font-family: "Courier New", monospace;'>📈 Capítulos con mayor Rating</h3>""",
        unsafe_allow_html=True
    )
 # Filtramos los datos del rating -------------------------------
    # Ordenamos descendentemente por Ratings y extraemos los 10 mejores
    top_10 = (
        df_episodios.sort_values(by="Ratings", ascending=False)
        # solo mostramos los 10 con mayor rating
        .head(10)
        .reset_index(drop=True)
    )
    top_10.index = top_10.index + 1  # Numeración del 1 al 10

 # Creamos una tabla ------------------------------------------
    st.subheader("Top 10 capítulos con más rating")
    columnas_top = [
        "Temporada",
        "Episodio",
        "Título",
        "Ratings",
        "Votos",
        "Emision",
    ]
    st.table(top_10[columnas_top])
 
 # Imagen de rating por temporada -----------------------------
    st.subheader("📊 Rating por temporada")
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
# Establecemos condicionales para cada sección, siendo la cuarta "¿Qué personaje de The Office soy?"
elif opciones == "¿Qué personaje de The Office soy?":
    # Definimos las características estéticas del subtítulo de la cuarta sección con st.markdown:
       # etiqueta <h3> para definirlo como subtítulo pequeño
       # Estilo de la fuente "Courier New" por su similitud a la tipografía del logo de la serie.
    st.markdown(
        """<h3 style='font-family: "Courier New", monospace;'>🪪 ¿Qué personaje de The Office soy?</h3>""",
        unsafe_allow_html=True
    )
    # Describimos en qué consiste el test
    # usamos la función st.write para que tenga tamaño y formato de texto
    st.write(
        """
        El siguiente test está basado en el Indicador de Tipo de Myers-Briggs (MBTI). 
        Este modelo clasifica la personalidad en 16 tipos distintos utilizando cuatro 
        pares de preferencias. Cada uno describe una forma fundamental en que te 
        orientas en el mundo: de dónde obtienes energía, cómo captas información, cómo 
        tomas decisiones y cómo organizas tu vida. No tomar el test de esta página web 
        como sustituto de una evaluación profesional.
        """
    )
 
 # Preguntas del test --------------------------------------------------------
    with st.form("form_personaje"):
        p1 = st.radio(
            "1. ¿En qué espacio estás más comodo y sientes que recargas tus energías?",
            [
                "(E): Obtengo energía de la intercacción social y el entorno externo.",
                "(I): Prefiero mantenerme en grupos pequeños y aprecio los momentos de reflexión e introspección.",
            ],
        )

        p2 = st.radio(
            "2. ¿A qué recursos prestas más atención para obtener información de la realidad?",
            [
                "(S): A los hechos concretos, detalles y mi experiencia directa.",
                "(N): A los patrones, conceptos abstractos y posibilidades futuras.",
            ],
        )

        p3 = st.radio(
            "3. ¿Qué priorizas cuando debes tomar decisiones?",
            [
                "(T): La lógica, el análisis objetivo y la consistencia.",
                "(F): Los valores personales, la empatía y el impacto en los demás.",
            ],
        )

        p4 = st.radio(
            "4. ¿Cómo prefieres organizar tu vida?",
            [
                "(J): Con estructura, planificación y cierre.",
                "(P): Con flexibilidad, espontaneidad y manteniendo las opciones abiertas.",
            ],
        )

        enviar = st.form_submit_button("Ver mi resultado")

    if enviar:
        # Extrae la letra dentro del paréntesis inicial de cada opción: "(E): ..." -> "E"
        r1 = p1.split(")")[0].replace("(", "").strip().upper()
        r2 = p2.split(")")[0].replace("(", "").strip().upper()
        r3 = p3.split(")")[0].replace("(", "").strip().upper()
        r4 = p4.split(")")[0].replace("(", "").strip().upper()

        mbti_usuario = r1 + r2 + r3 + r4
        st.info(f"Tu tipo MBTI resultante es: **{mbti_usuario}**")

        try:
            df_personajes = cargar_personajes().copy()

            # Limpiamos espacios y pasamos a mayúsculas la columna MBTI del Excel
            df_personajes["MBTI_limpio"] = (
            df_personajes["MBTI"].astype(str).str.strip().str.upper()
            )

            coincidencias = df_personajes[df_personajes["MBTI_limpio"] == mbti_usuario]

            if not coincidencias.empty:
                st.success(f"¡Tienes coincidencia con {len(coincidencias)} personaje(s)!")

                for _, fila in coincidencias.iterrows():
                    col_img, col_datos = st.columns([1, 4])

                    with col_img:
                        if pd.notna(fila["Imagen"]) and str(fila["Imagen"]).strip().startswith("http"):
                            st.image(str(fila["Imagen"]).strip(), use_container_width=True)
                        else:
                            st.info("Sin imagen disponible.")

                    with col_datos:
                        personaje = str(fila["Personaje"])
                        actor = str(fila["Actor"])
                        mbti = str(fila["MBTI"]).strip()
                        descripcion = str(fila["Descripción"]).strip() 
                    
                        # Agregamos texto con f'string
                        st.subheader(f"👤 {personaje[:40]} ({mbti})")
                        st.write(f"**Personaje:** {personaje}")
                        st.write(f"**Actor:** {actor}")
                        st.write(f"**MBTI:** {mbti}")
                        st.write(f"**Descripción:** {descripcion}")

                    st.divider()
            
            else:
                st.warning(
                    f"No se encontró un personaje exacto con el código **{mbti_usuario}** en `Data_personajes.xlsx`."
                )

        except Exception as e:
            st.error(f"Error al buscar el personaje en Data_personajes.xlsx: {e}")
