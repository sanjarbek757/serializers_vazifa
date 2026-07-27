from django.db import models

# Create your models here.
class Telefon(models. Model):
    nomi = models.CharField(max_length=200)
    brend = models.CharField(max_length=50)
    narxi = models.IntegerField()
    xotira = models.IntegerField()