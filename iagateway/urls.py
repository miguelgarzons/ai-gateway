from django.contrib import admin
from django.urls import path
from api.api import api   # <-- IMPORT CORRECTO

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", api.urls),
]
