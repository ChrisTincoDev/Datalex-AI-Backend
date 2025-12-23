from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Document
from .serializers import DocumentSerializer
from model.llama_client import generate_response
from rag.query import query_rag
from rag.vectorstore import create_vectorstore_from_pdf
import os
import re

UPLOAD_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "uploaded_files")
os.makedirs(UPLOAD_DIR, exist_ok=True)

# Preguntas hardcodeadas (ejemplo)
HARDCODED_QA = {
    "hola": {
        "type": "text",
        "response": "Hola, soy el asistente interno de Soltrak. ¿En qué puedo ayudarte?"
    },
    "mrr": {
        "type": "metric",
        "key": "monthly recurring revenue"
    },
    "monthly recurring revenue": {
        "type": "metric",
        "key": "monthly recurring revenue"
    },
    "customer acquisition cost": {
        "type": "metric",
        "key": "customer acquisition cost"
    },
    "cac": {
        "type": "metric",
        "key": "customer acquisition cost"
    },
    "churn rate": {
        "type": "metric",
        "key": "churn rate"
    },
    "churn": {
        "type": "metric",
        "key": "churn rate"
    },
    "net revenue retention": {
    "type": "metric",
    "key": "net revenue retention"
    },
    "nrr": {
        "type": "metric",
        "key": "net revenue retention"
    }
}

# Chat con RAG + Web
@api_view(["POST"])
def chat(request):
    user_message = request.data.get("message", "").strip()
    normalized = re.sub(r"[^\w\s]", "", user_message.lower()).strip()

    # 1️⃣ Hardcoded
    for key, value in HARDCODED_QA.items():
        pattern = rf"\b{re.escape(key)}\b"
        if re.search(pattern, normalized):
            return Response(value)


    # 2️⃣ RAG
    context = query_rag(user_message)

    if context:
        response = generate_response(
            question=user_message,
            context=context
        )
        return Response({"response": response})


    # 3️⃣ FALLBACK (NO ENCONTRADO)
    return Response({
    "response": "No tengo información sobre eso en los documentos de la empresa."
    })

# Subir documentos
@api_view(["POST"])
def upload_document(request):
    file = request.FILES.get("file")
    if not file:
        return Response({"error": "No se subió ningún archivo"}, status=400)
    
    doc = Document.objects.create(title=file.name, file=file)
    return Response({"filename": doc.title})
