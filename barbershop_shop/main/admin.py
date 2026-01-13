from django.contrib import admin
from .models import Service, Product, Booking, Order, OrderItem


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ['name', 'price']
    search_fields = ['name']
    list_editable = ['price']
    exclude = ['description', 'duration']


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'price', 'stock', 'in_stock']
    search_fields = ['name']
    list_editable = ['price', 'stock']
    list_filter = ['stock']
    
    def in_stock(self, obj):
        return obj.in_stock
    in_stock.boolean = True


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ['subtotal']


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'total_amount', 'status', 'created_at']
    search_fields = ['name', 'email']
    list_filter = ['status', 'created_at']
    list_editable = ['status']
    readonly_fields = ['total_amount', 'created_at']
    inlines = [OrderItemInline]


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ['name', 'service', 'date', 'time', 'status', 'created_at']
    search_fields = ['name', 'email', 'service__name']
    list_filter = ['status', 'date', 'service']
    list_editable = ['status']
    readonly_fields = ['created_at']
    date_hierarchy = 'date'
