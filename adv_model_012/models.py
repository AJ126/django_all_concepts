from django.db import models

# Create your models here.
class base(models.Model):
    name = models.CharField(max_length=100)

class data(base):
    address = models.CharField(max_length=100)

class Userdata(base):
    contact = models.IntegerField()
# multi level
class parent(models.Model):
    property = models.CharField(max_length=100)

class child(parent):
    gold = models.CharField(max_length=100)

class son(child):
    diamond = models.CharField(max_length=100)
# multiple level
class bank(models.Model):
    bank_id = models.AutoField(primary_key=True)
    diposit = models.IntegerField()

class atm(models.Model):
    atm_id = models.AutoField(primary_key=True)
    credit = models.IntegerField()

class customer(bank, atm):
    withdraw = models.IntegerField()

class CustomManager(models.Manager):
    def get_ordered_name(self):
        return self.order_by('name')

    def get_name_startwith_s(self):
        return self.filter(name__startswith='s')

class checkModelManager(models.Model):
    name = models.CharField(max_length=100)
    address = models.CharField(max_length=100)
    contact = models.IntegerField()
    objects = CustomManager()

class newData(models.Model):
    name = models.CharField(max_length=100)
    address = models.CharField(max_length=100)

class newDataProxy(newData):
    class Meta:
        proxy = True
