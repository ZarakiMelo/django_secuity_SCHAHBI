from django.db import models

# Create your models here.


class Produit(models.Model):
    nom = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    prix = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField(default=0)
    actif = models.BooleanField(default=True)

    def save(self, *args, **kwargs):
        if self.stock < 0:
            raise ValueError("Le stock ne peut pas être négatif")
        super().save(*args, **kwargs)

    def __str__(self) -> str:
        return self.nom
