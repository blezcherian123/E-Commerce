from django.contrib import admin
from .models import Cart, OrderedItem


class OrderedItemInline(admin.TabularInline):
    model = OrderedItem
    extra = 1


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ['owner', 'delete_status', 'created_at', 'updated_at']
    list_filter = ['delete_status', 'created_at']
    search_fields = ['owner__name']
    inlines = [OrderedItemInline]
    ordering = ['-created_at']


@admin.register(OrderedItem)
class OrderedItemAdmin(admin.ModelAdmin):
    list_display = ['cart', 'product', 'quantity']
    search_fields = ['product__title']
    ordering = ['-id']
