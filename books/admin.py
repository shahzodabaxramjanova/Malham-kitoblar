from django.contrib import admin
from .models import Category, Book
# Register your models here.


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'author', 'price', 'quantity', 'language', 'is_available']
    list_filter = ['language', 'category']
    search_fields = ['title', 'author']

@admin.register(Category)
class Category(admin.ModelAdmin):
    list_display = ['id', 'name']

    