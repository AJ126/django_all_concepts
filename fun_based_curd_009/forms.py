from django import forms
from fun_based_curd_009.models import *

class bhaktalistForm(forms.ModelForm):
    name = forms.CharField(widget=forms.TextInput(attrs={'class':'form-control'}))
    address = forms.CharField(widget=forms.TextInput(attrs={'class':'form-control'}))
    contact = forms.IntegerField(widget=forms.TextInput(attrs={'class':'form-control'}))
    class Meta:
        model = bhaktalist
        fields = ['name','address','contact']
