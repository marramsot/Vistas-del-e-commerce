from decimal import Decimal

from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse

from pages.models import ProductModel
from .models import OrderModel, OrderItemModel


# Mostrar productos y carrito
@login_required(login_url="/admin/login/")
def ventas(request):
    products = ProductModel.objects.all()
    cart = request.session.get("cart", {})
    cart_items = []
    total = Decimal("0.00")

    for product_id, quantity in cart.items():
        product = ProductModel.objects.filter(pk=product_id).first()

        if product:
            subtotal = product.price * quantity
            total += subtotal

            cart_items.append({
                "product": product,
                "quantity": quantity,
                "subtotal": subtotal,
            })

    context = {
        "products": products,
        "cart_items": cart_items,
        "total": total,
    }

    return render(request, "ventas/ventas.html", context)


# Agregar productos al carrito
@login_required(login_url="/admin/login/")
def add_to_cart(request, product_id):
    if request.method != "POST":
        return redirect("ventas")

    product = get_object_or_404(ProductModel, pk=product_id)
    cart = request.session.get("cart", {})
    product_id = str(product.id)

    quantity = cart.get(product_id, 0) + 1

    if quantity > product.stock:
        return HttpResponse("No hay suficientes existencias.", status=400)

    cart[product_id] = quantity
    request.session["cart"] = cart

    return redirect("ventas")


# Procesar el pedido
@login_required(login_url="/admin/login/")
def process_order(request):
    if request.method != "POST":
        return redirect("ventas")

    cart = request.session.get("cart", {})

    if not cart:
        return redirect("ventas")

    with transaction.atomic():
        total = Decimal("0.00")
        items = []

        for product_id, quantity in sorted(cart.items()):
            product = ProductModel.objects.select_for_update().filter(
                pk=product_id
            ).first()

            if product is None:
                return HttpResponse(
                    "El producto ya no está disponible.",
                    status=400
                )

            if quantity > product.stock:
                return HttpResponse(
                    f"No hay suficientes existencias de {product.name}.",
                    status=400
                )

            total += product.price * quantity
            items.append((product, quantity))

        order = OrderModel.objects.create(
            user=request.user,
            total=total
        )

        for product, quantity in items:
            OrderItemModel.objects.create(
                order=order,
                product=product,
                quantity=quantity,
                price=product.price
            )

            product.stock -= quantity
            product.save(update_fields=["stock"])

    request.session["cart"] = {}

    return HttpResponse(
        f"Pedido {order.id} registrado correctamente. Total: ${total:.2f}"
    )