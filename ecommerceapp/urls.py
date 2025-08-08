from django.contrib import admin
from django.urls import path,include
from django.views.generic import detail

from ecommerceapp import views

urlpatterns = [
       path('', views.index, name='index'),
      # path('', views.layout, name='layout'),
       path('product/<int:id>',views.product, name='product'),
path('product-detail/<int:id>',views.productdetail, name='productdetail'),
path('search/',views.search, name='search'),

]
