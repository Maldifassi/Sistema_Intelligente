import PyPDF2
import io

class ParserAgent:
    def __init__(self, llm_client=None):
        self.llm = llm_client

    def process(self, uploaded_file):
        """Estrae testo e usa Groq per capire le competenze."""
        text = ""
        try:
            # Estrazione testo grezzo
            if uploaded_file.type == "application/pdf":
                pdf_reader = PyPDF2.PdfReader(uploaded_file)
                for page in pdf_reader.pages:
                    text += page.extract_text()
            else:
                stringio = io.StringIO(uploaded_file.getvalue().decode("utf-8"))
                text = stringio.read()
            
            # INTELLIGENZA ARTIFICIALE (Groq)
            extracted_skills = []
            if self.llm:
                extracted_skills = self.llm.extract_skills(text)
            else:
                extracted_skills = ["LLM non configurato. Inserisci API Key."]

            return {
                "status": "success",
                "extracted_text_preview": text[:200] + "...",
                "inferred_skills": extracted_skills,
                "filename": uploaded_file.name
            }
        except Exception as e:
            return {"status": "error", "message": str(e)}
