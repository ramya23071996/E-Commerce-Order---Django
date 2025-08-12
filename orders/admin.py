# orders/admin.py
from django.contrib import admin
from .models import Order

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("pk", "fullname", "email", "total_amount", "status", "created_at")
    list_filter = ("status",)
    search_fields = ("fullname", "email", "user__username")
