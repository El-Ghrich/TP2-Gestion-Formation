from django.urls import path
from . import views

app_name = 'formations'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('ajouter/', views.formation_create, name='create'),
    path('modifier/<int:pk>/', views.formation_edit, name='edit'),
    path('supprimer/<int:pk>/', views.formation_delete, name='delete'),
]
