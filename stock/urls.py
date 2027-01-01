from django.urls import path
from . import views

urlpatterns = [
    path('in/', views.StockInView.as_view(), name= 'stock-in'),
    path('out/', views.StockOutView.as_view(), name='stock-out'),
    path('movements/', views.StockMovementApiView.as_view(), name=('stock-movements')),
]