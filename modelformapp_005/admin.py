from django.contrib import admin
from modelformapp_005.models import *
# Register your models here.
class studentInfoAdmin(admin.ModelAdmin):
    list_display = ['name','address','standerd']
admin.site.register(studentInfo,studentInfoAdmin)
