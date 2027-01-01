from django.shortcuts import render
from rest_framework import generics
from . models import StockMovement
from . serializer import StockMovementSerializer
from rest_framework.permissions import IsAuthenticated

# Create your views here.
class StockInView(generics.CreateAPIView):
    queryset = StockMovement.objects.all()
    serializer_class = StockMovementSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self,serializer):

        serializer.save(
            created_by = self.request.user,
            movement_type = StockMovement.IN
            )

class StockOutView(generics.CreateAPIView):
    queryset = StockMovement.objects.all()
    serializer_class = StockMovementSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(
            created_by = self.request.user,
            movement_type = StockMovement.OUT
        )


class StockMovementApiView(generics.ListAPIView):
    queryset = StockMovement.objects.select_related(
        'product', 'created_by').order_by('-created_at')
    
    serializer_class = StockMovementSerializer
    permission_classes = [IsAuthenticated]