from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Product
from .serializers import ProductSerializer, ProductListSerializer


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.filter(delete_status=1)
    serializer_class = ProductSerializer

    def get_serializer_class(self):
        if self.action == 'list':
            return ProductListSerializer
        return ProductSerializer

    @action(detail=False, methods=['get'])
    def featured(self, request):
        """Get featured products (sorted by priority)"""
        featured_products = self.queryset.order_by('-priority')[:6]
        serializer = ProductListSerializer(featured_products, many=True)
        return Response(serializer.data)

    def list(self, request, *args, **kwargs):
        """Get all products"""
        return super().list(request, *args, **kwargs)
