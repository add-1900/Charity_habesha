from django import forms
from .models import Gallery, Category


class NewGallery(forms.ModelForm):
    class Meta():
        model = Gallery
        fields = ('category', 'caption', 'media_file')

    category = forms.ModelChoiceField(
        queryset=Category.objects.all(),
        widget=forms.Select(attrs={
            'placeholder': 'Select category'
        })
    )

    caption = forms.CharField(widget=forms.TextInput(attrs={
        'placeholder': 'Media Caption'
    }))

    media_file = forms.FileField(widget=forms.FileInput())


class EditGallery(forms.ModelForm):
    class Meta():
        model = Gallery
        fields = ('caption', 'media_file')

    caption = forms.CharField(widget=forms.TextInput(attrs={
        'placeholder': 'Media Caption'
    }))

    media_file = forms.FileField(widget=forms.FileInput())



