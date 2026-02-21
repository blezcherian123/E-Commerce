from django.contrib import admin
from .models import Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['title', 'price', 'priority', 'delete_status', 'created_at']
    list_filter = ['delete_status', 'created_at']
    search_fields = ['title', 'description']
    ordering = ['-priority', '-created_at']
