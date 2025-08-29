from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from commande.models import Produit


class Command(BaseCommand):
    help = "Crée les groupes et assigne les permissions pour les rôles de l'application."

    def handle(self, *args, **options):
        content_type = ContentType.objects.get_for_model(Produit)

        # Créer groupes
        admins_group, _ = Group.objects.get_or_create(name='admins')
        stock_group, _ = Group.objects.get_or_create(name='gestion-stock')

        # Permissions Produit
        perms = Permission.objects.filter(content_type=content_type)
        perm_by_codename = {p.codename: p for p in perms}

        # Donner toutes les permissions Produit aux admins
        for codename in ['add_produit', 'change_produit', 'delete_produit', 'view_produit']:
            perm = perm_by_codename.get(codename)
            if perm:
                admins_group.permissions.add(perm)

        # Donner toutes les permissions Produit au groupe gestion-stock (peut agir comme il veut)
        for codename in ['add_produit', 'change_produit', 'delete_produit', 'view_produit']:
            perm = perm_by_codename.get(codename)
            if perm:
                stock_group.permissions.add(perm)

        self.stdout.write(self.style.SUCCESS('Groupes et permissions configurés.')) 