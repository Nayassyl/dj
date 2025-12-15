from django.urls import path
from . import views #views - файл, в котором будут храниться функции для обработки запросов

app_name = "cart"
urlpatterns = [
    path("", views.cart_detail, name="cart_detail"), # главная страница - список товаров
    path("add/<int:product_id>/", views.cart_add, name="cart_add"),# marshrut dlya dobavleniya tovara v korzinu
    path("remove/<int:product_id>/", views.cart_remove, name="cart_remove"), # marshrut dlya udaleniya tovara iz korziny
]