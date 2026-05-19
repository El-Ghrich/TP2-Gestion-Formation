from django.urls import path
from . import views

app_name = 'etudiants'

urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('formations_etudiant/', views.liste_formations, name='liste_formations'),
    path('inscrire/<int:pk>/', views.inscrire, name='inscrire'),
    path('desinscrire/', views.desinscrire, name='desinscrire'),
]
