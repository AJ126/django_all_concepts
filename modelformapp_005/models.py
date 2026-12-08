from django.db import models

# Create your models here.
class studentInfo(models.Model):
    name = models.CharField(max_length=100)
    address = models.CharField(max_length=100)
    standerd = models.CharField(max_length=100)
