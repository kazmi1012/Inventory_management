from django.contrib import admin
from .models import Category, Product

# Register your models here.
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['id', 'product_name','sku', 'price','available_stock']
    list_filter =['category']
    search_fields = ['name', 'sku']


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['id','name' ]
