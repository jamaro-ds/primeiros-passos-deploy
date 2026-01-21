from django.contrib import admin
from django.urls import path, include
from core.views import home

from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView,
    SpectacularRedocView,
)

urlpatterns = [
    # Home (frontend)
    path("", home, name="home"),

    # Admin
    path("admin/", admin.site.urls),

    # API
    path("api/", include("core.urls")),

    # OpenAPI schema (JSON)
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),

    # Swagger UI
    path("docs/", SpectacularSwaggerView.as_view(url_name="schema"), name="swagger-ui"),

    # (Opcional) Redoc
    path("redoc/", SpectacularRedocView.as_view(url_name="schema"), name="redoc"),

    path("categorias/", include(("categorias.urls", "categorias"), namespace="categorias")),
    
    
    path("bens/", include(("bens.urls", "bens"), namespace="bens")),

    path('unidades/', include('unidades.urls')),
      # Verifique se esta linha existe
    path('salas/', include('salas.urls')),       # Verifique se esta linha existe
]


