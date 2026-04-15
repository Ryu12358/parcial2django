from django.forms import ModelForm
from .models import Song

class SongForm(ModelForm):
    class Meta:
        model = Song
        fields = '__all__'

class SongFormText(ModelForm):
    class Meta:
        model = Song
        exclude = ["cover"]
