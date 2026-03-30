from rest_framework.routers import DefaultRouter
from .views import IdeaViewSet

router = DefaultRouter()
router.register('', IdeaViewSet)

urlpatterns = router.urls