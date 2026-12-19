import os

from django import get_version
from django.conf import settings
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required

from .clases import producto, cliente
from .models import ProductModel
from .forms import ProductForm


# Página de inicio
def home(request):
    context = {
        "debug": settings.DEBUG,
        "django_ver": get_version(),
        "python_ver": os.environ["PYTHON_VERSION"],
        "producto": producto,
        "cliente": cliente,
    }

    return render(request, "pages/home.html", context)


# Listado de productos
def product_list(request):
    products = ProductModel.objects.all()

    return render(
        request,
        "pages/product_list.html",
        {"products": products},
    )


# Detalle de un producto
def product_detail(request, product_id):
    product = get_object_or_404(ProductModel, pk=product_id)

    return render(
        request,
        "pages/product_detail.html",
        {"product": product},
    )


# Crear un producto
@login_required(login_url="/admin/login/")
def product_create(request):
    if request.method == "POST":
        form = ProductForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("product_list")
    else:
        form = ProductForm()

    return render(
        request,
        "pages/product_form.html",
        {"form": form, "title": "Registrar producto"},
    )


# Actualizar un producto
@login_required(login_url="/admin/login/")
def product_update(request, product_id):
    product = get_object_or_404(ProductModel, pk=product_id)

    if request.method == "POST":
        form = ProductForm(request.POST, instance=product)

        if form.is_valid():
            form.save()
            return redirect("product_list")
    else:
        form = ProductForm(instance=product)

    return render(
        request,
        "pages/product_form.html",
        {"form": form, "title": "Actualizar producto"},
    )


# Eliminar un producto
@login_required(login_url="/admin/login/")
def product_delete(request, product_id):
    product = get_object_or_404(ProductModel, pk=product_id)

    if request.method == "POST":
        product.delete()
        return redirect("product_list")

    return render(
        request,
        "pages/product_delete.html",
        {"product": product},
    )