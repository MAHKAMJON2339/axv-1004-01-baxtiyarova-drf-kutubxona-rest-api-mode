# Loyiha: DRF Kutubxona REST API (Model, Serializer, ViewSet)
# Muallif: Baxtiyarova Shahrizoda Ixtiyarovna (1004-guruh, 10-sinf)
from django.db import models
from django.contrib.auth.models import User

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=150)
    published_year = models.PositiveIntegerField(default=2024)
    isbn = models.CharField(max_length=32, unique=True)
    available_copies = models.PositiveIntegerField(default=3)
    owner = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name="books_items")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"Book #{self.pk}"
