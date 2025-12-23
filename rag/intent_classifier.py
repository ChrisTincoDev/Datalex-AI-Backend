from model.llama_client import generate_response

def classify_intent(question: str) -> str:
    q = question.lower()

    if "gerencia" in q or "área" in q or "estructura" in q:
        return "estructura"

    if "quién es" in q or "responsable" in q or "jefe" in q:
        return "personas"

    return "empresa"

def is_full_listing(question: str) -> bool:
    q = question.lower()
    keywords = ["todas", "todos", "lista", "enumera", "mencióname", "complet"]
    return any(k in q for k in keywords)

def is_structural_list(question: str) -> bool:
    q = question.lower()
    return any(
        kw in q
        for kw in [
            "todas las gerencias",
            "gerencias de",
            "lista de gerencias",
            "estructura organizacional"
        ]
    )
