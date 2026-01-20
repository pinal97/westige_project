from django.shortcuts import render
from .serializer import *
# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated
from .utils import *
from .models import *
from westige_project import settings

     #============================================= user =======================================#


class Registration(APIView):
    def post(self,request):
        try:
            print(request.data)
            email=request.data.get("email")
            seller=request.query_params.get("is_seller")
            user=UserMaster.objects.filter(email=email).first()
            if user:
                return Response({"status":status.HTTP_400_BAD_REQUEST,"message":"user already registerd","data":{}})
            serializer=RegisterSerializer(data=request.data,context={"is_seller":seller})
            serializer.is_valid(raise_exception=True)
            user=serializer.save()
            token=get_token_for_user(user)
            print(token)
            return Response({"status":status.HTTP_201_CREATED,"message":"user registered ","toekn":token,"data":{}})
        except:
            raise
        
class Login(APIView):
    def post(self,request):
        try:
            serializer=LoginSerializer(data=request.data)
            serializer.is_valid(raise_exception=True)
            email=serializer.validated_data.get("email")
            user=UserMaster.objects.filter(email=email).first()
            token=get_token_for_user(user)
            print(token)
            return Response({"status":status.HTTP_200_OK,"message":" user login successful","token":token,"data":{}})
        except:
            raise 
        
class Profile(APIView):
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]
    def get(self,request):
        try:
            email=request.user.email
            if email:
              user=UserMaster.objects.filter(email=email).first()
              if not user:
                return Response({"status":status.HTTP_400_BAD_REQUEST,"message":"Invalid email","data":{}})
              serializer=Profileserializer(user)
              return Response({"status":status.HTTP_200_OK,"message":"single user data","data":serializer.data})
            user=UserMaster.objects.all()
            serializer=Profileserializer(user,many=True)
            return Response({"status":status.HTTP_200_OK,"message":"all user data","data":serializer.data})  
        except :
            raise
        
class EditProfile(APIView):
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]
    def put(self,request):
        try:
            email=request.user.email
            user=UserMaster.objects.filter(email=email).first()
            serializer=EditProfileserializer(user,data=request.data)
            serializer.is_valid(raise_exception=True)
            serializer.save()
            return Response({"status":status.HTTP_200_OK,"message":" user login successful","data":serializer.data})
        except:
            raise 
        
class ChangePassword(APIView):
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]
    def post(self,request):
        try:
            email=request.user.email
            user=UserMaster.objects.filter(email=email).first()
            serializer=ChangePasswordserializer(data=request.data,context={"user":user})
            serializer.is_valid(raise_exception=True)
            serializer.save()
            return Response({"status":status.HTTP_200_OK,"message":" user login successful","data":serializer.data})
        except:
            raise 
        
        
     #============================================= product =======================================#
       
        
class ProductAdd(APIView):
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]
    def post(self,request):
        try:
            user=request.user
            if not user.is_seller:
                return Response({"status":status.HTTP_400_BAD_REQUEST,"message":"only seller can add product","data":{}})
            data=request.data.copy()
            data["p_seller"]=user.id
            serializer=ProductAdd1Serializer(data=data,context={"user":user})
            serializer.is_valid(raise_exception=True)
            product=serializer.save()
            return Response({"status":status.HTTP_201_CREATED,"message":" product added","data":serializer.data})
        except:
            raise 
 
class ProductGet(APIView):
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]
    
    def get(self,request):
        try:
            user=request.user
            products=Products.objects.filter(p_seller=user.id)
            p_id= request.query_params.get("p_id")
            p_name= request.query_params.get("p_name")
            if p_id:
                queryset = products.filter(p_id=p_id)          
            elif p_name:
                queryset= products.filter(p_name=p_name)
            else: 
                queryset=products.all()
            
            serializer=ProductGEtSerializer(queryset,many=True)
            return Response({"status":status.HTTP_200_OK,"message":" product data get ","data":serializer.data})
        except:
            raise 
        
class ProductUpdate(APIView):
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]
    def put(self,request):
        try:
            if not request.user.is_seller:
                return Response({"status":status.HTTP_400_BAD_REQUEST,"message":"only seller can update product","data":{}})
            p_id=request.query_params.get("p_id")
            product=Products.objects.filter(p_seller=request.user.id).filter(p_id=p_id).first()
      
            if not product:
                return Response({"status":status.HTTP_400_BAD_REQUEST,"message":"not have any product with given product id ","data":{}})
            
            serializer=ProductUpdateSerializer(product,data=request.data)
            serializer.is_valid(raise_exception=True)
            serializer.save()
            return Response({"status":status.HTTP_200_OK,"message":" product updated","data":serializer.data})
        except:
            raise 
        
class ProductDelete(APIView):
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]
    def delete(self,request):
        try:
            if not request.user.is_seller:
                return Response({"status":status.HTTP_400_BAD_REQUEST,"message":"only seller can delete product","data":{}})
            p_id=request.query_params.get("p_id")
            product=Products.objects.filter(p_seller=request.user.id).filter(p_id=p_id).first()
            if not product:
                return Response({"status":status.HTTP_400_BAD_REQUEST,"message":"not have any product with given product id ","data":{}})
            product.delete()
            return Response({"status":status.HTTP_200_OK,"message":" product deleted","data":{}})
        except:
            raise 
   
     #============================================= category =======================================#
   
        
class CategoryAdd(APIView):
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]
    def post(self,request):
        try:
            if not request.user.is_seller:
                return Response({"status":status.HTTP_400_BAD_REQUEST,"message":"only seller can add category","data":{}})
            
            serializer=CategoryAddSerializer(data=request.data)
            serializer.is_valid(raise_exception=True)
            product=serializer.save()
            return Response({"status":status.HTTP_201_CREATED,"message":" category added ","data":{}})
        except:
            raise 
        
class CategoryGet(APIView):
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]
    
    def get(self,request):
        try:
            user=request.user
            categories=Category.objects.all()
            id= request.query_params.get("id")
            c_name= request.query_params.get("c_name")
            if id:
                queryset = categories.filter(id=id)          
            elif c_name:
                queryset= categories.filter(c_name__contains=c_name)
            else: 
                queryset=categories.all()
            
            serializer=CategoryAddSerializer(queryset,many=True)
            return Response({"status":status.HTTP_200_OK,"message":" product data get ","data":serializer.data})
        except:
            raise 
        
class CategoryUpdate(APIView):
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]
    def put(self,request):
        try:
            if not request.user.is_seller:
                return Response({"status":status.HTTP_400_BAD_REQUEST,"message":"only seller can fetch category","data":{}})
            id= request.query_params.get("id")
            if not id :
                return Response({"status":status.HTTP_400_BAD_REQUEST,"message":"id is required","data":{}})
            category = Category.objects.filter(id=id).first()     
            serializer=CategoryAddSerializer(category,data=request.data)
            serializer.is_valid(raise_exception=True)
            product=serializer.save()
            return Response({"status":status.HTTP_201_CREATED,"message":" category updated ","data":serializer.data})
        except:
            raise 
        
class CategoryDelete(APIView):
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]
    def delete(self,request):
        try:
            if not request.user.is_seller:
                return Response({"status":status.HTTP_400_BAD_REQUEST,"message":"only seller can delete product","data":{}})
            id=request.query_params.get("id")
            category=Category.objects.filter(id=id).first()
            if not category:
                return Response({"status":status.HTTP_400_BAD_REQUEST,"message":"not have any category with given id ","data":{}})
            category.delete()
            return Response({"status":status.HTTP_200_OK,"message":" product deleted","data":{}})
        except:
            raise 
     
     #============================================= cart or wishlist =======================================#
      
class CartOrWishlistAdd(APIView):
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]
    def post(self,request):
        try:
            user=request.user
            product=request.query_params.get("product")
            Status=request.query_params.get("status")
            productget=Products.objects.filter(id=product).first()
            if Status not in ["cart","wishlist"]:
                return Response({"status":status.HTTP_400_BAD_REQUEST,"message":" Invalid Status ","data":{}})
            if not productget:
                return Response({"status":status.HTTP_400_BAD_REQUEST,"message":" invalid product id  ","data":{}})
            
            item=CartAndWishlist.objects.filter(Q(user=user)&Q(product=product)&Q(status=Status)).first()
            data=request.data.copy()
            data["user"]=user.id
            data["product"]=product
            data["status"]=Status

                
            serializer=CartOrWishlistSerializer(data=data)
            serializer.is_valid(raise_exception=True)
            if item:     
                return Response({"status":status.HTTP_201_CREATED,"message":" cart or wishlist item added ","data":serializer.data}) 
            serializer.save()   
            return Response({"status":status.HTTP_201_CREATED,"message":" cart or wishlist item added ","data":serializer.data})
        
        except:
            raise 
        
class CartOrWishlistUpdate(APIView):
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]
    def put(self,request):
        try:
            user=request.user.id
            product=request.query_params.get("product")
            Status=request.query_params.get("status")
            item=CartAndWishlist.objects.filter(Q(user=user)&Q(product=product)&Q(status=Status)).first()
            print("item ================>",item)
            if not item:
                return Response({"status":status.HTTP_400_BAD_REQUEST,"message":" invalid product detail  ","data":{}})
            serializer=CartOrWishlistUpdateSerializer(item,data=request.data)
            serializer.is_valid(raise_exception=True)
            serializer.save()
            return Response({"status":status.HTTP_201_CREATED,"message":" cart or wishlist item updated ","data":serializer.data})
        
        except:
            raise 
        
        
class CartOrWishlistGet(APIView):
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]
    def get(self,request):
        try:
            user=request.user.id
            product=request.query_params.get("product")
            Status=request.query_params.get("status")
            if product:
                items=CartAndWishlist.objects.filter(Q(user=user)&Q(product=product)&Q(status=Status))
            else:
                items=CartAndWishlist.objects.filter(Q(user=user)&Q(status=Status))
            if not items:
                return Response({"status":status.HTTP_400_BAD_REQUEST,"message":" invalid product detail ","data":{}})
            print("item ================>",items)
            serializer=CartOrWishlistGetSerializer(items,many=True)

            return Response({"status":status.HTTP_201_CREATED,"message":" cart or wishlist item updated ","data":serializer.data})
        
        except:
            raise 


class CartOrWishlistDelete(APIView):
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]
    def delete(self,request):
        try:
            user=request.user.id
            product=request.query_params.get("product")
            Status=request.query_params.get("status")  
            item=CartAndWishlist.objects.filter(Q(user=user)&Q(product=product)&Q(status=Status)).first()
            print("item ================>",item)
            if not item:
                return Response({"status":status.HTTP_400_BAD_REQUEST,"message":" invalid product detail  ","data":{}})
            item.delete()     
            return Response({"status":status.HTTP_201_CREATED,"message":" cart or wishlist item deleted","data":{}})
        
        except:
            raise 
        
     #============================================= Confirm Address =======================================#

class ConfirmAddress(APIView):
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]
    def post(self,request):
        try:
            user=request.user
            user= UserMaster.objects.filter(email=user.email).first()
            if not user:
                return Response({"status":status.HTTP_400_BAD_REQUEST,"message":" invalid user ","data":{}})
            data=request.data.copy()
            data["user"]=user.id
            serializer=ConfirmAdressSerializer(data=data)
            serializer.is_valid(raise_exception=True)
            user_adddress=OrederAddress.objects.filter(user=user.id).first()            
            if not user_adddress :
                serializer.save()         
                return Response({"status":status.HTTP_201_CREATED,"message":"address confirmed","data":serializer.data})
            return Response({"status":status.HTTP_201_CREATED,"message":"already has saved address if want to change anything then update address","data":serializer.data})
        except:
            raise 
        
class UpdateAddress(APIView):
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]
    def put(self,request):
        try:
            user=request.user
            user= UserMaster.objects.filter(email=user.email).first()
            if not user:
                return Response({"status":status.HTTP_400_BAD_REQUEST,"message":" invalid user ","data":{}})
            user_address=OrederAddress.objects.filter(user=user.id).first()
            if not user_address:
                return Response({"status":status.HTTP_400_BAD_REQUEST,"message":" not have stored user adddress ","data":{}})
            serializer=UpdateAdressSerializer(user_address,data=request.data)
            serializer.is_valid(raise_exception=True)
            serializer.save()
            return Response({"status":status.HTTP_201_CREATED,"message":"address confirmed","data":serializer.data})

        except:
            raise 
        
     #============================================= Oreders =======================================#
     
class Orderitem(APIView):
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]
    def post(self,request):
        try:
            user=request.user
            user= UserMaster.objects.filter(email=user.email).first()
            if not user:
                return Response({"status":status.HTTP_400_BAD_REQUEST,"message":" invalid user ","data":{}})
            p_id = request.query_params.get("p_id")
            product = Products.objects.filter(p_id=p_id).first()
            if not product :
                return Response({"status":status.HTTP_400_BAD_REQUEST,"message":" invalid product id  ","data":{}})
            data=request.data.copy()
            data["product"]=product.id
            serializer=OrderItemSerializer(data=data)
            serializer.is_valid(raise_exception=True)
            serializer.save()
            
            return Response({"status":status.HTTP_201_CREATED,"message":" order item added","data":serializer.data})

        except:
            raise 

class PlaceOrder(APIView):
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]
    def post(self,request):
        try:
            user=request.user
            user= UserMaster.objects.filter(email=user.email).first()
            if not user:
                return Response({"status":status.HTTP_400_BAD_REQUEST,"message":" invalid user ","data":{}})
            data=request.data.copy()
            data["user"] = user.id
            serializer=PlaceOrderSerializer(data = data)
            print("serializer ===================>",serializer)
            serializer.is_valid(raise_exception=True)
            serializer.save()
            print("serializer ==================>",serializer)
            return Response({"status":status.HTTP_201_CREATED,"message":" order placed","data":serializer.data})

        except:
            raise 

class OrderConfirmStep(APIView):
    authentication_classes=[TokenAuthentication]
    permission_classes=[IsAuthenticated]
    def put(self,request):
        try:
            if not request.user.is_seller:
                return Response({"status":status.HTTP_400_BAD_REQUEST,"message":"only seller can confirm order","data":{}})
            oreder_id=request.query_params.get("oreder_id")
            orderstatus= request.query_params.get("orderstatus")
            order=Orders.objects.filter(oreder_id=oreder_id).first()
            if not order:
                return Response({"status":status.HTTP_400_BAD_REQUEST,"message":"Invalid oreder id ","data":{}})
            if not orderstatus in ["pending","confirm","shipping","completed"] :
                return Response({"status":status.HTTP_400_BAD_REQUEST,"message":"Invalid oreder status ","data":{}})
            order.order_status=orderstatus
            order.save()
            return Response({"status":status.HTTP_201_CREATED,"message":" order status changed ","data":{"order_status":orderstatus}})

        except:
            raise 
        
