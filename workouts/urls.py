from django.urls import path
from .views import generate_video

urlpatterns = [
    path("generate-video/", generate_video),
]
