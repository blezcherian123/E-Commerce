from django.contrib import admin
from .models import Customer


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ['name', 'phone', 'user', 'delete_status', 'created_at']
    list_filter = ['delete_status', 'created_at']
    search_fields = ['name', 'phone', 'address']
    ordering = ['-created_at']
