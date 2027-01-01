from django.db import models
from django.db.models import Sum, Q
from django.db.models.functions import Coalesce

# Create your models here.

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name

    
class Product(models.Model):

    product_name = models.CharField(max_length=150)
    sku = models.CharField(max_length=150, unique=True)
    description = models.TextField(max_length=250, null = True)
    created_at = models.DateTimeField(auto_now_add=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.ForeignKey(Category, related_name='products', on_delete=models.CASCADE)
    minimum_stock = models.PositiveIntegerField(default=0)

    @property
    def stock_summary(self):
        movements = self.movements.aggregate(
            total_in = Coalesce(
                Sum('quantity', filter=Q(movement_type = 'IN')),0
            ),
            total_out= Coalesce(
                Sum("quantity", filter=Q(movement_type = 'OUT')), 0
            )
        )
        return {
            'total_stock_in' : movements['total_in'],
            'total_stock_out': movements['total_out'],
            "available_stock": movements['total_in']-movements['total_out']
            }
    
    @property
    def available_stock(self):
        return self.stock_summary['available_stock']

    def __str__(self):
        return self.product_name