from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Cart, OrderedItem
from .serializers import CartSerializer, OrderedItemSerializer
from products.models import Product


class CartViewSet(viewsets.ModelViewSet):
    serializer_class = CartSerializer

    def get_queryset(self):
        # Filter by customer (implement authentication later)
        return Cart.objects.all()

    @action(detail=False, methods=['get', 'post'])
    def add_item(self, request):
        """Add item to cart"""
        product_id = request.data.get('product_id')
        quantity = request.data.get('quantity', 1)

        try:
            product = Product.objects.get(id=product_id)
            # Create or get cart (for now, get or create first cart)
            cart, created = Cart.objects.get_or_create(id=1)
            
            # Check if item already in cart
            ordered_item, created = OrderedItem.objects.get_or_create(
                cart=cart,
                product=product,
                defaults={'quantity': quantity}
            )
            
            if not created:
                ordered_item.quantity += quantity
                ordered_item.save()

            serializer = CartSerializer(cart)
            return Response(serializer.data)
        except Product.DoesNotExist:
            return Response({'error': 'Product not found'}, status=status.HTTP_404_NOT_FOUND)

    @action(detail=False, methods=['post'])
    def remove_item(self, request):
        """Remove item from cart"""
        item_id = request.data.get('item_id')
        try:
            item = OrderedItem.objects.get(id=item_id)
            cart = item.cart
            item.delete()
            serializer = CartSerializer(cart)
            return Response(serializer.data)
        except OrderedItem.DoesNotExist:
            return Response({'error': 'Item not found'}, status=status.HTTP_404_NOT_FOUND)

    @action(detail=False, methods=['post'])
    def update_item(self, request):
        """Update item quantity in cart"""
        item_id = request.data.get('item_id')
        quantity = request.data.get('quantity')
        
        try:
            item = OrderedItem.objects.get(id=item_id)
            if quantity <= 0:
                item.delete()
            else:
                item.quantity = quantity
                item.save()
            
            cart = item.cart if quantity > 0 else Cart.objects.get(id=1)
            serializer = CartSerializer(cart)
            return Response(serializer.data)
        except OrderedItem.DoesNotExist:
            return Response({'error': 'Item not found'}, status=status.HTTP_404_NOT_FOUND)
