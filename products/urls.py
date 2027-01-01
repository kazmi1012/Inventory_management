from django.urls import path
from rest_framework.routers import DefaultRouter

from .views import ProductViewSet

router = DefaultRouter()
router.register('products', ProductViewSet)
urlpatterns = router.urls



# urlpatterns = [
#     path('product/', views.ProductView.as_view())
# ]