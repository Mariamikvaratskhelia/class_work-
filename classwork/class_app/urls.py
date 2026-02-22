from django.urls import path
from .views import AuthorListCreateAPIView, BookListCreateAPIView, BookDestroyAPIView

urlpatterns = [
    path("authors/", AuthorListCreateAPIView.as_view(), name="author-list-create"),
    path("books/", BookListCreateAPIView.as_view(), name="book-list-create"),
    path("books/<int:pk>/", BookDestroyAPIView.as_view(), name="book-delete"),
]