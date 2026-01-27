from django import forms
from .models import Message

class MessageForm(forms.ModelForm):
    class Meta():
        model = Message
        fields = ('name', 'email', 'message')

    message = forms.CharField(widget=forms.Textarea(attrs={
        'style': 'color: #000; height: 15dvh',
    }))