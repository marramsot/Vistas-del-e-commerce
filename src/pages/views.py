import os

from django import get_version
from django.conf import settings
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, UpdateView, DeleteView
from django.urls import reverse_lazy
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

# Listado de productos del usuario autenticado
class ProtectedListView(LoginRequiredMixin, ListView):
    model = ProductModel
    template_name = "pages/product_list.html"
    context_object_name = "products"
    login_url = "/admin/login/"

    def get_queryset(self):
        return ProductModel.objects.filter(user=self.request.user)
    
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
            product = form.save(commit=False)
            product.user = request.user
            product.save()
            return redirect("product_list")
    else:
        form = ProductForm()

    return render(
        request,
        "pages/product_form.html",
        {"form": form, "title": "Registrar producto"},
    )


# Actualizar un producto
class ProtectedProductUpdateView(LoginRequiredMixin, UpdateView):
    model = ProductModel
    form_class = ProductForm
    template_name = "pages/product_form.html"
    context_object_name = "product"
    login_url = "/admin/login/"
    pk_url_kwarg = "product_id"
    extra_context = {"title": "Actualizar producto"}

    def get_queryset(self):
        return ProductModel.objects.filter(user=self.request.user)

    def get_success_url(self):
        return reverse_lazy("my_products")


# Eliminar un producto
class ProtectedProductDeleteView(LoginRequiredMixin, DeleteView):
    model = ProductModel
    template_name = "pages/product_delete.html"
    context_object_name = "product"
    login_url = "/admin/login/"
    pk_url_kwarg = "product_id"

    def get_queryset(self):
        return ProductModel.objects.filter(user=self.request.user)

    def get_success_url(self):
        return reverse_lazy("my_products")