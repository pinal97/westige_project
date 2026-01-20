from typing import Iterable
from django.db import models
from .managers import *
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
import random
from django.core.validators import MinValueValidator,MaxValueValidator
from decimal import Decimal
import datetime

class UserMaster(AbstractBaseUser,PermissionsMixin):
    name= models.CharField(max_length=100)
    email=models.EmailField(unique=True)
    password=models.CharField(null=False)
    u_id=models.CharField(max_length=250)
    address= models.CharField(max_length=250)
    is_seller=models.BooleanField(default=False)
    otp=models.CharField(null=True)
    is_staff=models.BooleanField(default=False)
    is_superuser=models.BooleanField(default=False)
    is_active=models.BooleanField(default=True)
    
    USERNAME_FIELD= "email"
    REQUIRED_FIELD=["password"]
    objects=CustomUserManager()
    def __str__(self):
        return self.email

class Category(models.Model): 
    
    c_name = models.CharField(max_length=250,null=False)
    c_description = models.CharField(max_length=250,null=True)
    
class Products(models.Model):
    p_id = models.CharField(null=True,blank=True,unique=True)
    p_name = models.CharField(max_length=250,null=True)
    p_description = models.CharField(max_length=250,null=True)
    mrp_price = models.IntegerField(null=True)
    discount= models.DecimalField(max_digits=4, decimal_places=2,validators=[MinValueValidator(Decimal('0.00')),MaxValueValidator(Decimal('99.99'))],default=0.00)   
    total_price = models.IntegerField(null=True)
    p_quantity = models.IntegerField(null=True)
    p_category = models.ForeignKey(Category,on_delete=models.CASCADE,null=True)
    p_seller = models.ForeignKey(UserMaster,on_delete=models.CASCADE,null=True)
    
    def __str__(self):
        return self.p_id
    
    def save(self,*args,**kwargs):
        if not self.p_id:
            id_prefix=self.p_name[:3].upper()
            print("id_prefix ==========>",id_prefix)
            id_number = random.randint(000,999)
            id=f"{id_prefix}{id_number}"
            self.p_id=id 
            print("new  product model condition called =================>")       
            if not self.discount:              
                self.total_price = self.mrp_price
                return super().save()
            discount_price =self.mrp_price *(self.discount/100)
            print("discount_price ===============>",discount_price)
            total_price= self.mrp_price - discount_price
            print("total_price ================>",total_price)
            self.total_price = total_price
            return super().save()
        
        if not self.discount:   
            self.total_price = self.mrp_price
            return super().save()
        print("self.mrp_price ========================>",self.mrp_price)
        print("self.discount========================>",self.discount)
        discount_price =self.mrp_price *(int(self.discount)/100)
        print("discount_price ===============>",discount_price)
        total_price= self.mrp_price - discount_price
        print("total_price ================>",total_price)
        
        self.total_price = total_price
        return super().save()
   
class CartAndWishlist(models.Model):
    user = models.ForeignKey(UserMaster,on_delete=models.CASCADE)
    product = models.ForeignKey(Products,on_delete=models.CASCADE)
    quantity= models.IntegerField(default=1)
    status = models.CharField(max_length=250)
 
class OrederAddress(models.Model):
    user = models.ForeignKey(UserMaster,on_delete=models.CASCADE,null=True)
    name =  models.CharField(max_length=250)
    phone = models.CharField(max_length=250)
    nickname =  models.CharField(max_length=250,null=True)
    address =  models.CharField(max_length=250)
    city =  models.CharField(max_length=250)
    pincode =  models.CharField(max_length=250)
    
    def __str__(self):
        return self.address

class OrderItem(models.Model):
    product = models.ForeignKey(Products,on_delete=models.CASCADE)
    quantity = models.IntegerField(default=1)
    
    def __str__(self):
        return self.product.p_name
    
class Orders(models.Model):
    oreder_id = models.CharField(max_length=250,null=True,unique=True)
    orderitem = models.ForeignKey(OrderItem,on_delete=models.CASCADE)
    user = models.ForeignKey(UserMaster,on_delete=models.CASCADE)
    orderaddress = models.ForeignKey(OrederAddress,on_delete=models.CASCADE)
    payment_method = models.CharField(max_length=250)
    payment_status = models.CharField(max_length=250,default="pending")
    order_status = models.CharField(max_length=250,default="pending")
    order_date = models.DateTimeField(auto_now_add=True,null=True)
    order_deliver_date = models.DateTimeField(null=True,blank=True)
    
    def __str__(self) :
        return self.oreder_id
    
    def save(self,*args,**kwargs):
        print("save() called ==========================")
        if not self.oreder_id:
            print(" have order status called ==========================")
            id = random.randint(000000,999999)
            self.oreder_id=id
            return super().save()
        print("not have order id called ==========================")
        if self.order_status  == "completed":
            self.order_deliver_date = datetime.datetime.now()

        return super().save()
    
class Payment(models.Model):
    payment_id = models.CharField(max_length=250,null=True,unique=True)
    
    def __str__(self) :
        return self.oreder_id