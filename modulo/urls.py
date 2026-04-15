from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('<int:id>', views.song, name='song_entry'),
    path('create/',views.create_song, name='create_song'),
    path('update/<int:id>',views.update_song, name='update_song'),
    path('delete/<int:id>',views.delete_song, name='delete_song'),
]