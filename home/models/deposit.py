from django.db import models


class Deposit(models.Model):
    name = models.CharField(max_length=60)
    code = models.CharField(max_length=12)