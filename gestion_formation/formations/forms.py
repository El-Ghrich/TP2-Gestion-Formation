from django import forms
from .models import Formation


class FormationForm(forms.ModelForm):
    class Meta:
        model = Formation
        fields = ['titre', 'duree', 'prix']
        widgets = {
            'titre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Titre de la formation'}),
            'duree': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Durée (heures)'}),
            'prix': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Prix (DZD)'}),
        }
