from django.db import models
from django.urls import reverse
# Create your models here.
class newData(models.Model):
    name = models.CharField(max_length=100)
    address = models.CharField(max_length=100)

    def get_absolute_url(self):
        return reverse('display_data')
