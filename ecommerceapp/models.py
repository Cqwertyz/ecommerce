from django.db import models

# Create your models here.

class category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, unique=True)

    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField(max_length=100)
    category = models.ForeignKey(category, on_delete=models.CASCADE)
    description = models.TextField()
    image= models.ImageField(upload_to="products/", null=True, blank=True)
    price = models.FloatField()

    def __str__(self):
        return self.name

