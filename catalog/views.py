from django.db.models import Avg
from rest_framework import viewsets
from .models import Author, Book
from .serializers import AuthorSerializer, BookSerializer

class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.annotate(average_rating=Avg('reviews__rating'))
    serializer_class = BookSerializer

class AuthorViewSet(viewsets.ModelViewSet):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer