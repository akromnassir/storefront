from django.contrib import admin
from django.utils.html import format_html


from .models import (
    Product,
    Collection,
    Customer,
    Order,
    OrderItem,
    Cart,
    CartItem,
    Address,
    Promotion
)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = [
        'title',
        'unit_price',
        'inventory',            # ← add this line
        'inventory_status',     # colored indicator
        'collection',
        'is_active',
        'last_update'
    ]
    list_filter = ['collection', 'is_active', 'promotions']
    search_fields = ['title', 'description']
    list_editable = ['unit_price', 'inventory']     # now it's allowed
    list_per_page = 25
    date_hierarchy = 'last_update'
    readonly_fields = ['last_update']

    def inventory_status(self, obj):
        if obj.inventory == 0:
            color = 'red'
            text = 'Out of stock'
        elif obj.inventory < 5:
            color = 'orange'
            text = 'Low stock'
        else:
            color = 'green'
            text = 'In stock'
        return format_html('<span style="color: {};">{}</span>', color, text)

    inventory_status.short_description = 'Stock'


@admin.register(Collection)
class CollectionAdmin(admin.ModelAdmin):
    list_display = ['title', 'featured_product']
    search_fields = ['title']
    list_per_page = 15


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'customer', 'placed_at', 'payment_status']
    list_filter = ['payment_status']
    search_fields = ['customer__first_name', 'customer__last_name', 'customer__email']
    date_hierarchy = 'placed_at'
    list_per_page = 20


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ['first_name', 'last_name', 'email', 'phone', 'membership', 'created_at']
    list_filter = ['membership']
    search_fields = ['first_name', 'last_name', 'email', 'phone']
    date_hierarchy = 'created_at'
    list_per_page = 20


@admin.register(Promotion)
class PromotionAdmin(admin.ModelAdmin):
    list_display = ['description', 'discount', 'created_at']
    search_fields = ['description']
    list_per_page = 15


# Inline for OrderItems inside Order
class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 1
    fields = ['product', 'quantity', 'unit_price']
    readonly_fields = ['unit_price']


OrderAdmin.inlines = [OrderItemInline]


# Simple registration for the rest
admin.site.register(Cart)
admin.site.register(CartItem)
admin.site.register(Address)
admin.site.register(OrderItem)  # still register separately if you want standalone view