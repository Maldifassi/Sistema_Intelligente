class ConnectorAgent:
    def __init__(self, llm_client=None):
        self.llm = llm_client

    def suggest_collaboration(self, user_query, found_profiles):
        """Usa Groq per suggerire collaborazioni strategiche."""
        if not found_profiles:
            return ""
            
        if self.llm:
            return "\n\n**🤖 Analisi dell'Agente Connector:**\n" + self.llm.analyze_synergy(user_query, found_profiles)
        
        return "\n(Configura Groq per avere l'analisi delle sinergie)"
