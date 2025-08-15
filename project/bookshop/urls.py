from django.urls import path
from .views import index, about, books_by_genre, book_detail, author_detail

urlpatterns = [
    path('', index, name="index"),
    path('about/', about, name="about"),
    path('genre/<int:genre_id>/', books_by_genre, name="by_genre"),
    path('book/<int:book_id>/', book_detail, name="book_detail"),
    path('author/<int:author_id>/', author_detail, name="author_detail"),

]