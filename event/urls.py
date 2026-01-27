from django.urls import path
from . import views

app_name = 'event'

urlpatterns = [
    path('addEvent', views.addEvent, name='addEvent'),
    path('addAchievementt', views.addAchievement, name='addAchievement'),
    path('<int:pk>/editEvent', views.editEvent, name='editEvent'),
    path('<int:pk>/editAchievement', views.editAchievement, name='editAchievement'),
    path('<int:pk>/deleteEvent', views.deleteEvent, name='deleteEvent'),
    path('<int:pk>/deleteAchievement', views.deleteAchievement, name='deleteAchievement'),
]



