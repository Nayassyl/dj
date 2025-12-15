# конструкции для образования базы данных, чтобы мы не писали сырые SQL-запросы
from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100, db_index=True)
    slug = models.SlugField(max_length=100, unique=True) # уникальный идентификатор для URL, чтобы каждый раз новый создавался

    class Meta: # параметры с которыми будет работать моя админка?
        ordering = ["name"] # сортировка по имени
        verbose_name = "category" # читаемое имя модели в единственном числе
        verbose_name_plural = "categories" # читаемое имя модели во множественном числе, потому что джанго тупой

    def __str__(self):
        return self.name
    
    def get_absolute_url(self): # возвращает URL для конкретной категории
        from django.urls import reverse
        return reverse("main:product_list_by_category", args=[self.slug]) # main - namespace, product_list_by_category - name в urls.py, args - параметры для формирования URL

class Product(models.Model):
    category = models.ForeignKey(Category, related_name="products", on_delete = models.CASCADE) 
    # models.CASCADE - если удалить категорию, то удалятся и все товары этой категории, 
    # models.PROTECT - защита от удаления категории, если в ней есть товары, 
    # models.SET_NULL - при удалении категории, у товаров этой категории будет значение NULL (нужно указать null=True в поле)
    # models.SET_DEFAULT - при удалении категории, у товаров этой категории будет значение по умолчанию (нужно указать default=...)
    # models.Force - принудительное удаление категории вместе со всеми товарами
    name = models.CharField(max_length=200, db_index=True)
    slug = models.SlugField(max_length=200, db_index=True)
    image = models.ImageField(upload_to="products/%Y/%m/%d", blank=True) # year/month/day
    description = models.TextField(blank = True) # blank=True - поле не обязательно для заполнения
    price = models.DecimalField(max_digits = 10, decimal_places = 2)
    available = models.BooleanField(default = True)
    created = models.DateTimeField(auto_now_add = True) # дата создания
    updated = models.DateTimeField(auto_now = True) # дата последнего обновления

    class Meta:
        ordering = ["name",] # запятая нужна, чтобы это был кортеж, кортеж это неизменяемый список

    def __str__(self):
        return self.name
    
    def get_absolute_url(self):
        from django.urls import reverse
        return reverse("main:product_detail", args=[self.id, self.slug])
    




