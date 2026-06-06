from django import forms
from .models import GuestBook


class GuestBookForm(forms.ModelForm):
    class Meta:
        model = GuestBook
        fields = ['author_name', 'author_email', 'text']


class SearchForm(forms.Form):
    author_name = forms.CharField(
        label='',
        required=False
    )