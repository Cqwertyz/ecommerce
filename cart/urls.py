from django.contrib import admin
from django.urls import path,include
from django.views.generic import detail

from cart import views


urlpatterns = [
       path('', views.viewcart, name='viewcart'),
      # path('', views.layout, name='layout'),
       path('addtocart/<int:product_id>',views.addtocart, name='addtocart'),
path('deletecart/<int:product_id>',views.deletecart, name='deletecart'),
path('minuscart/<int:product_id>',views.minuscart, name='minuscart'),
path('checkout',views.checkout,name='checkout')

]
