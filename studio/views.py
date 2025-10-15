from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib import messages
from django.core.files.base import ContentFile
from .models import Artwork
from .forms import ArtworkForm, SignUpForm
import base64

def home(request):
    latest = Artwork.objects.filter(is_public=True).order_by('-created_at')[:12]
    return render(request, 'studio/home.html', {'latest': latest})

@login_required
def canvas(request):
    return render(request, 'studio/canvas.html')

@login_required
def save_canvas(request):
    if request.method == 'POST':
        data_url = request.POST.get('data_url')
        title = request.POST.get('title', 'Untitled')
        if not data_url or not data_url.startswith('data:image'):
            messages.error(request, 'No image data received.')
            return redirect('canvas')
        # data:image/png;base64,....
        header, b64 = data_url.split(',', 1)
        ext = 'png' if 'png' in header else 'jpg'
        img_bytes = base64.b64decode(b64)
        art = Artwork(created_by=request.user, title=title, is_public=True)
        art.image.save(f"canvas.{ext}", ContentFile(img_bytes), save=True)
        messages.success(request, 'Artwork saved!')
        return redirect('art_detail', pk=art.pk)
    return redirect('canvas')

@login_required
def upload_art(request):
    if request.method == 'POST':
        form = ArtworkForm(request.POST, request.FILES)
        if form.is_valid():
            art = form.save(commit=False)
            art.created_by = request.user
            art.save()
            messages.success(request, 'Artwork uploaded.')
            return redirect('art_detail', pk=art.pk)
    else:
        form = ArtworkForm()
    return render(request, 'studio/upload.html', {'form': form})

def gallery(request):
    arts = Artwork.objects.filter(is_public=True).order_by('-created_at')
    return render(request, 'studio/gallery.html', {'arts': arts})

@login_required
def my_art(request):
    arts = Artwork.objects.filter(created_by=request.user).order_by('-created_at')
    return render(request, 'studio/my.html', {'arts': arts})

def art_detail(request, pk):
    art = get_object_or_404(Artwork, pk=pk)
    return render(request, 'studio/detail.html', {'art': art})

@login_required
def art_delete(request, pk):
    art = get_object_or_404(Artwork, pk=pk, created_by=request.user)
    if request.method == 'POST':
        art.delete()
        messages.info(request, 'Artwork deleted.')
        return redirect('my_art')
    return render(request, 'studio/delete_confirm.html', {'art': art})

def signup(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            login(request, user)
            return redirect('home')
    else:
        form = SignUpForm()
    return render(request, 'studio/signup.html', {'form': form})
