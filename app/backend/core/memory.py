import json
import os
from datetime import datetime

class KnowledgeBase:
    def __init__(self):
        self.db_path = "app/data/skills_db.json"
        self._init_db()

    def _init_db(self):
        if not os.path.exists(self.db_path):
            # Dati iniziali simulati
            initial_data = [
                {"id": 1, "name": "Mario Rossi", "location": "Milano", "skills": ["Python", "Chimica Organica", "HPLC"], "project": "Green Pharma"},
                {"id": 2, "name": "Li Wei", "location": "Singapore", "skills": ["Data Analysis", "Python", "Spettroscopia"], "project": "AI Molecolare"}
            ]
            with open(self.db_path, 'w') as f:
                json.dump(initial_data, f, indent=4)

    def search_skills(self, query_skill):
        with open(self.db_path, 'r') as f:
            data = json.load(f)
        # Ricerca semplice (in produzione qui andrebbe una ricerca vettoriale/semantica)
        results = [p for p in data if any(query_skill.lower() in s.lower() for s in p['skills'])]
        return results

    def add_profile_from_doc(self, profile_data):
        with open(self.db_path, 'r') as f:
            data = json.load(f)
        data.append(profile_data)
        with open(self.db_path, 'w') as f:
            json.dump(data, f, indent=4)
        return True
