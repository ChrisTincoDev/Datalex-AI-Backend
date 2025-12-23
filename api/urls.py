from django.urls import path
from .views import chat, upload_document

urlpatterns = [
    path("chat/", chat, name="chat"),
    path("upload/", upload_document, name="upload_document"),
]
