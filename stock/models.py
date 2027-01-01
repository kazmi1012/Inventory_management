from django.db import models
from products.models import Product
from django.conf import settings

# Create your models here.
class StockMovement(models.Model):

    IN = 'IN'
    OUT = 'OUT'
    movement_choices = [(IN,'Stock In'), (OUT, 'Stock Out')]

    product = models.ForeignKey(Product, on_delete=models.PROTECT, related_name="movements")
    movement_type = models.CharField(max_length=3, choices=movement_choices)
    notes = models.TextField(null=True)
    quantity=models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name='stock_movement',
        null= True
    )

   

    def __str__(self):
        return f"{'self.movement_type'} - {self.quantity} x {self.product.product_name}"
   

