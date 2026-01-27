from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Gallery
from .forms import NewGallery, EditGallery

@login_required
def newGallery(request):
    if request.method == 'POST':
        form = NewGallery(request.POST,  request.FILES)
        if form.is_valid():
            media = form.save(commit=False)
            media.created_by = request.user
            media.save()
            messages.success(request, "Gallery created successfully!")
            return redirect('admin_core:gallery')
    else:
        form = NewGallery()
    return render(request, 'gallery/gallery_form.html', {
        'form': form,
        'title': 'New Gallery',
    })

@login_required
def editGallery(request, pk):
    media = get_object_or_404(Gallery, pk=pk)
    if request.method == 'POST':
        form = EditGallery(request.POST,  request.FILES, instance=media)
        if form.is_valid():
            media.save()
            messages.success(request, "Gallery updated successfully!")
            return redirect('/admin_core/gallery')
    else:
        form = EditGallery(instance=media)
    return render(request, 'gallery/gallery_form.html', {
        'form': form,
        'title': 'Edit Gallery',
    })

@login_required
def deleteGallery(request, pk):
    media = get_object_or_404(Gallery, pk=pk, created_by=request.user)
    media.delete()
    messages.success(request, "Gallery deleted successfully!")
    return redirect('/admin_core/gallery')


