from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from .models import Formation
from .forms import FormationForm


def is_admin(user):
    """Vérifie si l'utilisateur est un administrateur (is_staff)."""
    return user.is_authenticated and user.is_staff


@login_required
@user_passes_test(is_admin)
def dashboard(request):
    print("formations hit")
    """Tableau de bord administrateur — liste de toutes les formations."""
    formations = Formation.objects.all()
    return render(request, 'formations/dashboard.html', {'formations': formations})


@login_required
@user_passes_test(is_admin)
def formation_create(request):
    """Créer une nouvelle formation."""
    form = FormationForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, "Formation créée avec succès.")
        return redirect('formations:dashboard')
    return render(request, 'formations/form.html', {'form': form, 'title': 'Ajouter une Formation'})


@login_required
@user_passes_test(is_admin)
def formation_edit(request, pk):
    """Modifier une formation existante."""
    formation = get_object_or_404(Formation, pk=pk)
    form = FormationForm(request.POST or None, instance=formation)
    if form.is_valid():
        form.save()
        messages.success(request, "Formation mise à jour.")
        return redirect('formations:dashboard')
    return render(request, 'formations/form.html', {'form': form, 'title': 'Modifier la Formation'})


@login_required
@user_passes_test(is_admin)
def formation_delete(request, pk):
    """Supprimer une formation."""
    formation = get_object_or_404(Formation, pk=pk)
    if request.method == 'POST':
        formation.delete()
        messages.success(request, "Formation supprimée.")
        return redirect('formations:dashboard')
    return render(request, 'formations/confirm_delete.html', {'formation': formation})
