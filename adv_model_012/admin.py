from django.contrib import admin
from adv_model_012.models import *
# Register your models here.
@admin.register(data)
class dataAdmin(admin.ModelAdmin):
    list_display=['name','address']

@admin.register(Userdata)
class UserdataAdmin(admin.ModelAdmin):
    list_display=['name','contact']

@admin.register(parent)
class parentAdmin(admin.ModelAdmin):
    list_display=['property']

@admin.register(child)
class childAdmin(admin.ModelAdmin):
    list_display=['property','gold']

@admin.register(son)
class sonAdmin(admin.ModelAdmin):
    list_display=['property','gold','diamond']

@admin.register(bank)
class bankAdmin(admin.ModelAdmin):
    list_display=['diposit',]

@admin.register(atm)
class atmAdmin(admin.ModelAdmin):
    list_display=['credit',]

@admin.register(customer)
class customerAdmin(admin.ModelAdmin):
    list_display=['diposit','credit','withdraw']

@admin.register(checkModelManager)
class checkModelManagerAdmin(admin.ModelAdmin):
    list_display=['name','address','contact']

#proxy models
@admin.register(newData)
class newDataAdmin(admin.ModelAdmin):
    list_display=['name','address']

@admin.register(newDataProxy)
class newDataProxyAdmin(admin.ModelAdmin):
    list_display=['name','address']
