class CriticAgent:
    def validate(self, data):
        """Verifica la coerenza dei dati estratti o trovati."""
        # Logica simulata: controlla se ci sono dati mancanti
        if not data:
            return False, "Dati vuoti."
        return True, "Validazione passata."
