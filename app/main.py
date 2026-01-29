import streamlit as st
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.backend.core.orchestrator import AgentOrchestrator

st.set_page_config(page_title="HR Knowledge Agent", layout="wide")

# Inizializzazione Orchestratore (Caricherà la chiave da solo)
if 'orchestrator' not in st.session_state:
    st.session_state.orchestrator = AgentOrchestrator()

# --- SIDEBAR ---
with st.sidebar:
    st.header("🔌 Stato Sistema")
    
    # Check visivo dello stato della chiave
    if st.session_state.orchestrator.llm_client:
        st.success("AI Online (Groq Connected)")
    else:
        st.error("AI Offline (Key mancante)")
        st.caption("Verifica il file .env")

    st.header("👤 Utente")
    st.info("Dr. Ricercatore (Milano)")
    
    st.markdown("---")
    if st.button("Pulisci Chat"):
        st.session_state.messages = []
        st.rerun()

# --- MAIN INTERFACE ---
st.title("🧠 Sistema Valorizzazione Conoscenza")

col1, col2 = st.columns([2, 1])

# COLONNA DI DESTRA: UPLOAD
with col2:
    st.subheader("📄 Ingestione Documenti")
    uploaded_file = st.file_uploader("Upload CV/Report", type=['pdf', 'txt'])
    
    if uploaded_file is not None:
        if st.button("Analizza Documento"):
            with st.spinner('Analisi semantica in corso...'):
                response = st.session_state.orchestrator.handle_document_upload(uploaded_file)
                if "ERRORE" in response:
                    st.error(response)
                else:
                    st.success("Completato!")
                    st.write(response)

# COLONNA DI SINISTRA: CHAT
with col1:
    st.subheader("💬 Assistente HR")
    
    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    if prompt := st.chat_input("Es: 'Cerco esperti di idrogeno per un nuovo progetto'"):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            with st.spinner('Thinking...'):
                response = st.session_state.orchestrator.handle_chat_query(prompt)
                st.markdown(response)
        
        st.session_state.messages.append({"role": "assistant", "content": response})
