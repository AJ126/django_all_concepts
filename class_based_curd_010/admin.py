from django.contrib import admin
from class_based_curd_010.models import *
# Register your models here.
@admin.register(newData)
class newDataAdmin(admin.ModelAdmin):
    list_display=('name','address')
