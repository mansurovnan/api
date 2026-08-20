from django.urls import path
from .views import product_create, product_list, product_detail


urlpatterns = [
    path('create/', product_create),
    path('products/', product_list),
    path('products/<int:id>/', product_detail),
]