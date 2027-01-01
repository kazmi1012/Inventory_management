from django.contrib import admin
from .models import StockMovement
# Register your models here.

@admin.register(StockMovement)
class AdminStockMovement(admin.ModelAdmin):
    list_display= ['id','product', 'movement_type','quantity', 'created_by', 'created_at']
    list_filter =['movement_type', 'created_by']
    search_fields = ['product','id']
    readonly_fields = ['created_at']
       
       
    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False