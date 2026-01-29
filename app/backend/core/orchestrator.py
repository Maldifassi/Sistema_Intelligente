import os
from dotenv import load_dotenv
from app.backend.core.memory import KnowledgeBase
from app.backend.core.llm_client import GroqClient
from app.backend.agents.parser_agent import ParserAgent
from app.backend.agents.scout_agent import ScoutAgent
from app.backend.agents.critic_agent import CriticAgent
from app.backend.agents.connector_agent import ConnectorAgent

# Carica le variabili d'ambiente dal file .env
load_dotenv()

class AgentOrchestrator:
    def __init__(self):
        self.memory = KnowledgeBase()
        
        # Recupera la chiave dall'ambiente
        api_key = os.getenv("GROQ_API_KEY")
        
        if api_key:
            self.llm_client = GroqClient(api_key)
            print("✅ API Key Groq caricata correttamente dal .env")
        else:
            self.llm_client = None
            print("⚠️ ATTENZIONE: Nessuna API Key trovata nel file .env")
        
        # Inizializza gli agenti
        self.parser = ParserAgent(self.llm_client)
        self.scout = ScoutAgent(self.memory)
        self.critic = CriticAgent()
        self.connector = ConnectorAgent(self.llm_client)

    def handle_document_upload(self, file):
        if not self.llm_client:
            return "⚠️ ERRORE CONFIGURAZIONE: API Key mancante nel file .env. Crea un file .env con GROQ_API_KEY=..."

        result = self.parser.process(file)
        
        valid, msg = self.critic.validate(result)
        if not valid:
            return f"Errore validazione documento: {msg}"
            
        new_profile = {
            "id": 99, 
            "name": "Nuovo Profilo (da Doc)", 
            "location": "Sconosciuta", 
            "skills": result['inferred_skills'],
            "project": "Pending"
        }
        self.memory.add_profile_from_doc(new_profile)
        
        return f"✅ Documento elaborato.\nCompetenze estratte: {result['inferred_skills']}"

    def handle_chat_query(self, query):
        scout_response = self.scout.find_talent(query)
        raw_results = self.memory.search_skills(query)
        
        connector_note = ""
        if raw_results and self.llm_client:
            connector_note = self.connector.suggest_collaboration(query, raw_results)
        elif not self.llm_client:
            connector_note = "\n\n(⚠️ Analisi sinergie disabilitata: API Key mancante)"
            
        return scout_response + connector_note
