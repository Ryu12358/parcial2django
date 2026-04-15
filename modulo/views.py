from django.shortcuts import render,redirect
from .models import Song
from .forms import SongForm, SongFormText
from django.contrib.auth.decorators import login_required

# Create your views here.
@login_required
def index(request):
    songs = Song.objects.all().order_by('artist').values()
    return render(request, 'modulo/index.html', {'songs': songs})

@login_required
def song(request, id):
    song = Song.objects.get(id=id)
    link = song.link[39:]
    return render(request, 'modulo/song.html', {'song': song, 'link':link})

@login_required
def create_song(request):
    form = SongForm(request.POST, request.FILES)
    
    if form.is_valid():
        form.save()
        return redirect('index')
        
    return render(request, 'modulo/create.html', {'form':form, 'creando':True})

@login_required
def update_song(request, id):
    song = Song.objects.get(id=id)
    form = SongFormText(request.POST or None, instance=song)
    
    if form.is_valid():
        form.save()
        return redirect('song_entry',id=id)

    return render(request, 'modulo/create.html', {'form':form, 'creando':False})

@login_required
def delete_song(request, id):
    song = Song.objects.get(id=id)
    
    if request.method == "POST":
        song.delete()
        return redirect('index')

    return render(
        request,
        'modulo/delete.html',
        {'song': song}
    )