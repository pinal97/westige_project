from django.contrib import admin
from .models import *
# Register your models here.
@admin.register(UserMaster)
class UserMasterAdmin(admin.ModelAdmin):
    list_display=["id","name","email","u_id","address","is_seller"]
    
    
@admin.register(Products)
class ProductsAdmin(admin.ModelAdmin):
    list_display=["p_id","p_name","p_description","p_quantity"]
    
@admin.register(CartAndWishlist)
class CartAndWishlistAdmin(admin.ModelAdmin):
    list_display=["user","product","quantity","status"]
    
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display=["id","c_name","c_description"]
    
@admin.register(OrederAddress)
class CategoryAdmin(admin.ModelAdmin):
    list_display=["name","nickname","phone","address","city","pincode"]
    
@admin.register(OrderItem)
class CategoryAdmin(admin.ModelAdmin):
    list_display=["product","quantity"]
    
@admin.register(Orders)
class CategoryAdmin(admin.ModelAdmin):
    list_display=["oreder_id","orderitem","user","orderaddress","payment_method","payment_status","order_date","order_deliver_date"]