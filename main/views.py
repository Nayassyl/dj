from django.shortcuts import render , get_object_or_404 #render - функция для рендеринга шаблонов

from cart.forms import CartAddProductForm
from .models import Product, Category

def product_list(request, category_slug=None):
    categories = Category.objects.all()
    products = Product.objects.filter(available=True)# фильтрация товаров по доступности
    category = None
    if category_slug:
        category = get_object_or_404(Category, slug=category_slug) 
        products = products.filter(category=category)

    cart_product_form = CartAddProductForm()
    return render(
        request, 'main/products/list.html', 
        {
            'category': category,
            'categories': categories,
            'products': products,
            'cart_product_form': cart_product_form,
        }# передаю все в шаблоне, это у нас контекст
)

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
