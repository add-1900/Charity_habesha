from django.urls import path
from . import views

app_name = 'contact'

urlpatterns = [
    path('newDonate', views.newDonate, name='newDonate'),
    path('<int:pk>/editDonate', views.editDonate, name='editDonate'),
    path('<int:pk>/deleteDonate', views.deleteDonate, name='deleteDonate'),
]



