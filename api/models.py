from datetime import timezone
from django.db import models


# Create your models here.


class Store(models.Model):
    store_id = models.IntegerField(unique=True)
    store_location = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.store_id} - {self.store_location}"

class Product(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    store = models.ForeignKey(Store, related_name='products', on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.name} - ${self.price} (Store ID: {self.store.store_id})"

class User(models.Model):
    user_id = models.IntegerField(unique=True)
    user_name = models.CharField(max_length=100)
    user_email = models.EmailField(unique=True)

    def __str__(self):
        return self.user_name
