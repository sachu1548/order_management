from django.urls import path
from .views import (
    SupplierListCreateView, SupplierDetailView,
    ProductListCreateView, ProductDetailView,
    OrderListCreateView
)

urlpatterns = [

    path("suppliers/", SupplierListCreateView.as_view(), name="supplier-list"),
    path("suppliers/<int:pk>/", SupplierDetailView.as_view(), name="supplier-detail"),


    path("products/", ProductListCreateView.as_view(), name="product-list"),
    path("products/<int:pk>/", ProductDetailView.as_view(), name="product-detail"),


    path("orders/", OrderListCreateView.as_view(), name="order-list"),
]
