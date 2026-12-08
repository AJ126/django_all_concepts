from django.contrib import admin
from adv_concepts_014.models import *
# Register your models here.
@admin.register(studentData)
class studentDataAdmin(admin.ModelAdmin):
    list_display = ['name','address','contact']
    search_fields = ('name','address','contact')
    list_filter = ('name','address','contact')
