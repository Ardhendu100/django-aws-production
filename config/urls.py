from django.contrib import admin
from django.urls import include, path
from django.http import JsonResponse

def health(request):
    return JsonResponse({"status": "healthy", "service": "django-aws-production"})

urlpatterns = [
    path("admin/", admin.site.urls),
    path("health/", health),
    path("api/documents/", include("apps.documents.urls")),
]
