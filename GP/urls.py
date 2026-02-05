from django.contrib import admin
from django.urls import path, include
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView,
    SpectacularRedocView,
)
from django.conf.urls.static import static
from django.conf import settings

from user.apis import MyTokenObtainLoginView

urlpatterns = [
    path("admin/", admin.site.urls),
    #path("api/common/auth/login/", MyTokenObtainLoginView.as_view(), name="login"),
    #path("api/common/auth/regisrer/", SpectacularAPIView.as_view(), name="login"),

    path("api/user/v1/", include("user.urls"), name="users"),
    path('api/', include('summarizer.urls')),

]
drf_urlpatterns = [
    # YOUR PATTERNS
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    # Optional UI:
    path(
        "api/docs/",
        SpectacularSwaggerView.as_view(url_name="schema"),
        name="swagger-ui",
    ),
    path(
        "api/schema/redoc/",
        SpectacularRedocView.as_view(url_name="schema"),
        name="redoc",
    ),
]

urlpatterns = urlpatterns + drf_urlpatterns

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
