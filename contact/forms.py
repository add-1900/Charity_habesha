from django import forms
from .models import Donate


class NewDonateForm(forms.ModelForm):
    class Meta():
        model = Donate
        fields = ('bankName', 'account', 'bankLogo')


    bankName = forms.CharField(widget=forms.TextInput(attrs={
        'placeholder': 'Bank name'
    }))

    account = forms.IntegerField(widget=forms.NumberInput(attrs={
        'placeholder': 'Bank account'
    }))

    bankLogo = forms.FileField(widget=forms.FileInput(), required=False)

class EditDonateForm(forms.ModelForm):
    class Meta():
        model = Donate
        fields = ('bankName', 'account', 'bankLogo')


    widgets = {
        'bankName': forms.TextInput(attrs={
            'placeholder': 'bankName'
        }),
        'account': forms.TextInput(attrs={
            'placeholder': 'account'
        }),

        'bankLogo': forms.FileInput()
    }





