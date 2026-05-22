from django.contrib import admin
from .models import Customer, Product, Cart, CartItem

class CartItemInline(admin.TabularInline):
    model = CartItem
    extra = 1

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ['name', 'phone', 'email']
    search_fields = ['name']  
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'price', 'stock']
    search_fields = ['name']  

@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ['id', 'customer', 'status', 'total_items', 'created_at']
    search_fields = ['customer__name']  
    list_filter = ['status']  
    inlines = [CartItemInline]
    
    def total_items(self, obj):
        return obj.total_items()
    total_items.short_description = "Кол-во товаров"

@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display = ['cart', 'product', 'quantity']