from django.shortcuts import render
from rest_framework import viewsets, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from django.db.models import Q
from .models import Produit
from .serializers import ProduitSerializer
from .permissions import IsAdminOrStockGroup


# Create your views here.

class ProduitViewSet(viewsets.ModelViewSet):
    queryset = Produit.objects.all()
    serializer_class = ProduitSerializer
    permission_classes = [IsAdminOrStockGroup]
    throttle_scope = 'products'
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['nom', 'description']
    ordering_fields = ['prix', 'stock', 'nom']

    # Now all methods require auth+group; show full queryset to authorized users

    @action(detail=False, methods=['get'])
    def all(self, request):
        produits = self.get_queryset()
        serializer = self.get_serializer(produits, many=True)
        return Response(serializer.data)


class PublicProduitViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Produit.objects.filter(actif=True, stock__gt=0)
    serializer_class = ProduitSerializer
    permission_classes = [AllowAny]
    throttle_scope = 'public'
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['nom', 'description']
    ordering_fields = ['prix', 'stock', 'nom']

    def get_queryset(self):
        qs = super().get_queryset()
        min_price = self.request.query_params.get('min_price')
        max_price = self.request.query_params.get('max_price')
        if min_price:
            try:
                qs = qs.filter(prix__gte=min_price)
            except ValueError:
                pass
        if max_price:
            try:
                qs = qs.filter(prix__lte=max_price)
            except ValueError:
                pass
        return qs
