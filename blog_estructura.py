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

st.set_page_config(
    page_title="Fandom The Office", page_icon="📄", layout="wide"
)

### Cargamos nuestras bases de datos
# Base de datos de los episodios
df_episodios = pd.read_excel("Data_episodios.xlsx")
# Base de datos de los personajes
df_personajes = pd.read_excel("Data_personajes.xlsx")

### TÍTULO DEL BLOG
st.title("Blog hecho por fans de The Office")
st.markdown("---")


### MENU HORIZONTAL
# Elegimos el menú horizontal para hacerlo más parecido al softward de una computadroa clásica, propia de la estética de la serie.
opciones = option_menu(
    menu_title="¡Bienvenido oficinista! Selecciona una sección: ", 
    options=['Buscador de capítulos', 'Temporadas', 'Ratings', '¿Qué personaje de The Office soy?'], 
      # link de repositorio de iconos: https://icons.getbootstrap.com 
      # Default index = primera sección en mostar   
    icons=['star-fill','star-fill', 'star-fill', 'star-fill'], 
    menu_icon="cast", default_index=0, orientation="horizontal")

### SECCIÓN 1: Buscador de capitulos

if opciones == 'Buscador de capítulos':
    st.markdown("<h1 style='text-align: center; font-size: 50 px; color: black'>Buscador de capítulos</h1>", unsafe_allow_html=True)

    lista_titulos = df_episodios["Título"].dropna().unique().tolist()
    capitulo_seleccionado = st.selectbox(
        "Selecciona o escribe el nombre de un capítulo:", lista_titulos
    )

    if capitulo_seleccionado:
        # Filtrar la fila del capítulo elegido
        info = Data_episodios[
            Data_episodios["Título"] == capitulo_seleccionado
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
            #link_blooper = str(info["Bloopers"])
            #if link_blooper.startswith("http"):
                #st.link_button("🎬 Ver Bloopers en YouTube", link_blooper)
            #else:
                #st.caption("No hay enlace de bloopers disponible para este capítulo.")




    # Alumno a
    #col1, col2 = st.columns(2)
    
    #col1.image(" ", caption='Ellie', width=300)

    #texto = """
    #Aquí escribe una presentación creativa sobre ti.
    #¿Quién eres? 
    #¿De dónde eres? 
    #¿Qué estudias?
    #¿Qué te gusta de tu carrera? 
    #¿Qué te gustaría hacer en el futuro?
    #¿Qué te gusta hacer en tu tiempo libre?
    #"""
    #col2.markdown(f"<div style='text-align: justify; font-size: 15px;'>{texto}</div>", unsafe_allow_html=True)

    # Alumno b
    #col1, col2 = st.columns(2)
    
    #texto_2 = """
    #Aquí escribe una presentación creativa sobre ti.
    #¿Quién eres? 
    #¿De dónde eres? 
    #¿Qué estudias? 
    #¿Qué te gusta de tu carrera? 
    #¿Qué te gustaría hacer en el futuro? 
    #¿Qué te gusta hacer en tu tiempo libre?
    #"""
    #col1.markdown(f"<div style='text-align: justify; font-size: 15px;'>{texto_2}</div>", unsafe_allow_html=True)
    
    #col2.image(" ", caption='Ellie', width=300)
    
elif  opciones == 'Experiencia':

    st.markdown("<h1 style='text-align: center; font-size: 50 px; color: black'>Nombre a la sección de experiencia 💻</h1>", unsafe_allow_html=True)

    # Alumno a
    texto_3 = """
    Aquí escribe tu experiencia aprendiendo a programar. 
    ¿Cómo te sentiste al principio? 
    ¿Qué te ha enseñado la programación? 
    ¿Qué te gusta de programar? 
    ¿Qué te gustaría hacer con la programación en el futuro?
    """
    st.markdown(f"<div style='text-align: justify; font-size: 18px;'>{texto_3}</div>", unsafe_allow_html=True)
    
    # Formato YouTube
    st.subheader("🎥 Título apropiado video 1")
    st.video("https://www.youtube.com/watch?v=X_Z7d04x9-E")
    
    # Formato Google Drive
    st.subheader("🎥 Título apropiado video 2")

    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:  
        st.link_button("🎥 Texto del botón",
                       "https://drive.google.com/file/d/1REvRXSu3GuGD73w8j44135MkRiezd0gP/view?usp=drive_link",
                       use_container_width=True
            )

    # Alumno b
    texto_4 = """
    Aquí escribe tu experiencia aprendiendo a programar. 
    ¿Cómo te sentiste al principio?
    ¿Qué te ha enseñado la programación?
    ¿Qué te gusta de programar? 
    ¿Qué te gustaría hacer con la programación en el futuro?
    """
    st.markdown(f"<div style='text-align: justify; font-size: 18px;'>{texto_4}</div>", unsafe_allow_html=True)
        
    # Formato YouTube
    st.subheader("🎥 Título apropiado video 1")
    st.video("https://www.youtube.com/watch?v=X_Z7d04x9-E")
        
    # Formato Google Drive
    st.subheader("🎥 Título apropiado video 2")
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:  
        st.link_button("🎥 Texto del botón",
                       "https://drive.google.com/file/d/1REvRXSu3GuGD73w8j44135MkRiezd0gP/view?usp=drive_link",
                       use_container_width=True
             )
            
else:

    st.markdown("<h1 style='text-align: center;font-size: 50 px; color: black'>Nombre a la sección</h1>", unsafe_allow_html=True)
    
    # Aquí todos los integrantes deben poner sus 3 gráficos y su mapa en la lista 
    # y aumentar la estructura condicional como sea necesaria
    graficos = ['Gráfico_1', 'Gráfico_2', 'Mapa_1'] 
    grafico_seleccionado = st.selectbox('Selecciona un gráfico', graficos)
    
    if grafico_seleccionado == 'Gráfico_1':
        st.subheader("📊 Gráfico 1: Lenguas aisladas")
        texto_5 = """
        Interpretación del Gráfico 1
        """
        st.markdown(f"<div style='text-align: justify; font-size: 18px;'>{texto_5}</div>", unsafe_allow_html=True)

        col1, col2, col3 = st.columns([1, 7, 1])
        with col2:
                st.image("aisladas_base_datos.png", width=800)

    elif grafico_seleccionado == 'Gráfico_2':
        st.subheader("📊 Gráfico 2: Familias lingüísticas")
        texto_6 = """
        Interpretación del Gráfico 2
        """
        st.markdown(f"<div style='text-align: justify; font-size: 18px;'>{texto_6}</div>", unsafe_allow_html=True)
    
        col1, col2, col3 = st.columns([1, 7, 1])
        with col2:
            st.image("lengua_familia_GB.png", width=800)
    
    else:
        st.subheader("🗺️ Mapa 1: Distribución geográfica")
        texto_7 = """
        Interpretación del mapa
        """
        st.markdown(f"<div style='text-align: justify; font-size: 18px;'>{texto_7}</div>", unsafe_allow_html=True)
            
        with open("mapa.html", "r", encoding="utf-8") as mapa:
                html_content = mapa.read()
    
        components.html(html_content,height=600)
    
