from django.contrib.auth.models import User
from django.db import models

from ecommerceapp.models import Product


# Create your models here.

class order(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    total = models.DecimalField(max_digits=10, decimal_places=2)
    purchase_date = models.DateField()
    order_status = models.CharField(max_length=100)


class  cart(models.Model):
    order_number=models.ForeignKey(order, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    quantity = models.IntegerField()
    total = models.DecimalField(max_digits=10, decimal_places=2)
    payment_date = models.DateField()
    payment_method=models.CharField(max_length=100)
    payment_status=models.CharField(max_length=100)
    transaction_number=models.CharField(max_length=100)
    order_status=models.CharField(max_length=100)