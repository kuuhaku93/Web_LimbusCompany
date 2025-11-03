from django import forms
from .models import Blog

class AddBlog(forms.ModelForm):
    class Meta:
        model=Blog
        fields=('Title','Caption','Content')
        widgets={
            'Title': forms.TextInput(attrs={'id':'Title','class':'form-control'}),
            'Caption': forms.TextInput(attrs={'id':'Caption','class':'form-control'}),
            'Content': forms.Textarea(attrs={'id':'Content','class':'form-control'}),
            }

