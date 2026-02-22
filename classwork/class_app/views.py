from rest_framework import mixins
from rest_framework.generics import GenericAPIView

from .models import Author, Book
from .serializers import AuthorSerializer, BookSerializer


class AuthorListCreateAPIView(
    mixins.ListModelMixin,
    mixins.CreateModelMixin,
    GenericAPIView,
):
    queryset = Author.objects.all().order_by("id")
    serializer_class = AuthorSerializer

    def get(self, request, *args, **kwargs):
        return self.list(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        return self.create(request, *args, **kwargs)


class BookListCreateAPIView(
    mixins.ListModelMixin,
    mixins.CreateModelMixin,
    GenericAPIView,
):
    queryset = Book.objects.select_related("author").all().order_by("id")
    serializer_class = BookSerializer

    def get(self, request, *args, **kwargs):
      
        return self.list(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
       
        return self.create(request, *args, **kwargs)


class BookDestroyAPIView(
    mixins.DestroyModelMixin,
    GenericAPIView,
):
    queryset = Book.objects.all()
    serializer_class = BookSerializer  
    def delete(self, request, *args, **kwargs):
        return self.destroy(request, *args, **kwargs)