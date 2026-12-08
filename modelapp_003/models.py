from django.db import models

# Create your models here.
class data(models.Model):
    name = models.CharField(max_length=200)
    address = models.CharField(max_length=200)
    number= models.IntegerField()
