from django.urls import path
from . import views

app_name = 'gallery'

urlpatterns = [
    path('newGallery', views.newGallery, name='newGallery'),
    path('<int:pk>/editGallery', views.editGallery, name='editGallery'),
    path('<int:pk>/deleteGallery', views.deleteGallery, name='deleteGallery'),
]



