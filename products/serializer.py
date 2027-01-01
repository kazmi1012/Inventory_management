from rest_framework import serializers
from . models import Product



class ProductSerializer(serializers.ModelSerializer):
    total_stock_in = serializers.ReadOnlyField(source='stock_summary.total_stock_in')
    total_stock_out = serializers.ReadOnlyField(source ='stock_summary.total_stock_out')
    available_stock = serializers.ReadOnlyField(source = 'stock_summary.available_stock')
    class Meta:
        model = Product 
        fields =[
            'id',
            'product_name',
            'sku',
            'description',
            'price',
            'category',
            'created_at',
            'total_stock_in',
            'total_stock_out',
            'available_stock',
            'minimum_stock'
        ]