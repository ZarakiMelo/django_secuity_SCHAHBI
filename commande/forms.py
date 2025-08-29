from django import forms
from .models import Produit


class ProduitForm(forms.ModelForm):
    class Meta:
        model = Produit
        fields = [
            'nom',
            'description',
            'prix',
            'stock',
            'actif',
        ]
        widgets = {
            'nom': forms.TextInput(attrs={'placeholder': 'Nom du produit'}),
            'description': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Description'}),
            'prix': forms.NumberInput(attrs={'step': '0.01', 'min': '0'}),
            'stock': forms.NumberInput(attrs={'min': '0'}),
        } 