from django.urls import path
from product import views

urlpatterns = [
    path('', views.product_create, name='product-create'),
    path('list/', views.product_list, name='product-list'),
    path('detail/<int:pk>/', views.product_detail, name='product-detail'),
    path('order/', views.create_order, name='order'),
]
