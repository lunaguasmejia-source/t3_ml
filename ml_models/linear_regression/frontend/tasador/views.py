import os

from django.shortcuts import render


def index(request):
    api_url = os.environ.get("BACKEND_URL", "http://127.0.0.1:8000").rstrip("/")
    return render(request, "tasador/index.html", {"api_url": api_url})
