from django.urls import path
from . import views

app_name = 'member'

urlpatterns = [
    path('newMember', views.newMember, name='newMember'),
    path('<int:pk>/editMember', views.editMember, name='editMember'),
    path('<int:pk>/deleteMember', views.deleteMember, name='deleteMember'),
    path('newPlatform', views.newPlatform, name='newPlatform'),
    path('<int:pk>/editPlatform', views.editPlatform, name='editPlatform'),
    path('<int:pk>/deletePlatform', views.deletePlatform, name='deletePlatform'),
]



