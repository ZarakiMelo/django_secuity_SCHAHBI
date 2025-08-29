from rest_framework.permissions import BasePermission


class IsAdminOrStockGroup(BasePermission):
    message = "Accès réservé aux groupes autorisés."

    def has_permission(self, request, view):
        user = request.user
        return user.is_authenticated and user.groups.filter(name__in=['admins', 'gestion-stock']).exists() 