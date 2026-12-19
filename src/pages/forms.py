from django import forms

from .models import ProductModel


# Formulario para registrar y actualizar productos
class ProductForm(forms.ModelForm):
    class Meta:
        model = ProductModel
        fields = [
            "name",
            "category",
            "price",
            "stock",
            "description",
            "seller",
            "color",
            "product_dimensions",
        ]

        labels = {
            "name": "Nombre",
            "category": "Categoría",
            "price": "Precio",
            "stock": "Existencias",
            "description": "Descripción",
            "seller": "Vendedor",
            "color": "Color",
            "product_dimensions": "Dimensiones",
        }