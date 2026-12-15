# Loyiha: DRF Kutubxona REST API (Model, Serializer, ViewSet)
# Muallif: Baxtiyarova Shahrizoda Ixtiyarovna (1004-guruh, 10-sinf)

from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=150)
    published_year = models.PositiveIntegerField()
    isbn = models.CharField(max_length=20, unique=True)
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} ({self.author})"
