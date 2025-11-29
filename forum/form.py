from django import forms
from .models import Post
from tinymce.widgets import TinyMCE


class PostModelForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ["title", "post_cate", "content"]
        # widgets = {'content': TinyMCE()}
