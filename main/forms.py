import django.forms as forms
import main.models as models

class PostForm(forms.ModelForm):
    class Meta:
        model = models.Post
        fields = ['title', 'description', 'tag']