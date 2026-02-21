from rest_framework import serializers
from .models import Cart, OrderedItem
from products.serializers import ProductSerializer


class OrderedItemSerializer(serializers.ModelSerializer):
    product = ProductSerializer(read_only=True)
    product_id = serializers.IntegerField(write_only=True)

    class Meta:
        model = OrderedItem
        fields = ['id', 'product', 'product_id', 'quantity']


class CartSerializer(serializers.ModelSerializer):
    items = OrderedItemSerializer(many=True, read_only=True)

    class Meta:
        model = Cart
        fields = ['id', 'owner', 'items', 'delete_status', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']
