from django.shortcuts import render , get_object_or_404 #render - функция для рендеринга шаблонов

from cart.forms import CartAddProductForm
from .models import Product, Category

def product_list(request, category_slug=None):
    categories = Category.objects.all()
    products = Product.objects.filter(available=True)
    category = None

    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        products = products.filter(category=category)

    sort = request.GET.get("sort", "")

    allowed_sorts = {
        "name": "name",
        "-name": "-name",
        "price": "price",
        "-price": "-price",
        "created": "-created",
    }

    if sort in allowed_sorts:
        products = products.order_by(allowed_sorts[sort])
    else:
        products = products.order_by("-created")  # сортировка по умолчанию

    return render(request, "main/products/list.html", {
        "category": category,
        "categories": categories,
        "products": products,
        "sort": sort,  # чтобы можно было подсветить выбранный пункт
    })

def product_detail(request, id, slug):
    product = get_object_or_404(Product, id = id, slug = slug, available = True)
    related_products = Product.objects.filter(category = product.category, available = True).exclude(id = product.id)[:4]
    cart_product_form = CartAddProductForm()
    return render(
        request, 
        'main/products/detail.html',
        {
            'product': product,
            'related_products': related_products,
            'cart_product_form': cart_product_form,
        }
    )
