from django.contrib import admin
from django.urls import path
from django.http import JsonResponse

def home(request):
    if hasattr(request, "clerk_user") and request.clerk_user:
        return JsonResponse({"message": "Authenticated!", "user": request.clerk_user})
    return JsonResponse({"message": "Hello, guest!"})

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", home),
]
