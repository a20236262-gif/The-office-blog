# ==========================================
#          IMPORTAMOS LIBRERIAS
# ==========================================

# Importamos Streamlit con el alias st para construir la interfaz
import streamlit as st
# Importamos option_menu para menús interactivos
from streamlit_option_menu import option_menu
# Importamos components.v1 para insertar bloques HTML/embebidos
import streamlit.components.v1 as components
# Importamos pandas con el alias pd para manipular tablas y archivos CSV/Excel
import pandas as pd

# ==========================================
#            CARGA DE DATOS
# ==========================================

# Base de datos de los episodios  ----------------
# Guardamos en caché el resultado para evitar leer el archivo en cada recarga
@st.cache_data
# Definimos la función cargar_episodios
def cargar_episodios():
    # Leemos Data_episodios.csv y lo almacenamos en el DataFrame df
    df = pd.read_csv("Data_episodios.csv")
    # Limpiamos espacios ocultos al inicio o final de los encabezados
    df.columns = df.columns.str.strip()
    # Devolvemos el DataFrame df con los episodios cargados
    return df
# repetimos el proceso para cada base de datos en excel o csv

# Base de datos de los personajes -----------------
@st.cache_data
def cargar_personajes():
    df = pd.read_excel("Data_personajes.xlsx")
    df.columns = df.columns.str.strip()
    return df

# Base de datos de los bloopers por temporada -----
@st.cache_data
def cargar_bloopers():
    df = pd.read_csv("Data_bloopers.csv")
    df.columns = df.columns.str.strip()
    return df

# Base datos de los momentos musicales ------------
@st.cache_data
def cargar_musical():
    df = pd.read_csv("Data_musical.csv")
    df.columns = df.columns.str.strip()
    return df

# Base de datos de las plataformas en que está la serie -----
@st.cache_data
def cargar_plataformas():
    df = pd.read_csv("Data_plataformas.csv")
    df.columns = df.columns.str.strip()
    return df

# Carga inicial verificando que los archivos existan
# Iniciamos un bloque try para capturar posibles errores al cargar los datos
try:
    # Cargamos cada tabla y la guardamos
    df_episodios = cargar_episodios()
    df_personajes = cargar_personajes()
    df_bloopers = cargar_bloopers()
    df_musical = cargar_musical()
    df_plataformas = cargar_plataformas()
# Capturamos cualquier error que ocurra durante la carga
except Exception as e:
    st.error(
        # Capturamos cualquier error que ocurra durante la carga
        f"Error al cargar los archivos de datos. Verifica que estén subidos en GitHub con ese nombre exacto. Detalle: {e}"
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
    # Definimos la lista de secciones disponibles en la navegación
    options=['Buscador de capítulos', 'Guía de temporadas', 'Ratings', '¿Qué personaje de The Office soy?'],  
    # Asignamos los íconos correspondientes a cada sección del menú
    # link de repositorio de iconos: https://icons.getbootstrap.com 
    icons=['search','star-fill', 'graph-up-arrow', 'person-vcard-fill'], 
    # Default index = primera sección en mostar  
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
        # Definimos lo que leera el ususario en el buscador un f'string
        # y llamando a las columnas con slicing
        lambda row: f"T{int(row['Temporada'])} E{int(row['Episodio'])} - {row['Título']}",
         # axis=1 para que la operación recorra a lo largo de la fila
        axis=1
    )

    # Extraemos los valores únicos de la columna Etiqueta y los convertimos en una lista
    lista_opciones = df_validos["Etiqueta"].unique().tolist()
    # Creamos un cuadro desplegable interactivo para elegir un capítulo 
    # y guardamos la selección en capitulo_elegido
    capitulo_elegido = st.selectbox(
        "Busca y selecciona un capítulo:", lista_opciones
    )
    # Filtramos la fila que coincide con la etiqueta elegida y tomamos el primer registro
    if capitulo_elegido:
        info = df_validos[df_validos["Etiqueta"] == capitulo_elegido].iloc[0]
        
# Resultado de la busqueda -----------------------------------   
        
        # Dividimos el espacio de la pantalla en dos columnas: col1 y col2
        # Establecemos los tamaños de las columnas en proporción de 1.5 y 2
        col1, col2 = st.columns([1.5, 2])
    
    # Columna 1: Imagen ---------------------------------
        with col1:
            # En la primera columna mostramos la imagen de portada del capítulo
            # recuperamos la imagen de la columna de la base de datos
            # Convertimos el url a texto y eliminamos espacios en blanco
            url_imagen = str(info["Fotos de portada"]).strip()
            # Verificamos si el enlace empieza con http para confirmar que es una URL válida
            if url_imagen.startswith("http"):
                # Mostramos la imagen ajustándola al ancho de la columna
                st.image(url_imagen, use_container_width=True)
            # Ejecutamos esta alternativa si no contamos con un enlace válido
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
            st.write(f"**Fecha de emisión:** {info['Emisión']}")
            st.write(f"**Duración:** {info['Duración_min']} minutos")
            # En la 5ta fila irá el subtítulo "Sinopsis"
            st.markdown("**Sinopsis:**")
            # Y por separado, en la 6ta fila el contenido de la columna sinopsis de la base de datos.
            st.write(info["Sinopsis"])
            
            # Escena Destacada ---------------------------------
            # si es en la base de datos, dicha fila cuenta con contenido en la columna "Escenas destacadas"
            # un link muestrará un botón, si es texto lo muestra directo)
            if (
                # Comprobamos que el campo "Escenas destacadas" esté presente en el episodio
                "Escenas destacadas" in info
                and pd.notna(info["Escenas destacadas"])
            ):
                # Convertimos el url a texto y eliminamos espacios en blanco
                escena = str(info["Escenas destacadas"]).strip()
                # Comprobamos si el contenido comienza con "http" para validar que sea un enlace
                if escena.startswith("http"):
                    # # Mostramos el subtítulo en negrita para la sección de escenas destacadas
                    st.markdown("**🎬 Escenas Destacadas:**")
                    # Mostramos el video con un ancho fijo de 360 píxeles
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
    
    # Obtenemos las temporadas únicas (9) de df_episodios
    # eliminamos valores nulos, las convertimos a lista y las ordenamos
    temporadas = sorted(df_episodios["Temporada"].dropna().unique().tolist())
    # Mostramos un menú desplegable para elegir una temporada y guardamos la opción elegida
    temp_seleccionada = st.selectbox("Elige una temporada:", temporadas)

 # Filtramos la información ---------------------------
    # Ordenamos los episodios por temporada
    df_temp = df_episodios[
        # Comprobamos qué filas de la columna "Temporada" coinciden con temp_seleccionada
        df_episodios["Temporada"] == temp_seleccionada
    # Cerramos el filtro y ordenamos los resultados en orden ascendente según el número de "Episodio"
    ].sort_values(by="Episodio")

    # Calculamos la duración total de la temporada 
    # Sumamos todos los valores de la columna "Duración_min" de la temporada filtrada
    duracion_total = df_temp["Duración_min"].sum()
    # Para las horas, dividimos la duración total entre 60 con división entera
    horas = int(duracion_total // 60)
    # Para los minutos que no se contaron en las horas, calculamos el residuo y lo convertimos a entero
    minutos = int(duracion_total % 60)

 # Organizamos el espacio ----------------------------------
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
    # Subtitulo de la tabla
    st.subheader(f"Listado de capítulos - Temporada {temp_seleccionada}")
    
    # Contenido de la tabla
    # Contendrá el episodio, título, duración en minutos, rating, imagen.
    columnas_tabla = [
        "Episodio",
        "Título",
        "Duración_min",
        "Emisión",
        "Ratings",
        "Fotos de portada",
    ]
    # Estructura de la tabla
    st.dataframe(
        # Seleccionamos solo las columnas definidas
        df_temp[columnas_tabla].reset_index(drop=True),
        # altura de la tabla ajustada al contenido, para evitar desplazamiento vertical interno en la tabla
        height="content",
        # medida del alto de la fila de la tabla, para agrandar las imágenes
        row_height=90,
        # Configuramos la columna "Fotos de portada" para que muestre imágenes en lugar de texto o enlaces
        column_config={
        "Fotos de portada": st.column_config.ImageColumn(
            # Definimos el encabezado visible de esta columna como "Portada"
            "Portada",
            help="Imagen de portada del capítulo",
            # Asignamos un ancho mediano para las miniaturas de portada
            width="medium"
        ),
    },
    # Hacemos que la tabla ocupe todo el ancho disponible del contenedor
    use_container_width=True,
    # ocultamos los índices de las filas
    hide_index=True,
)
# Sección de links --------------------------
    # Dibujamos una línea divisoria
    st.divider()
    # Creamos dos columnas paralelas para ambas secciones
    col_musical, col_bloopers = st.columns(2)

    # Sección: Momento musical ---------------
    with col_musical:
        # Establecemos el encabezado
        st.markdown("### 🎵 Momento musical")
        # Filtramos los registros de df_musical que corresponden a la temporada elegida
        musical_temp = df_musical[df_musical["Temporada"] == temp_seleccionada]

        if not musical_temp.empty:
            # Recorremos cada fila encontrada en musical_temp ignorando el índice
            for _, fila_m in musical_temp.iterrows():
                # Abrimos la asignación condicional para obtener el nombre de la canción
                nombre_cancion = (
                    str(fila_m["Nombre"]).strip()
                    # Comprobamos que la columna "Nombre" exista
                    if "Nombre" in fila_m and pd.notna(fila_m["Nombre"])
                    else "Sin nombre"
                )
                # Mostramos el nombre de la canción en negrita dentro de la columna musical
                st.write(f"**Nombre:** {nombre_cancion}")
    
                # Verificamos si la columna "Canción" existe en la fila
                if "Canción" in fila_m and pd.notna(fila_m["Canción"]):
                    cancion_url = str(fila_m["Canción"]).strip()
                    # Comprobamos si el enlace comienza con "http"
                    if cancion_url.startswith("http"):
                        # Reproducimos el video de la canción con un ancho de 340 píxeles
                        st.video(cancion_url, width=340)
        else:
            st.info("No hay momentos musicales registrados para esta temporada.")

    # Sección: Bloopers ---------------------
    with col_bloopers:
        # Establecemos el encabezado
        st.markdown("### 🎬 Bloopers")
        # Filtramos los registros de df_bloopers que corresponden a la temporada elegida
        bloopers_temp = df_bloopers[df_bloopers["Temporada"] == temp_seleccionada]

        # Repetimos el proceso de la sección anterior
        if not bloopers_temp.empty:
            for _, fila_b in bloopers_temp.iterrows():
                descripcion = (
                    str(fila_b["¿Qué podrás ver?"]).strip()
                    if "¿Qué podrás ver?" in fila_b and pd.notna(fila_b["¿Qué podrás ver?"])
                    else " "
                )
                st.write(f"**¿Qué podrás ver?:** {descripcion}")
                
                if "Link de los bloopers" in fila_b and pd.notna(fila_b["Link de los bloopers"]):
                    blooper_url = str(fila_b["Link de los bloopers"]).strip()
                    if blooper_url.startswith("http"):
                        st.video(blooper_url, width=340)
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
        # Ordenamos df_episodios según la columna "Ratings" de mayor a menor
        df_episodios.sort_values(by="Ratings", ascending=False)
        # solo mostramos los 10 con mayor rating
        .head(10)
        # Reiniciamos el índice del DataFrame y descartamos el índice anterior
        .reset_index(drop=True)
    )
    # Numeración del 1 al 10
    # Sumamos 1 a cada índice para que la numeración empiece en 1 en lugar de 0
    top_10.index = top_10.index + 1


 # Creamos una tabla ------------------------------------------
    
    # Contenido de la tabla
    # Contendrá la Temporada, Episodio, Título, Ratings, Votos, Emisión,
    st.subheader("Top 10 capítulos con más rating")
    columnas_top = [
        "Temporada",
        "Episodio",
        "Título",
        "Ratings",
        "Votos",
        "Emisión",
    ]
    # Mostramos una tabla interactiva
    st.dataframe(
        # Seleccionamos las columnas definidas en columnas_top
        top_10[columnas_top].reset_index(drop=True),
        # Ajustamos la altura de la tabla al contenido
        height="content",
        # Hacemos que la tabla ocupe todo el ancho disponible
        use_container_width=True,
        # Ocultamos la columna de índices en la visualización de la tabla
        hide_index=True,
    )
 
 # Gráfico del top 10 en rating -----------------------------
    st.subheader("⭐ Gráfico del top 10")
    try:
        # adaptamos el tamaño del gráfico con columnas
        # para que sea proporcional dependiendo del tamaño de pantalla de cualquier dispositivo
        col1, col2, col3 = st.columns([1, 5, 1])
        # la columna 2, la central, será la que albergue el gráfico
        with col2:
            st.image(
                # evocamos el nombre del gráfico guardado como imagen, generado en colab
                "grafico_ratings.jpg",
                # añadimos un texto que explique el gráfico
                caption="Gráfico de los 10 capítulos con más ratings a lo largo de la serie The Office.",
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
 
 # Test --------------------------------------------------------
    
# Creamos diccionarios de cada pregunta 
    # estos contendran las dos opciones de respuesta (key) y su equivalente en mbti (valor)
    # Creamos un diccionario para la primera pregunta
    dict_p1 = {
        "Obtengo energía de la interacción social y el entorno externo.": "E",
        "Prefiero mantenerme en grupos pequeños y aprecio los momentos de reflexión e introspección.": "I",
    }
    # Creamos un diccionario para la segunda pregunta
    dict_p2 = {
        "A los hechos concretos, detalles y mi experiencia directa.": "S",
        "A los patrones, conceptos abstractos y posibilidades futuras.": "N",
    }
    # Creamos un diccionario para la tercera pregunta
    dict_p3 = {
        "La lógica, el análisis objetivo y la consistencia.": "T",
        "Los valores personales, la empatía y el impacto en los demás.": "F",
    }
    # Creamos un diccionario para la cuarta pregunta
    dict_p4 = {
        "Con estructura, planificación y cierre.": "J",
        "Con flexibilidad, espontaneidad y manteniendo las opciones abiertas.": "P",
    }
    
# Desarrollamos las preguntas del test
    with st.form("form_personaje"):
        # Mostramos la primera pregunta como botones de opción y guardamos la respuesta
        p1 = st.radio(
            # Planteamos la pregunta
            "1. ¿En qué espacio estás más cómodo y sientes que recargas tus energías?",
            # Convertimos las claves de dict_p1 en una lista como opciones seleccionables
            list(dict_p1.keys()),
        )
        # Mostramos la segunda pregunta como botones de opción y guardamos la respuesta
        p2 = st.radio(
            # Planteamos la pregunta
            "2. ¿A qué recursos prestas más atención para obtener información de la realidad?",
            # Convertimos las claves de dict_p2 en una lista como opciones seleccionables
            list(dict_p2.keys()),
        )
        # Mostramos la tercera pregunta como botones de opción y guardamos la respuesta
        p3 = st.radio(
            # Planteamos la pregunta
            "3. ¿Qué priorizas cuando debes tomar decisiones?",
            # Convertimos las claves de dict_p3 en una lista como opciones seleccionables
            list(dict_p3.keys()),
        )
        # Mostramos la cuarta pregunta como botones de opción y guardamos la respuesta
        p4 = st.radio(
            # Planteamos la pregunta
            "4. ¿Cómo prefieres organizar tu vida?",
            # Convertimos las claves de dict_p4 en una lista como opciones seleccionables
            list(dict_p4.keys()),
        )

        enviar = st.form_submit_button("Ver mi resultado")
    
# Resultado del test --------------------------------------
    # MBTI usuario ----------------------
    # una vez enviado el formulario
    if enviar:
        # Construcción de la cadena mbti_usuario combinando las cuatro letras obtenidas
        # las letras son los valores del diccionario según cada respuesta
        mbti_usuario = (
            dict_p1[p1]
            + dict_p2[p2]
            + dict_p3[p3]
            + dict_p4[p4]
        )
        # Mostramos un cuadro informativo con el tipo MBTI resultante
        st.info(f"Tu tipo MBTI resultante es: **{mbti_usuario}**")

        try:
            # Cargamos los datos de personajes y creamos una copia para no alterar la caché original
            df_personajes = cargar_personajes().copy()

            # Limpiamos espacios y pasamos a mayúsculas la columna MBTI del Excel
            df_personajes["MBTI_limpio"] = (
            df_personajes["MBTI"].astype(str).str.strip().str.upper()
            )
            # Coincidencia con personajes ----------
            # Filtramos las filas de df_personajes cuyo MBTI coincide con mbti_usuario
            coincidencias = df_personajes[df_personajes["MBTI_limpio"] == mbti_usuario]

            # Mostramos un mensaje de éxito indicando cuántas coincidencias encontramos
            if not coincidencias.empty:
                st.success(f"¡Tienes coincidencia con {len(coincidencias)} personaje(s)!")
                # Recorremos cada fila de coincidencias
                for _, fila in coincidencias.iterrows():

    # Información del personaje coincidente -------------------------
                    # Dividimos el espacio en dos columnas con proporción 1 a 4 para imagen y datos
                    col_img, col_datos = st.columns([1, 4])
            # primera columna para la imagen
                    with col_img:
                        # Comprobamos que el campo Imagen no sea nulo
                        if pd.notna(fila["Imagen"]) and str(fila["Imagen"]).strip().startswith("http"):
                            # Mostramos la imagen del personaje ajustada al ancho de su columna
                            st.image(str(fila["Imagen"]).strip(), use_container_width=True)
                        else:
                            st.info("Sin imagen disponible.")
            # segunda columna para los datos
                    with col_datos:
                        # Convertimos los datos a texto y los guardamos
                        personaje = str(fila["Personaje"])
                        actor = str(fila["Actor"])
                        mbti = str(fila["MBTI"]).strip()
                        descripcion = str(fila["Descripción"]).strip() 
                    
                        # Agregamos texto con f'string
                        # Mostramos como subtítulo con un ícono: el nombre y su MBTI
                        st.subheader(f"👤 {personaje[:40]} ({mbti})")
                        # Mostramos los otros datos del personaje como texto 
                        # en negrita la categoría, y en texto el contenido
                        st.write(f"**Personaje:** {personaje}")
                        st.write(f"**Actor:** {actor}")
                        st.write(f"**MBTI:** {mbti}")
                        st.write(f"**Descripción:** {descripcion}")
                    # Dibujamos una línea divisoria entre cada personaje mostrado
                    st.divider()
            # Establecemos un texto en caso no se haya encontrado resultados
            # aunque en la base de datos nos aseguramos que estén los 16 tipos de personalidad del mbti
            else:
                st.warning(
                    f"No se encontró un personaje exacto con el código **{mbti_usuario}** en `Data_personajes.xlsx`."
                )
        # Capturamos cualquier excepción general que ocurra durante la búsqueda
        except Exception as e:
            st.error(f"Error al buscar el personaje en Data_personajes.xlsx: {e}")
