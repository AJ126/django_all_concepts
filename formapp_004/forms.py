from django import forms
from django.core import validators

class dataForm(forms.Form):
    name = forms.CharField()
    address = forms.CharField()
    number = forms.IntegerField()

#explicit validation
class formValidation(forms.Form):
    name = forms.CharField()
    address = forms.CharField()

    def clean_name(self):
        input = self.cleaned_data['name']
        if len(input)<4:
            raise forms.ValidationError('the minimum characters of name is 4')
        return input
#inbuilt validation
class validation_form(forms.Form):
    name = forms.CharField()
    number = forms.IntegerField()
    message = forms.CharField(widget=forms.Textarea, validators=[validators.MaxLengthValidator(40)])


def start_with_s(value):
    if value[0].lower() !='s':
        raise forms.ValidationError('please start name with s')

class custom_validation(forms.Form):
    name = forms.CharField(validators=[start_with_s])
    number = forms.IntegerField()
    address = forms.CharField()
