class ScoutAgent:
    def __init__(self, memory):
        self.memory = memory

    def find_talent(self, skill_query):
        """Cerca nel database chi possiede la competenza richiesta."""
        results = self.memory.search_skills(skill_query)
        if results:
            return f"Ho trovato {len(results)} colleghi con competenze in '{skill_query}':\n" + \
                   "\n".join([f"- {p['name']} ({p['location']}): {', '.join(p['skills'])}" for p in results])
        else:
            return f"Nessun esperto trovato internamente per '{skill_query}'. Potrebbe essere necessario formazione o scouting esterno."
