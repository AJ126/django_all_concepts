from django.contrib import admin
from media_app_015.models import *
# Register your models here.
@admin.register(info)
class infoAdmin(admin.ModelAdmin):
    list_display =['name','image']
