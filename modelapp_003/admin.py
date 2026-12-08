from django.contrib import admin
from modelapp_003.models import *
# Register your models here.
class dataAdmin(admin.ModelAdmin):
    list_display =['name','address','number']
admin.site.register(data, dataAdmin)
