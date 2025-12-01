"""
Sistema de Chat Automatizado para Yo Soy Bienestar - Interfaz Web
"""

import streamlit as st
import sys
import os

# Agregar el directorio actual al path para importar tu chatbot
sys.path.append(os.path.dirname(r'C:\Users\MoisesEugenioNavaMar\OneDrive - Black Plus\Documentos\GitHub\Chatbot\Despliegue'))

# Importar tu clase ChatBienestar (asegúrate de que esté en el mismo directorio)
from chat_bienestar import ChatBienestar  # Cambia 'tu_archivo_chatbot' por el nombre real de tu archivo

def inicializar_chatbot():
    """Inicializa y guarda el chatbot en session_state"""
    if 'chatbot' not in st.session_state:
        st.session_state.chatbot = ChatBienestar()
    if 'mensajes' not in st.session_state:
        st.session_state.mensajes = []
    if 'numero_verificado' not in st.session_state:
        st.session_state.numero_verificado = False

def mostrar_encabezado():
    """Muestra el encabezado de la aplicación"""
    st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        color: #1E88E5;
        text-align: center;
        margin-bottom: 2rem;
    }
    .chat-container {
        padding: 20px;
        border-radius: 10px;
        background-color: #f9f9f9;
    }
    .user-message {
        background-color: #E3F2FD;
        padding: 10px;
        border-radius: 10px;
        margin: 5px 0;
        text-align: right;
    }
    .bot-message {
        background-color: #F5F5F5;
        padding: 10px;
        border-radius: 10px;
        margin: 5px 0;
        text-align: left;
    }
    </style>
    """, unsafe_allow_html=True)
    
    st.markdown('<h1 class="main-header">🤖 ChatBot Yo Soy Bienestar</h1>', unsafe_allow_html=True)
    st.markdown("---")

def mostrar_historial_chat():
    """Muestra el historial de mensajes"""
    for mensaje in st.session_state.mensajes:
        if mensaje["rol"] == "usuario":
            st.markdown(f'<div class="user-message"><strong>Tú:</strong> {mensaje["contenido"]}</div>', unsafe_allow_html=True)
        else:
            st.markdown(f'<div class="bot-message"><strong>Bot:</strong> {mensaje["contenido"]}</div>', unsafe_allow_html=True)

def procesar_entrada_usuario(entrada_usuario):
    """Procesa la entrada del usuario y genera respuesta"""
    if entrada_usuario.strip():
        # Agregar mensaje del usuario al historial
        st.session_state.mensajes.append({"rol": "usuario", "contenido": entrada_usuario})
        
        # Obtener respuesta del chatbot
        respuesta = st.session_state.chatbot.procesar_mensaje(entrada_usuario)
        
        # Agregar respuesta del bot al historial
        st.session_state.mensajes.append({"rol": "bot", "contenido": respuesta})
        
        # Actualizar estado de verificación
        if st.session_state.chatbot.estado == st.session_state.chatbot.ESTADOS["MENU_PRINCIPAL"]:
            st.session_state.numero_verificado = True

def reiniciar_chat():
    """Reinicia la conversación"""
    st.session_state.chatbot = ChatBienestar()
    st.session_state.mensajes = []
    st.session_state.numero_verificado = False

def main():
    """Función principal de la aplicación Streamlit"""
    
    # Configurar página
    st.set_page_config(
        page_title="ChatBot Yo Soy Bienestar",
        page_icon="🤖",
        layout="wide"
    )
    
    # Inicializar chatbot
    inicializar_chatbot()
    
    # Mostrar encabezado
    mostrar_encabezado()
    
    # Crear dos columnas
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("### 💬 Conversación")
        
        # Mostrar historial de chat
        mostrar_historial_chat()
        
        # Input del usuario
        with st.form("chat_form", clear_on_submit=True):
            entrada_usuario = st.text_input(
                "Escribe tu mensaje:",
                placeholder="Escribe aquí tu mensaje...",
                key="input_usuario"
            )
            enviar = st.form_submit_button("Enviar 📤")
            
            if enviar and entrada_usuario:
                procesar_entrada_usuario(entrada_usuario)
                st.rerun()
    
    with col2:
        st.markdown("### ℹ️ Información")
        
        # Mostrar estado actual
        st.markdown("#### 📊 Estado del Chat")
        estado_actual = st.session_state.chatbot.estado
        estados_emoji = {
            "inicio": "🟡",
            "solicitar_numero": "🔵", 
            "menu_principal": "🟢",
            "solicitar_referencia": "🟣",
            "finalizado": "🔴"
        }
        
        emoji = estados_emoji.get(estado_actual, "⚪")
        st.write(f"{emoji} **Estado:** {estado_actual.replace('_', ' ').title()}")
        
        if st.session_state.numero_verificado:
            st.success("✅ Número verificado")
        
        # Botón para reiniciar chat
        if st.button("🔄 Reiniciar Conversación"):
            reiniciar_chat()
            st.rerun()
        
        # Instrucciones
        st.markdown("#### 📝 Instrucciones")
        st.markdown("""
        1. Comienza escribiendo **'Hola'**
        2. Proporciona tu **número telefónico** (10 dígitos)
        3. Selecciona una opción del menú
        4. Sigue las instrucciones del bot
        """)
        
        # Información de la API
        st.markdown("#### 🔗 Información API")
        st.info(f"URL Base: {st.session_state.chatbot.base_url}")
        st.info(f"Timeout: {st.session_state.chatbot.TIMEOUT_API} segundos")

if __name__ == "__main__":
    main()