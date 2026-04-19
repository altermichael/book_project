from rest_framework import serializers
from .models import Author, Book

class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields = ['id', 'name', 'bio']

class BookSerializer(serializers.ModelSerializer):
    
    average_rating = serializers.FloatField(read_only=True)

    class Meta:
        model = Book
        fields = ['id', 'title', 'isbn', 'author', 'year', 'available_copies', 'average_rating']

    def validate_year(self, value):
        if value > 2026:
            raise serializers.ValidationError(
                "Year cannot be in the future"
            )
        return value