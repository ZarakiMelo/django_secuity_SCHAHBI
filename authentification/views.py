from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.conf import settings
from .forms import RegistrationForm
from django.contrib.auth.models import Group


@login_required(login_url='authentification:login')
def home_view(request):
    return render(request, 'authentification/home.html')




def register_view(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            code_input = form.cleaned_data.get('admin_code')
            admin_code = getattr(settings, 'ADMIN_SIGNUP_CODE', None)
            stock_code = getattr(settings, 'STOCK_SIGNUP_CODE', None)

            # Si un code est fourni, il doit être valide
            if code_input:
                if code_input == admin_code:
                    admins_group, _ = Group.objects.get_or_create(name='admins')
                    user.save()
                    user.groups.add(admins_group)
                elif code_input == stock_code:
                    stock_group, _ = Group.objects.get_or_create(name='gestion-stock')
                    user.save()
                    user.groups.add(stock_group)
                else:
                    messages.error(request, "Code d'inscription invalide.")
                    return render(request, 'authentification/register.html', {'form': form})
            else:
                user.save()

            login(request, user)
            messages.success(request, 'Compte créé avec succès!')
            return redirect('core:home')
    else:
        form = RegistrationForm()
    return render(request, 'authentification/register.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, 'Connexion réussie!')
            return redirect('core:home')
        else:
            messages.error(request, 'Nom d\'utilisateur ou mot de passe incorrect.')
    return render(request, 'authentification/login.html')


def logout_view(request):
    logout(request)
    messages.info(request, 'Vous avez été déconnecté.')
    return redirect('core:home')
