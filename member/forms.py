from django import forms
from .models import TeamMember, SocialMedia


class NewPlatform(forms.ModelForm):
    class Meta():
        model = SocialMedia
        fields = ('platform', 'url', 'team_member')


    platform = forms.CharField(widget=forms.TextInput(attrs={
        'placeholder': 'Media platform'
    }))

    url = forms.URLField(widget=forms.URLInput(attrs={
        'placeholder': 'Media URL'
    }))


    team_member = forms.ModelChoiceField(
        queryset=TeamMember.objects.all(),
        widget=forms.Select(attrs={
            'placeholder': 'Select Team member'
        })
    )

class EditPlatform(forms.ModelForm):
    class Meta():
        model = SocialMedia
        fields = ('platform', 'url')


    platform = forms.CharField(widget=forms.TextInput(attrs={
        'placeholder': 'Media platform'
    }))

    url = forms.URLField(widget=forms.URLInput(attrs={
        'placeholder': 'Media URL'
    }))




class NewMember(forms.ModelForm):
    class Meta():
        model = TeamMember
        fields = ('name', 'department', 'member_img')


    name = forms.CharField(widget=forms.TextInput(attrs={
        'placeholder': 'Member name'
    }))

    department = forms.CharField(widget=forms.TextInput(attrs={
        'placeholder': 'Member department'
    }))

    member_img = forms.FileField(widget=forms.FileInput())

class EditMember(forms.ModelForm):
    class Meta():
        model = TeamMember
        fields = ('name', 'department', 'member_img')


    name = forms.CharField(widget=forms.TextInput(attrs={
        'placeholder': 'Member name'
    }))

    department = forms.CharField(widget=forms.TextInput(attrs={
        'placeholder': 'Member department'
    }))

    member_img = forms.FileField(widget=forms.FileInput())

