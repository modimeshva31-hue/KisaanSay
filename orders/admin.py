from django.contrib import admin
from .models import Order, OrderItem


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'user',
        'full_name',
        'total_amount',
        'status',
        'payment_method',
        'payment_status',
        'created_at'
    )

    list_filter = (
        'status',
        'payment_method',
        'payment_status'
    )

    search_fields = ('full_name', 'phone', 'user__username')

    inlines = [OrderItemInline]


@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'order',
        'product_name',
        'price',
        'quantity'
    )