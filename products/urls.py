from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('product/<int:pk>/', views.product_detail, name='product_detail'),
    path('admin/products/', views.admin_products, name='admin_products'),
    path('admin/products/create/', views.product_create, name='product_create'),
    path('admin/products/<int:pk>/update/', views.product_update, name='product_update'),
    path('admin/products/<int:pk>/delete/', views.product_delete, name='product_delete'),
    path('cart/', views.cart_view, name='cart'),
    path('cart/add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/update/<int:cart_id>/', views.update_cart, name='update_cart'),
    path('cart/remove/<int:cart_id>/', views.remove_from_cart, name='remove_from_cart'),
]
