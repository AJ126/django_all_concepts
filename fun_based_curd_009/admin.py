from django.contrib import admin
from fun_based_curd_009.models import *
# Register your models here.
@admin.register(bhaktalist)
class bhaktalistAdmin(admin.ModelAdmin):
    list_display = ['name','address','contact']
