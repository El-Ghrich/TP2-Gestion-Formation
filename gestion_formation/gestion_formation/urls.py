from django.contrib import admin
from django.urls import path, include
from etudiants import views as etudiant_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', etudiant_views.home, name='home'),
    path('', include('etudiants.urls')),
    path('formations/', include('formations.urls')),
]
