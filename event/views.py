from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Event, Achievement
from .forms import NewEvent, EditEvent, NewAchievement, EditAchievement
from django.contrib.auth.decorators import login_required

@login_required
def addEvent(request):
    if request.method == 'POST':
        form = NewEvent(request.POST,  request.FILES)
        if form.is_valid():
            start_dt = form.cleaned_data['start_datetime']
            end_dt = form.cleaned_data['end_datetime']
            event = form.save(commit=False)
            event.save()
            messages.success(request, "Event created successfully!")
            return redirect('admin_core:event')
    else:
        form = NewEvent()
    return render(request, 'event/add_event.html', {
        'form': form,
        'title': 'New event'
    })


@login_required
def editEvent(request, pk):
    media = get_object_or_404(Event, pk=pk)
    if request.method == 'POST':
        form = EditEvent(request.POST,  request.FILES, instance=media)
        if form.is_valid():
            media.save()
            messages.success(request, "Event updated successfully!")
            return redirect('/admin_core/event')
    else:
        form = EditEvent(instance=media)
    return render(request, 'event/add_event.html', {
        'form': form,
        'title': 'Edit Event',
    })

@login_required
def deleteEvent(request, pk):
    media = get_object_or_404(Event, pk=pk)
    media.delete()
    messages.success(request, "Event deleted successfully!")
    return redirect('/admin_core/event')

@login_required
def addAchievement(request):
    if request.method == 'POST':
        form = NewAchievement(request.POST,  request.FILES)
        if form.is_valid():
            event = form.save(commit=False)
            event.save()
            messages.success(request, "Achievement created successfully!")
            return redirect('admin_core:achievement')
    else:
        form = NewAchievement()
    return render(request, 'event/add_achievement.html', {
        'form': form,
        'title_a': 'New Achievement',
        'title_r': 'New Recognition'
    })


@login_required
def editAchievement(request, pk):
    media = get_object_or_404(Achievement, pk=pk)
    if request.method == 'POST':
        form = EditAchievement(request.POST,  request.FILES, instance=media)
        if form.is_valid():
            media.save()
            messages.success(request, "Achievement updated successfully!")
            return redirect('/admin_core/achievement')
    else:
        form = EditAchievement(instance=media)
    return render(request, 'event/add_achievement.html', {
        'form': form,
        'title': 'Edit Achievement',
    })

@login_required
def deleteAchievement(request, pk):
    media = get_object_or_404(Achievement, pk=pk)
    media.delete()
    messages.success(request, "Achievement deleted successfully!")
    return redirect('/admin_core/achievement')
