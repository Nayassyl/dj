from django.contrib import admin
from .models import Category, Product

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ["name", "slug"]
    prepopulated_fields = {"slug": ("name",)} # автоматически заполнять поле slug на основе поля name
    
@admin.register(Product) #decorator
class ProductAdmin(admin.ModelAdmin):
    list_display = ["name", "slug", "price", "available", "created", "updated"]
    list_filter = ["available", "created", "updated", "category"] #filter for admin
    list_editable = ["price", "available"]
    prepopulated_fields = {"slug": ("name",)} # автоматически заполнять поле slug на основе поля name
    

    
