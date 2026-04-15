from django.db import models

# Create your models here.
class Song(models.Model):
    title = models.CharField(max_length=50,null=False,blank=False)
    artist = models.CharField(max_length=50,null=False,blank=False)
    description = models.TextField(blank=False)
    lyrics = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    cover = models.ImageField(blank=False)
    link = models.CharField(max_length=100,default="https://open.spotify.com/intl-es/track/2MfrET7Nc3StKQcGoZKqr9?si=8e7c9404720f4acd")

    def __str__(self):
        return self.title