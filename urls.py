# Loyiha: DRF Kutubxona REST API (Model, Serializer, ViewSet)
# Muallif: Baxtiyarova Shahrizoda Ixtiyarovna (1004-guruh, 10-sinf)

from rest_framework.routers import DefaultRouter
from .views import BookViewSet

router = DefaultRouter()
router.register(r"books", BookViewSet, basename="book")
urlpatterns = router.urls
