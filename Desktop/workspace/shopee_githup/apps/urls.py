from multiprocessing.resource_tracker import register

from django.contrib.auth.views import LoginView
from django.urls import path
from .views import *
urlpatterns = [
    path('',home,name='home'),
    path('cart',cart,name='cart'),
    path('checkout',checkout,name='checkout'),
    path('update_item/', updateItem, name='update_item'),
    path('register',Register.as_view(),name='register'),
    path('login/',Login,name='login'),
    path('logout/',logout,name='logout'),
    path('seached',seached,name='seached'),
    path('category/',category,name='category'),
    path('detail/',detail,name='detail'),
    path('update_items',updateItem_Detail,name='update_items'),
]
