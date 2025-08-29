from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.home, name='home'),
    path('gestion/', views.gestion, name='gestion'),
    path('gestion/produit/add/', views.produit_create, name='produit_add'),
    path('gestion/produit/<int:pk>/edit/', views.produit_update, name='produit_edit'),
    path('gestion/produit/<int:pk>/delete/', views.produit_delete, name='produit_delete'),
    path('panier/', views.cart, name='cart'),
] 