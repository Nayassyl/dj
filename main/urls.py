from django.urls import path
from . import views #views - файл, в котором будут храниться функции для обработки запросов

app_name = "main"
urlpatterns = [
    path("", views.product_list, name="home"), # главная страница - список товаров
    path("products/", views.product_list, name="product_list"),
    path("products/<int:id>/<slug:slug>/", views.product_detail, name="product_detail"),
    path("category/<slug:category_slug>/", views.product_list, name="product_list_by_category"), # список товаров по категории
]
