"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.contrib.staticfiles.urls import staticfiles_urlpatterns
from django.views.generic import RedirectView
import os
from rest_framework.routers import DefaultRouter
from commande.views import ProduitViewSet, PublicProduitViewSet
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
    TokenVerifyView,
)

ADMIN_URL = os.getenv('ADMIN_URL', 'admin/')
router = DefaultRouter()
router.register(r'produits', ProduitViewSet, basename='produit')

public_router = DefaultRouter()
public_router.register(r'produits', PublicProduitViewSet, basename='public-produit')
urlpatterns = [
    path(ADMIN_URL, admin.site.urls),
    path('auth/', include('authentification.urls')),
    path('', include('core.urls')),
    path('api/', include(router.urls)),
    path('api/public/', include(public_router.urls)),
    path('api/auth/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/auth/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/auth/verify/', TokenVerifyView.as_view(), name='token_verify'),
]

# Serve static files during development using staticfiles finders
if settings.DEBUG:
    urlpatterns += staticfiles_urlpatterns()


