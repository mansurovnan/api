from django.urls import path
from .views import product_create, product_list, product_detail,product_delete,product_update


urlpatterns = [
    path('create/', product_create),
    path('products/', product_list),
    path('products/<int:id>/', product_detail),
    path('products/<int:pk>/update/', product_update),
    path('products/<int:pk>/delete/', product_delete),
]