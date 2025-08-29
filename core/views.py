from django.shortcuts import render, redirect, get_object_or_404
from commande.models import Produit
from django.contrib.auth.decorators import user_passes_test
from commande.forms import ProduitForm
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.contrib import messages

# Create your views here.



def home(request):
    produits = Produit.objects.filter(stock__gt=0, actif=True).order_by('nom')
    has_gestion_access = (
        request.user.is_authenticated and 
        request.user.groups.filter(name__in=['admins', 'gestion-stock']).exists()
    )
    context = {"produits": produits, "has_gestion_access": has_gestion_access}
    return render(request, 'core/home.html', context)


def _has_gestion_access(user):
    return user.is_authenticated and user.groups.filter(name__in=['admins', 'gestion-stock']).exists()


@user_passes_test(_has_gestion_access, login_url='authentification:login')
def gestion(request):
    produits_qs = Produit.objects.all().order_by('nom')
    page = request.GET.get('page', 1)
    paginator = Paginator(produits_qs, 12)
    try:
        produits = paginator.page(page)
    except PageNotAnInteger:
        produits = paginator.page(1)
    except EmptyPage:
        produits = paginator.page(paginator.num_pages)
    return render(request, 'core/gestion.html', {"produits": produits})


@user_passes_test(_has_gestion_access, login_url='authentification:login')
def produit_create(request):
    if request.method == 'POST':
        form = ProduitForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Produit créé avec succès.')
            return redirect('core:gestion')
        else:
            messages.error(request, 'Veuillez corriger les erreurs du formulaire.')
    else:
        form = ProduitForm()
    return render(request, 'core/produit_form.html', {"form": form, "mode": "create"})


@user_passes_test(_has_gestion_access, login_url='authentification:login')
def produit_update(request, pk: int):
    produit = get_object_or_404(Produit, pk=pk)
    if request.method == 'POST':
        form = ProduitForm(request.POST, instance=produit)
        if form.is_valid():
            form.save()
            messages.success(request, 'Produit mis à jour avec succès.')
            return redirect('core:gestion')
        else:
            messages.error(request, 'Veuillez corriger les erreurs du formulaire.')
    else:
        form = ProduitForm(instance=produit)
    return render(request, 'core/produit_form.html', {"form": form, "mode": "update", "produit": produit})


@user_passes_test(_has_gestion_access, login_url='authentification:login')
def produit_delete(request, pk: int):
    produit = get_object_or_404(Produit, pk=pk)
    if request.method == 'POST':
        produit.delete()
        messages.success(request, 'Produit supprimé avec succès.')
        return redirect('core:gestion')
    return render(request, 'core/produit_confirm_delete.html', {"produit": produit})


def cart(request):
    has_gestion_access = (
        request.user.is_authenticated and 
        request.user.groups.filter(name__in=['admins', 'gestion-stock']).exists()
    )
    return render(request, 'core/cart.html', {"has_gestion_access": has_gestion_access})
