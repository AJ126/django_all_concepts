from django.contrib import admin
from ormapp_011.models import *
# Register your models here
@admin.register(ormdata)
class ormdataAdmin(admin.ModelAdmin):
    list_display =['name','address','contact']
