from django.conf import settings
from django.db import models


# Modelo para almacenar productos
class ProductModel(models.Model):
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField()
    description = models.TextField()
    seller = models.CharField(max_length=100)
    color = models.CharField(max_length=50, blank=True)
    product_dimensions = models.CharField(max_length=100, blank=True)

    # Relación del producto con el usuario
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        null=True,
        on_delete=models.SET_NULL
    )

    def __str__(self):
        return self.name