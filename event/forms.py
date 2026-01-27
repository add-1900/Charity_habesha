from django import forms
from .models import Event, Achievement



class NewEvent(forms.ModelForm):
    class Meta():
        model = Event
        fields = ('image', 'title', 'description', 'date', 'start_time', 'end_time', 'location')


    image = forms.FileField(widget=forms.FileInput())

    title = forms.CharField(widget=forms.TextInput(attrs={
        'placeholder': 'Event Title'
    }))

    description = forms.CharField(widget=forms.Textarea(attrs={
        'placeholder': 'About Event...'
    }))

    date = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date'}),
        input_formats=['%Y-%m-%d']
    )

    start_time = forms.TimeField(
        widget=forms.TimeInput(attrs={'type': 'time'}),
        input_formats=['%H:%M', '%H:%M:%S']
    )

    end_time = forms.TimeField(
        widget=forms.TimeInput(attrs={'type': 'time'}),
        input_formats=['%H:%M', '%H:%M:%S']
    )

    location = forms.CharField(widget=forms.TextInput(attrs={
        'placeholder': 'Event Location'
    }))


class EditEvent(forms.ModelForm):
    class Meta():
        model = Event
        fields = ('image', 'title', 'description', 'date', 'start_time', 'end_time', 'location')


    image = forms.FileField(widget=forms.FileInput())

    title = forms.CharField(widget=forms.TextInput(attrs={
        'placeholder': 'Event Title'
    }))

    description = forms.CharField(widget=forms.Textarea(attrs={
        'placeholder': 'About Event...'
    }))

    date = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date'}),
        input_formats=['%Y-%m-%d']
    )

    start_time = forms.TimeField(
        widget=forms.TimeInput(attrs={'type': 'time'}),
        input_formats=['%H:%M', '%H:%M:%S']
    )

    end_time = forms.TimeField(
        widget=forms.TimeInput(attrs={'type': 'time'}),
        input_formats=['%H:%M', '%H:%M:%S']
    )

    location = forms.CharField(widget=forms.TextInput(attrs={
        'placeholder': 'Event Location'
    }))

class NewAchievement(forms.ModelForm):
    class Meta():
        model = Achievement
        fields = ['achievement_img', 'achievement', 'recognition_img']

    achievement_img = forms.FileField(widget=forms.FileInput(),required=False)

    achievement = forms.CharField(widget=forms.TextInput(attrs={
        'placeholder': 'Achievement'
    }), required=False)

    recognition_img = forms.FileField(widget=forms.FileInput(),required=False)

class EditAchievement(forms.ModelForm):
    class Meta():
        model = Achievement
        fields = ['achievement_img', 'achievement', 'recognition_img']

    achievement_img = forms.FileField(widget=forms.FileInput(),required=False)

    achievement = forms.CharField(widget=forms.TextInput(attrs={
        'placeholder': 'Achievement'
    }), required=False)

    recognition_img = forms.FileField(widget=forms.FileInput(),required=False)
