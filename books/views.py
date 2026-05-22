from django.shortcuts import render, redirect
from .models import Book, Category
# Create your views here.


def book_list(request):
    books = Book.objects.all()
    context = {'books': books}

    return render(request, 'books/book_list.html', context)


def book_detail(request, pk):
    book = Book.objects.get(id=pk)
    context = {'book': book}

    return render(request, 'books/book_detail.html', context)

def book_create(request):
    categories = Category.objects.all()

    if request.method == 'POST':
        title = request.POST.get('title')
        author = request.POST.get('author')
        description = request.POST.get('description')
        price = request.POST.get('price')
        quantity = request.POST.get('quantity')
        language = request.POST.get('language')
        image = request.FILES.get('image')

        Book.objects.create(
            title=title,
            author=author,
            description=description,
            price=price,
            quantity=quantity,
            language=language,
            image=image,
        )
        return redirect('/')

    context = {'categories': categories}

    return render(request, 'books/book_create.html', context)