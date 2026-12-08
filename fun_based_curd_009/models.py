from django.db import models

# Create your models here.
class bhaktalist(models.Model):
    name = models.CharField(max_length=100)
    address = models.CharField(max_length=100)
    contact = models.IntegerField()
