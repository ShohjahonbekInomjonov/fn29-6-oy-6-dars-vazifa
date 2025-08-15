from django.db import models

# Create your models here.

class Genre(models.Model):
    name = models.CharField(max_length=255)

    class Meta:
        ordering = ['name']
        verbose_name = 'Janr'
        verbose_name_plural = 'Jarnlar'
        db_table = 'janrlar'

    def __str__(self) -> str:
        return f"{self.name}"


class Author(models.Model):
    fullname = models.CharField(max_length=255)
    image = models.ImageField(upload_to='images/', null=True, blank=True)

    class Meta:
        ordering = ['fullname']
        verbose_name = 'Muallif'
        verbose_name_plural = 'Mualliflar'
        db_table = 'mualliflar'


    def __str__(self) -> str:
        return f"{self.fullname}"


class Book(models.Model):
    title = models.CharField(max_length=255)
    year = models.IntegerField()
    price = models.DecimalField(max_digits=8, decimal_places=3)
    picture = models.ImageField(upload_to='images/', null=True, blank=True)
    genre = models.ForeignKey(Genre, on_delete=models.CASCADE)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)

    class Meta:
        ordering = ['-year']
        verbose_name = 'Kitob'
        verbose_name_plural = 'Kitoblar'
        db_table = 'kitoblar'

    def __str__(self) -> str:
        return f"{self.title}"