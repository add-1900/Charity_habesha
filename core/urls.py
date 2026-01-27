
from django.contrib import admin
from django.urls import path
from django import views
from .views import *
from . import views

urlpatterns = [
    path('', Index.as_view(), name = 'index'),
    path('about/', About.as_view(), name = 'about'),
    path('team/', Team.as_view(), name = 'team'),
    path('gallery/', Gallery.as_view(), name = 'gallery'),
    # path('blog/', Blog.as_view(), name = 'blog'),
    path('achievement/', Achievement.as_view(), name = 'achievement'),
    path('blog-detail/<int:pk>/', BlogDetail.as_view(), name = 'blog_detail'),
    path('event/', Event.as_view(), name = 'event'),
    path('contact/', Contact.as_view(), name = 'contact'),
    path('<int:pk>/deleteMessage', views.deleteMessage, name='deleteMessage'),
]
