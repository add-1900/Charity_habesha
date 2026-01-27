from django.shortcuts import render, redirect,get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import TeamMember, SocialMedia
from .forms import NewPlatform, NewMember, EditMember, EditPlatform
from django.contrib import messages

@login_required
def newPlatform(request):
    if request.method == 'POST':
        form = NewPlatform(request.POST,  request.FILES)
        if form.is_valid():
            media = form.save(commit=False)
            media.created_by = request.user
            media.save()
            messages.success(request, "Platform created successfully!")
            return redirect('admin_core:member')
    else:
        form = NewPlatform()
    return render(request, 'member/platform_form.html', {
        'form': form,
        'title': 'New Platform',
    })

@login_required
def editPlatform(request, pk):
    media = get_object_or_404(SocialMedia, pk=pk)
    if request.method == 'POST':
        form = EditPlatform(request.POST,  request.FILES, instance=media)
        if form.is_valid():
            media.save()
            messages.success(request, "Platform updated successfully!")
            return redirect('/admin_core/member')
    else:
        form = EditPlatform(instance=media)
    return render(request, 'member/platform_form.html', {
        'form': form,
        'title': 'Edit Platform',
    })

@login_required
def deletePlatform(request, pk):
    media = get_object_or_404(SocialMedia, pk=pk)
    media.delete()
    messages.success(request, "Platform deleted successfully!")
    return redirect('/admin_core/member')

@login_required
def newMember(request):
    if request.method == 'POST':
        form = NewMember(request.POST,  request.FILES)
        if form.is_valid():
            media = form.save(commit=False)
            media.save()
            messages.success(request, "Member created successfully!")
            return redirect('admin_core:member')
    else:
        form = NewMember()
    return render(request, 'member/member_form.html', {
        'form': form,
        'title': 'New Member',
    })

@login_required
def editMember(request, pk):
    media = get_object_or_404(TeamMember, pk=pk)
    if request.method == 'POST':
        form = EditMember(request.POST,  request.FILES, instance=media)
        if form.is_valid():
            media.save()
            messages.success(request, "Member updated successfully!")
            return redirect('/admin_core/member')
    else:
        form = EditMember(instance=media)
    return render(request, 'member/member_form.html', {
        'form': form,
        'title': 'Edit Member',
    })

@login_required
def deleteMember(request, pk):
    media = get_object_or_404(TeamMember, pk=pk)
    media.delete()
    messages.success(request, "Member deleted successfully!")
    return redirect('/admin_core/member')