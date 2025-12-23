from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

@csrf_exempt
def health(request):
    return JsonResponse({"status": "Backend OK"})

@csrf_exempt
def chat_view(request):
    if request.method != "POST":
        return JsonResponse({"error": "Solo POST permitido"}, status=405)

    body = json.loads(request.body.decode("utf-8"))
    message = body.get("message", "")

    return JsonResponse({
        "response": f"Recibí tu mensaje: {message}"
    })
