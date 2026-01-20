from rest_framework import serializers
from .models import *
from django.contrib.auth import authenticate
from django.contrib.auth.hashers import check_password
from .utils import *
from django.db.models import Q

class RegisterSerializer(serializers.Serializer):
    name=serializers.CharField(required=True)
    email=serializers.EmailField(required=True)
    password=serializers.CharField(required=True)
    address=serializers.CharField(required=False)
    
    def validate(self, attrs):
        name=attrs.get("name")
        email=attrs.get("email")
        return attrs
    
    def create(self, validated_data):
        
        is_seller=self.context.get("is_seller")
        print("is seller ========>",is_seller)
        user=UserMaster.objects.create_user(**validated_data)
        print(user)
        if is_seller:
            print("is seller in come ===============")
            user.is_seller = True
            user.save()
            return user
            
        return user
    
class LoginSerializer(serializers.Serializer):
    email=serializers.EmailField(required=True)
    password=serializers.CharField(required=True)
    
    def validate(self, attrs):
        email=attrs.get("email")
        password=attrs.get("password")
        
        if not authenticate(email=email,password=password):
            raise serializers.ValidationError("Invalid Email or password")
        
        return attrs
    
class Profileserializer(serializers.Serializer):
    name=serializers.CharField()
    email=serializers.EmailField()
    password=serializers.CharField()
    u_id= serializers.CharField()
    address= serializers.CharField()
    
    def validate(self, attrs):
        email=attrs.get("email")
        password=attrs.get("password")
        
        if not authenticate(email=email,password=password):
            raise serializers.ValidationError("Invalid Email or password")
        
        return attrs
  
class EditProfileserializer(serializers.Serializer):
    name=serializers.CharField(required=False)
    email=serializers.EmailField(required=False)
    password=serializers.CharField(required=False)
    address= serializers.CharField(required=False)
    
    def validate(self, attrs):
        email=attrs.get("email")
        user=UserMaster.objects.filter(email=email).first()
        if user:
            raise serializers.ValidationError("user already registered")
        return attrs
    
    def update(self, instance, validated_data):
        
        instance.name = validated_data.get("name",instance.name)
        instance.email = validated_data.get("email",instance.email)
        instance.password = validated_data.get("password",instance.password)
        instance.address = validated_data.get("address",instance.address)
        
        instance.save()
        
        return instance
    
class ChangePasswordserializer(serializers.Serializer):
    old_password=serializers.CharField()
    new_password= serializers.CharField()
    re_password= serializers.CharField()
    
    def validate(self, attrs):
        old_password=attrs.get("old_password")
        new_password=attrs.get("new_password")
        re_password=attrs.get("re_password")
        user=self.context.get("user")
        
        if not new_password == re_password:
            raise serializers.ValidationError("new password and re password must be same")
        password=check_password(old_password,user.password)
        print("password ===========>",password)
        if not check_password(old_password,user.password):
            raise serializers.ValidationError("Invalid old password")
        
        if not new_password == old_password:
            raise serializers.ValidationError("new password is same as old password")
        
        user.set_password(new_password)
        user.save()
        
        return attrs
    
class ProductAdd1Serializer(serializers.ModelSerializer):
    class Meta:
        model=Products
        fields = ["p_id","p_name","mrp_price","discount","total_price","p_description","p_quantity","p_seller"]
        

    
class ProductUpdateSerializer(serializers.Serializer):
    p_name=serializers.CharField(required=False)
    p_description= serializers.CharField(required=False)
    mrp_price= serializers.CharField(required=False)
    p_quantity= serializers.CharField(required=False)
    discount= serializers.CharField(required=False)
    total_price= serializers.CharField(required=False)
    
    
    def update(self, instance, validated_data):
        instance.p_name = validated_data.get("p_name",instance.p_name)
        instance.p_description = validated_data.get("p_description",instance.p_description)
        instance.mrp_price = validated_data.get("mrp_price",instance.mrp_price)
        instance.p_quantity = validated_data.get("p_quantity",instance.p_quantity)
        instance.discount = validated_data.get("discount",instance.discount)
        
        instance.save()
        return instance
    

class ProductGEtSerializer(serializers.ModelSerializer):
    class Meta:
        model=Products
        fields = "__all__"
        

class CategoryAddSerializer(serializers.ModelSerializer):
    class Meta:
        model=Category
        fields = ["id","c_name","c_description"]
        
    def validate(self, attrs):
        c_name=attrs.get("c_name")
        category = Category.objects.filter(c_name=c_name)
        if category :
            raise serializers.ValidationError("this category already available")
            
        return attrs
    
    def update(self, instance, validated_data):
        instance.c_name = validated_data.get("c_name",instance.c_name)
        instance.c_description = validated_data.get("c_description",instance.c_description)
        
        instance.save()
        return instance
    
class CartOrWishlistSerializer(serializers.ModelSerializer):
    class Meta:
        model= CartAndWishlist
        fields = "__all__"
        
    def validate(self, attrs):
        user=attrs.get("user")
        status=attrs.get("status")
        product=attrs.get("product")
        productfind=CartAndWishlist.objects.filter(user=user,product=product).first()
        item=CartAndWishlist.objects.filter(Q(user=user)&Q(product=product)&Q(status=status)).first()
        if item:
            item.quantity += 1
            item.save()
            attrs["quantity"]=item.quantity
            return attrs
        return attrs
    
class CartOrWishlistUpdateSerializer(serializers.Serializer):
    quantity=serializers.IntegerField()
    
    def update(self, instance, validated_data):    
            
        instance.quantity = validated_data.get("quantity",instance.quantity)       
        instance.save()      
        return instance
    
class CartOrWishlistGetSerializer(serializers.ModelSerializer):
    class Meta:
        model= CartAndWishlist
        fields = "__all__"
        
class ConfirmAdressSerializer(serializers.ModelSerializer):
    class Meta:
        model= OrederAddress
        fields = "__all__"
        
    def validate(self, attrs):
        phone=attrs.get("phone")
        user=attrs.get("user")
        if not len(phone) == 10:
            raise serializers.ValidationError("invalid phone number")
        return attrs
    
class UpdateAdressSerializer(serializers.Serializer):
    name=serializers.CharField(required=False)
    nickname= serializers.CharField(required=False)
    phone= serializers.IntegerField(required=False)
    address= serializers.CharField(required=False)
    city= serializers.CharField(required=False)
    pincode= serializers.CharField(required=False)
   
        
    def update(self, instance, validated_data):
        instance.name = validated_data.get("name",instance.name)
        instance.nickname = validated_data.get("nickname",instance.nickname)
        instance.address = validated_data.get("address",instance.address)
        instance.city = validated_data.get("city",instance.city)
        instance.pincode = validated_data.get("pincode",instance.pincode)
        
        return instance
    
class OrderItemSerializer(serializers.ModelSerializer):
    class Meta:
        model= OrderItem
        fields="__all__"


class PlaceOrderSerializer(serializers.ModelSerializer):
    class Meta:
        model= Orders
        fields = "__all__"
        
    def validate(self, attrs):
        orderitem=attrs.get("orderitem")
        product=orderitem.product
        if not product:
            raise serializers.ValidationError("INvalid order item")
        print("product.p_seller ==================>",product.p_seller)
        send_product_placed_mail(product)
        return attrs

class OrderConfirmStepSerializer(serializers.Serializer):
    orderid = serializers.CharField()
    
    def update(self, instance, validated_data):
        instance.order_status = validated_data.get("order")
        return instance