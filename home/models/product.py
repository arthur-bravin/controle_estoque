from django.db import models
from .deposit import Deposit


class Product(models.Model):
    name = models.CharField(max_length=60)
    deposit = models.ForeignKey(
        Deposit, 
        on_delete=models.PROTECT
    )
    quantity = models.FloatField