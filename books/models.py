from django.db import models
from django.core.validators import MinValueValidator
# Create your models here.


class Category(models.Model):
    name = models.CharField(max_length=120)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Category'
        verbose_name_plural = 'Categories'
        ordering = ['-id']


class Book(models.Model):
    LANGUAGES = (
        ('uz', 'Uzbek'),
        ('en', 'English'),
        ('ru', 'Russian'),
    )

    title = models.CharField(max_length=150)
    author = models.CharField(max_length=120)
    description = models.TextField(null=True, blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2,
                                validators=[MinValueValidator(0)])
    quantity = models.IntegerField(default=1)
    language = models.CharField(max_length=10, choices=LANGUAGES, default='uz')
    category = models.ForeignKey(Category, on_delete=models.CASCADE, null=True, blank=True)
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    image = models.ImageField(upload_to='books/', null=True, blank=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Book'
        verbose_name_plural = 'Books'
        ordering = ['-id']
        db_table = 'books'