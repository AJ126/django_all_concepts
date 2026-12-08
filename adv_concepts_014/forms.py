from django import forms
from adv_concepts_014.models import *

class studentDataForm(forms.ModelForm):
    name = forms.CharField(widget=forms.TextInput(attrs={'class':'form-control'}))
    address = forms.CharField(widget=forms.TextInput(attrs={'class':'form-control'}))
    contact = forms.IntegerField(widget=forms.TextInput(attrs={'class':'form-control'}))
    class Meta:
        model = studentData
        fields =['name','address','contact']
