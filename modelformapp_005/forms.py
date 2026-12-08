from django import forms
from modelformapp_005.models import *

class studentInfoForm(forms.ModelForm):
    class Meta:
        model = studentInfo
        fields ='__all__'

#inculde fields show limited fields
class inculdeForm(forms.ModelForm):
    class Meta:
        model = studentInfo
        fields =('name',)

# exculde fields which you dont want to show
class exculdeForm(forms.ModelForm):
    class Meta:
        model = studentInfo
        exclude =['standerd']

# add widget
class add_widget_into_form(forms.ModelForm):
    name = forms.CharField(widget=forms.TextInput(attrs={'class':'form-control'}))
    address = forms.CharField(widget=forms.TextInput(attrs={'class':'form-control'}))
    standerd = forms.CharField(widget=forms.TextInput(attrs={'class':'form-control'}))
    class Meta:
        model = studentInfo
        fields =['name','address','standerd']
