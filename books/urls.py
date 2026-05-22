from django.urls import path

from .views import (
    book_list,
    book_detail,
    book_create
)

urlpatterns = [

    path(
        '',
        book_list,
        name='book_list'
    ),

    path(
        'detail/<int:pk>/',
        book_detail,
        name='book_detail'
    ),

    path(
        'create/',
        book_create,
        name='book_create'
    ),

]