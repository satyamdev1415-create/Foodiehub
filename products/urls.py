from django.urls import path
from .views import *

urlpatterns = [
    path('', product_list, name='product_list'),
    path('register/', register_page, name='register'),
    path('login/', login_page, name='login'),
    path('logout/', logout_page, name='logout'),
    path('add-to-cart/<uuid:uid>/', add_to_cart, name='add_to_cart'),
    path('cart/', cart_view, name='cart'),
    path('place-order/', place_order, name='place_order'),
    path('apply-coupon/', apply_coupon, name='apply_coupon'),
    path('product/create/', product_create, name='product_create'),
    path('product/update/<uuid:uid>/', product_update, name='product_update'),
    path('product/delete/<uuid:uid>/', product_delete, name='product_delete'),
    path('product/<slug:slug>/', product_detail, name='product_detail'),
]