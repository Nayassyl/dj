#eto file gde nahodyatsya view dlya raboty s korzinoi, view eto funkcii kotorye obrabatyvayut zaprosy ot polzovatelei
from django.shortcuts import render, get_object_or_404, redirect
from main.models import Product, Category
from cart.cart import Cart
from .forms import CartAddProductForm, CartUpdateProductForm
from django.views.decorators.http import require_POST

@require_POST 
def cart_add(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    form = CartAddProductForm(request.POST)

    if form.is_valid():
        cd = form.cleaned_data
        cart.add(product=product, quantity=cd["quantity"], update_quantity=cd["update"])

    # 1) если передали next — возвращаем туда
    next_url = request.POST.get("next")
    if next_url:
        return redirect(next_url)

    # 2) иначе возвращаемся назад
    return redirect(request.META.get("HTTP_REFERER", "main:product_list"))

def cart_remove(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.remove(product)
    return redirect("cart:cart_detail")

def cart_detail(request):
    cart = Cart(request)
    for item in cart:
        item["update_quantity_form"] = CartUpdateProductForm(
            initial={"quantity": item["quantity"], "update": True}
        )
    return render(request, "cart/cart_detail.html", {"cart": cart})






