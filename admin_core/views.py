from django.shortcuts import render, redirect
from django.core.paginator import Paginator
from gallery.models import Gallery, Category
from event.models import Event, Achievement
from member.models import TeamMember, SocialMedia
from contact.models import Donate
from core.models import Message
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth import update_session_auth_hash
from .forms import UsernameChangeForm
from django.contrib import messages

@login_required
def dashboard(request):
    msgs = Message.objects.all()
    donates = Donate.objects.all()
    galleries = Gallery.objects.all()
    members = TeamMember.objects.all()
    total_msg = msgs.count()
    total_doante = donates.count()
    total_gallery = galleries.count()
    total_members = members.count()
    return render(request, 'admin_core/dashboard.html', {
        'total_msg': total_msg,
        'total_doante': total_doante,
        'total_gallery': total_gallery,
        'total_members': total_members,
    })

@login_required
def gallery(request):
    galleries = Gallery.objects.all().order_by('-id')
    paginator = Paginator(galleries, 4)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    categories = Category.objects.all()
    return render(request, 'admin_core/gallery.html', {
        'galleries': galleries,
        'categories': categories,
        'page_obj': page_obj
    })


@login_required
def message(request):
    msgs = Message.objects.all().order_by('-id')
    paginator = Paginator(msgs, 3)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'admin_core/message.html', {
        'msgs': msgs,
        'page_obj': page_obj
    })

@login_required
def bank(request):
   donates = Donate.objects.all().order_by('-id')
   return render(request, 'admin_core/banks.html', {
       'donates': donates
   })

@login_required
def event(request):
    events = Event.objects.all().order_by('-id')
    paginator = Paginator(events, 3)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'admin_core/event.html', {
        'events': events,
        'page_obj': page_obj
    })


@login_required
def achievement(request):
   achievements = Achievement.objects.all().order_by('-id')
   return render(request, 'admin_core/achievement.html', {
       'achievements': achievements
   })



@login_required
def member(request):
    members = TeamMember.objects.all().order_by('-id')
    member_paginator = Paginator(members, 2) 
    member_page_number = request.GET.get('member_page')
    member_page_obj = member_paginator.get_page(member_page_number)

    platforms = SocialMedia.objects.all().order_by('-id')
    platform_paginator = Paginator(platforms, 2) 
    platform_page_number = request.GET.get('platform_page')
    platform_page_obj = platform_paginator.get_page(platform_page_number)

    return render(request, 'admin_core/member.html', {
        'member_page_obj': member_page_obj,
        'platform_page_obj': platform_page_obj,
    })




@login_required
def setting(request):
    if request.method == 'POST':
        if 'username_submit' in request.POST:
            username_form = UsernameChangeForm(request.POST, instance=request.user)
            password_form = PasswordChangeForm(request.user)  
            if username_form.is_valid():
                username_form.save()
                messages.success(request, "Profile updated successfully!")
                return redirect('admin_core:setting')

        elif 'password_submit' in request.POST:
            password_form = PasswordChangeForm(request.user, request.POST)
            username_form = UsernameChangeForm(instance=request.user)
            if password_form.is_valid():
                user = password_form.save()
                update_session_auth_hash(request, user)
                messages.success(request, "Profile updated successfully!")  
                return redirect('admin_core:setting')

    else:
        username_form = UsernameChangeForm(instance=request.user)
        password_form = PasswordChangeForm(request.user)

    return render(request, 'admin_core/setting.html', {
        'username_form': username_form,
        'password_form': password_form,
    })



def login(request):
    return render(request, "admin_core/login.html")

