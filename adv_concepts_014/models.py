from django.db import models
from django.urls import reverse

# Create your models here.
class studentData(models.Model):
    name = models.CharField(max_length=100)
    address = models.CharField(max_length=100)
    contact = models.IntegerField()

    def get_update_url(self):
        return reverse('update_data', args=[str(self.id)])

    def get_delete_url(self):
        return reverse('delete_data',args=[str(self.id)])
