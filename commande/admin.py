from django.contrib import admin

from .models import Produit


@admin.register(Produit)
class ProduitAdmin(admin.ModelAdmin):
    list_display = ("nom", "prix", "stock", "actif")
    list_filter = ("actif",)
    search_fields = ("nom", "description")
