from django.urls import path

from pages import views


urlpatterns = [
    path("", views.home, name="home"),

    # Rutas de productos
    path("products/", views.product_list, name="product_list"),
    path("my-products/", views.ProtectedListView.as_view(), name="my_products"),
    path("products/create/", views.product_create, name="product_create"),
    path("products/<int:product_id>/", views.product_detail, name="product_detail"),
    path("products/<int:product_id>/update/", views.ProtectedProductUpdateView.as_view(), name="product_update"),
    path("products/<int:product_id>/delete/", views.ProtectedProductDeleteView.as_view(), name="product_delete"),
]