from django import forms

class URLForm(forms.Form):
    long_url = forms.URLField(label='Enter URL to shorten', widget=forms.URLInput(attrs={'class': 'form-control'}))
