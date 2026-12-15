# Loyiha: DRF Kutubxona REST API (Model, Serializer, ViewSet)
# Muallif: Baxtiyarova Shahrizoda Ixtiyarovna (1004-guruh, 10-sinf)

from rest_framework import serializers
from .models import Book

class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = ["id", "title", "author", "published_year", "isbn", "is_available", "created_at"]

    def validate_published_year(self, value):
        if value < 1450 or value > 2030:
            raise serializers.ValidationError("Nashr yili 1450 va 2030 oralig'ida bo'lishi kerak.")
        return value
