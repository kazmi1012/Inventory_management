from .models import StockMovement
from rest_framework import serializers
from django.db import transaction
from products.models import Product 



class StockMovementSerializer(serializers.ModelSerializer):
    class Meta:
        model = StockMovement
        fields =[
            'id',
            'movement_type',
            'product',
            'notes',
            'quantity',
            'created_at',
            'created_by'
        ]
        read_only_fields=[
            'id',
            'movement_type',
            'created_at',
            'created_by'

        ]

    def validated_quantity(self,value):
        if value <= 0:
            raise serializers.ValidationError("Quantity should be greater then Zero")

    def create(self, validated_data):

        product = validated_data['product']
        movement_type = validated_data['movement_type']
        quantity = validated_data['quantity']


        with transaction.atomic():

            product = Product.objects.select_for_update().get(pk=product.pk)
            if movement_type == StockMovement.OUT:
                if quantity > product.available_stock:

                    raise serializers.ValidationError(" Not Enough Stock available as requested")

            movement = StockMovement.objects.create(**validated_data)
            return movement



