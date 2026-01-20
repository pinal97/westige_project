from django.contrib import admin
from django.urls import path
from .views import *

urlpatterns = [
    
    #================== user =====================#
    
    path("register/",Registration.as_view()),
    path("Login/",Login.as_view()),
    path("Profile/",Profile.as_view()),
    path("EditProfile/",EditProfile.as_view()),
    path("ChangePassword/",ChangePassword.as_view()),
    
    #================== product =====================#
    
    path("ProductAdd/",ProductAdd.as_view()),
    path("ProductUpdate/",ProductUpdate.as_view()),
    path("ProductGet/",ProductGet.as_view()),
    path("ProductDelete/",ProductDelete.as_view()),
    
    #================== category =====================#
    
    path("CategoryAdd/",CategoryAdd.as_view()),
    path("CategoryGet/",CategoryGet.as_view()),
    path("CategoryUpdate/",CategoryUpdate.as_view()),
    path("CategoryDelete/",CategoryDelete.as_view()),
    
    #================== CartOrWishlist =====================#
    
    path("CartOrWishlistAdd/",CartOrWishlistAdd.as_view()),
    path("CartOrWishlistUpdate/",CartOrWishlistUpdate.as_view()),
    path("CartOrWishlistGet/",CartOrWishlistGet.as_view()),
    path("CartOrWishlistDelete/",CartOrWishlistDelete.as_view()),
    
    #================== CartOrWishlist =====================#
    path("ConfirmAddress/",ConfirmAddress.as_view()),
    path("UpdateAddress/",UpdateAddress.as_view()),
    path("PlaceOrder/",PlaceOrder.as_view()),
    path("sellerconfirmorder/",OrderConfirmStep.as_view()),
    path("orderstatusshipping/",OrderConfirmStep.as_view()),
    path("orderdeliver/",OrderConfirmStep.as_view()),
    path("Orderitem/",Orderitem.as_view()),
    
    
    

    
    
]