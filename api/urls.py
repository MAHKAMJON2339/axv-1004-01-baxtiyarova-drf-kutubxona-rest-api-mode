# Loyiha: DRF Kutubxona REST API (Model, Serializer, ViewSet)
# Muallif: Baxtiyarova Shahrizoda Ixtiyarovna (1004-guruh, 10-sinf)
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import BookViewSet, RegisterView

router = DefaultRouter()
router.register(r"books", BookViewSet, basename="books")

urlpatterns = [
    path("auth/register/", RegisterView.as_view(), name="api-register"),
    path("", include(router.urls)),
]
