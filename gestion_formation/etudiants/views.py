from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from formations.models import Formation
from .models import Etudiant
from .forms import EtudiantForm, UserRegisterForm


def login_view(request):
    """Page de connexion."""
    if request.user.is_authenticated:
        return redirect('home')
    form = AuthenticationForm(request, data=request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.get_user()
        login(request, user)
        return redirect('home')
    return render(request, 'etudiants/login.html', {'form': form})


def register_view(request):
    """Inscription d'un nouveau compte étudiant."""
    if request.user.is_authenticated:
        return redirect('home')
    form = UserRegisterForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, f"Bienvenue {user.username} ! Votre compte étudiant a été créé.")
        return redirect('home')
    return render(request, 'etudiants/register.html', {'form': form})


def logout_view(request):
    """Déconnexion."""
    logout(request)
    return redirect('etudiants:login')


def home(request):
    """Page d'accueil — redirige selon le rôle."""
    if not request.user.is_authenticated:
        return redirect('etudiants:login')
    if request.user.is_staff:
        return redirect('formations:dashboard')
    return redirect('etudiants:liste_formations')


@login_required
def liste_formations(request):
    """Liste des formations disponibles pour l'étudiant."""
    if request.user.is_staff:
        return redirect('formations:dashboard')
    formations = Formation.objects.all()
    etudiant = getattr(request.user, 'etudiant', None)
    return render(request, 'etudiants/liste_formations.html', {
        'formations': formations,
        'etudiant': etudiant,
    })


@login_required
def inscrire(request, pk):
    """Inscrire l'étudiant connecté à une formation — simple confirmation."""
    if request.user.is_staff:
        messages.error(request, "Les administrateurs ne peuvent pas s'inscrire à une formation.")
        return redirect('formations:dashboard')

    formation = get_object_or_404(Formation, pk=pk)
    etudiant = getattr(request.user, 'etudiant', None)

    # ── Bloquer si déjà inscrit à une formation ──
    if etudiant and etudiant.formation is not None:
        if etudiant.formation == formation:
            messages.warning(request, f"Vous êtes déjà inscrit(e) à « {formation.titre} ».")
        else:
            messages.error(
                request,
                f"Vous êtes déjà inscrit(e) à « {etudiant.formation.titre} ». "
                "Vous ne pouvez pas vous inscrire à une autre formation."
            )
        return redirect('etudiants:liste_formations')

    if request.method == 'POST':
        user = request.user
        if etudiant:
            etudiant.formation = formation
            etudiant.save()
        else:
            messages.error(request, "Inscription impossible : créez votre profil étudiant.")
            return redirect('etudiants:register')
        messages.success(request, f"Inscription confirmée à « {formation.titre} » !")
        return redirect('etudiants:liste_formations')

    # GET → page de confirmation simple
    return render(request, 'etudiants/inscrire.html', {'formation': formation})


@login_required
def desinscrire(request):
    """Désinscrire l'étudiant de sa formation actuelle."""
    if request.user.is_staff:
        return redirect('formations:dashboard')

    etudiant = getattr(request.user, 'etudiant', None)

    if not etudiant or etudiant.formation is None:
        messages.warning(request, "Vous n'êtes inscrit(e) à aucune formation.")
        return redirect('etudiants:liste_formations')

    if request.method == 'POST':
        formation_titre = etudiant.formation.titre
        etudiant.formation = None
        etudiant.save()
        messages.success(request, f"Vous avez été désinscrit(e) de « {formation_titre} ».")
        return redirect('etudiants:liste_formations')

    # GET → page de confirmation
    return render(request, 'etudiants/desinscrire.html', {'formation': etudiant.formation})
