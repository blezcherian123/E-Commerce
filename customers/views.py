from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.contrib.auth.models import User
from .models import Customer
from .serializers import CustomerSerializer, UserSerializer


class CustomerViewSet(viewsets.ModelViewSet):
    queryset = Customer.objects.filter(delete_status=1)
    serializer_class = CustomerSerializer

    @action(detail=False, methods=['post'])
    def register(self, request):
        """Register a new customer"""
        username = request.data.get('username')
        email = request.data.get('email')
        password = request.data.get('password')
        name = request.data.get('name')
        phone = request.data.get('phone', '')

        if not username or not email or not password:
            return Response({'error': 'Missing required fields'}, status=status.HTTP_400_BAD_REQUEST)

        if User.objects.filter(username=username).exists():
            return Response({'error': 'Username already exists'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            user = User.objects.create_user(username=username, email=email, password=password)
            customer = Customer.objects.create(user=user, name=name, phone=phone, address='')
            serializer = CustomerSerializer(customer)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=False, methods=['post'])
    def login(self, request):
        """Login customer"""
        from django.contrib.auth import authenticate
        username = request.data.get('username')
        password = request.data.get('password')

        user = authenticate(username=username, password=password)
        if user is not None:
            customer = Customer.objects.get(user=user)
            serializer = CustomerSerializer(customer)
            return Response(serializer.data)
        return Response({'error': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)
