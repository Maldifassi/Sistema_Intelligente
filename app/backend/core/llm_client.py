import os
from groq import Groq
import json

class GroqClient:
    def __init__(self, api_key):
        self.client = Groq(api_key=api_key)
        # Usiamo Llama3-70b per alta precisione, o 8b per velocità
        self.model = "llama-3.3-70b-versatile" 

    def extract_skills(self, text):
        """Chiede all'LLM di estrarre competenze strutturate dal testo."""
        prompt = f"""
        Sei un HR Expert AI. Analizza il seguente testo estratto da un documento (CV o Report Tecnico).
        Estrai una lista di competenze tecniche (Hard Skills) e competenze trasversali (Soft Skills).
        
        Regole:
        1. Restituisci SOLO un array JSON di stringhe. Nessun altro testo.
        2. Sii specifico (es. non solo "Programmazione", ma "Python" o "React").
        3. Se il testo non contiene competenze, restituisci [].

        Testo:
        {text[:4000]} 
        """
        
        try:
            chat_completion = self.client.chat.completions.create(
                messages=[{"role": "user", "content": prompt}],
                model=self.model,
                temperature=0.1, # Bassa temperatura per output deterministico
            )
            response_content = chat_completion.choices[0].message.content
            # Pulizia base per assicurarsi che sia JSON
            start = response_content.find('[')
            end = response_content.rfind(']') + 1
            return json.loads(response_content[start:end])
        except Exception as e:
            return [f"Errore parsing AI: {str(e)}"]

    def analyze_synergy(self, query, profiles):
        """Chiede all'LLM di trovare connessioni tra la richiesta e i profili trovati."""
        profiles_str = json.dumps(profiles, indent=2)
        prompt = f"""
        Sei un Agente 'Connector' aziendale. 
        L'utente cerca: "{query}".
        Ho trovato questi profili nel database:
        {profiles_str}

        Il tuo compito:
        Analizza i profili rispetto alla richiesta. Spiega PERCHÉ queste persone sono rilevanti e suggerisci come potrebbero collaborare.
        Sii sintetico, professionale e diretto.
        """

        try:
            chat_completion = self.client.chat.completions.create(
                messages=[{"role": "user", "content": prompt}],
                model=self.model,
                temperature=0.5,
            )
            return chat_completion.choices[0].message.content
        except Exception as e:
            return "Non sono riuscito a generare un'analisi di sinergia al momento."
