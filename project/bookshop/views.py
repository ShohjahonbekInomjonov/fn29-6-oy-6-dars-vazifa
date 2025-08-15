from django.shortcuts import render
from django.http import HttpResponse
from .models import Genre, Book, Author

# Create your views here.

def index(request):
    genres = Genre.objects.all()
    books = Book.objects.all()
    context = {
        "books": books,
        "genres": genres,
        "title": "Asosiy Sahifa"
    }
    return render(request, 'bookshop/index.html', context=context)


def about(request):
    return HttpResponse("<h1 align='center'>Hayr kitobxonlar</h1>")


def books_by_genre(request, genre_id: int):
    genre = Genre.objects.get(id=genre_id)
    books = Book.objects.filter(genre_id=genre_id)
    genres = Genre.objects.all()
    context = {
        "books": books,
        "genres": genres,
        "title": genre.name
    }
    return render(request, 'bookshop/index.html', context)


def book_detail(request, book_id: int):
    book = Book.objects.get(pk=book_id)
    context = {
        "book": book,
        "title": book.title
    }
    return render(request, 'bookshop/detail.html', context)


def author_detail(request, author_id: int):
    author = Author.objects.get(pk=author_id)
    context = {
        "author": author,
        "title": author.fullname
    }
    return render(request, 'bookshop/author.html', context)