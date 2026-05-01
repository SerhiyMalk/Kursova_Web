from django.db import models
from django.conf import settings





class Book(models.Model):
    title = models.CharField(max_length=255)
    author = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    year = models.IntegerField(null=True, blank=True)

    def __str__(self):
        return self.title

class Shelves(models.Model):
    STATUS_CHOICES = [
        ('Планую прочитати', 'Планую прочитати'),
        ('Читаю', 'Читаю'),
        ('Прочитано', 'Прочитано'),
    ]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='shelves')
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='shelved_by')
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='Планую прочитати')

    class Meta:
        unique_together = ('user', 'book')

class Comments(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='comments')
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='comments')
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created_at']

class ClubBook(models.Model):
    book = models.OneToOneField(Book, on_delete=models.CASCADE, related_name='club_status')
    is_active = models.BooleanField(default=True, verbose_name="Активна зараз")
    started_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Книга клубу"
        verbose_name_plural = "Книги клубу"

    def __str__(self):
        return f"Клубна книга: {self.book.title}"