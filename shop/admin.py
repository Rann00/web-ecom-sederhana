from django.contrib import admin
from .models import Product, Category, CartItem, Order  # pastikan lengkap

admin.site.register(Product)
admin.site.register(Category)
admin.site.register(CartItem)
admin.site.register(Order)