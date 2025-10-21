from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.db.models import Sum
from django.contrib.auth.models import User
from .models import Product, Cart
from .serializers import ProductSerializer, CartSerializer, UserRegistrationSerializer
from django.shortcuts import render
import logging

logger = logging.getLogger(__name__)

def index(request):
    """Render the main store page"""
    return render(request, 'shop/index.html')


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    
    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [AllowAny()]
        return [IsAuthenticated()]
    
    @action(detail=False, methods=['get'])
    def by_category(self, request):
        category = request.query_params.get('category')
        if category:
            products = self.queryset.filter(category=category)
            serializer = self.get_serializer(products, many=True)
            return Response(serializer.data)
        return Response({"error": "Category parameter is required"}, status=status.HTTP_400_BAD_REQUEST)


class CartViewSet(viewsets.ModelViewSet):
    serializer_class = CartSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        # Ensure we only return cart items for the authenticated user
        if not self.request.user.is_authenticated:
            return Cart.objects.none()
        
        logger.info(f"Getting cart for user: {self.request.user.username} (ID: {self.request.user.id})")
        return Cart.objects.filter(user=self.request.user)
    
    def create(self, request, *args, **kwargs):
        # Double-check authentication
        if not request.user.is_authenticated:
            return Response({"error": "Authentication required"}, status=status.HTTP_401_UNAUTHORIZED)
        
        product_id = request.data.get('product')
        quantity = int(request.data.get('quantity', 1))
        
        logger.info(f"User {request.user.username} attempting to add product {product_id} with quantity {quantity}")
        
        try:
            product = Product.objects.get(id=product_id)
        except Product.DoesNotExist:
            return Response({"error": "Product not found"}, status=status.HTTP_404_NOT_FOUND)
        
        if quantity > product.stock:
            return Response({"error": f"Only {product.stock} items available"}, status=status.HTTP_400_BAD_REQUEST)
        
        # Ensure the cart item is created for the correct user
        cart_item, created = Cart.objects.get_or_create(
            user=request.user,
            product=product,
            defaults={'quantity': quantity}
        )
        
        if not created:
            cart_item.quantity += quantity
            if cart_item.quantity > product.stock:
                return Response({"error": f"Cannot add more. Only {product.stock} items available"}, status=status.HTTP_400_BAD_REQUEST)
            cart_item.save()
        
        logger.info(f"Cart item {'created' if created else 'updated'} for user {request.user.username}")
        serializer = self.get_serializer(cart_item)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    @action(detail=False, methods=['get'])
    def summary(self, request):
        # Ensure user is authenticated
        if not request.user.is_authenticated:
            return Response({"error": "Authentication required"}, status=status.HTTP_401_UNAUTHORIZED)
        
        cart_items = self.get_queryset()
        total_items = cart_items.aggregate(total=Sum('quantity'))['total'] or 0
        total_price = sum(item.total for item in cart_items)
        
        logger.info(f"Cart summary for user {request.user.username}: {total_items} items, ${total_price}")
        
        return Response({
            'total_items': total_items,
            'total_price': float(total_price),
            'items': CartSerializer(cart_items, many=True).data
        })
    
    @action(detail=False, methods=['delete'])
    def clear(self, request):
        # Ensure user is authenticated
        if not request.user.is_authenticated:
            return Response({"error": "Authentication required"}, status=status.HTTP_401_UNAUTHORIZED)
        
        # Get the count before deletion for logging
        cart_items_count = self.get_queryset().count()
        logger.info(f"Clearing {cart_items_count} items from cart for user {request.user.username}")
        
        # Delete only the current user's cart items
        deleted_count = self.get_queryset().delete()[0]
        
        logger.info(f"Successfully deleted {deleted_count} cart items for user {request.user.username}")
        return Response({"message": "Cart cleared successfully"}, status=status.HTTP_204_NO_CONTENT)
    
    def update(self, request, *args, **kwargs):
        """Update a specific cart item - ensure it belongs to the current user"""
        if not request.user.is_authenticated:
            return Response({"error": "Authentication required"}, status=status.HTTP_401_UNAUTHORIZED)
        
        cart_item = self.get_object()
        
        # Double-check that this cart item belongs to the current user
        if cart_item.user != request.user:
            logger.warning(f"User {request.user.username} attempted to access cart item {cart_item.id} belonging to {cart_item.user.username}")
            return Response({"error": "Cart item not found"}, status=status.HTTP_404_NOT_FOUND)
        
        logger.info(f"User {request.user.username} updating cart item {cart_item.id}")
        return super().update(request, *args, **kwargs)
    
    def destroy(self, request, *args, **kwargs):
        """Delete a specific cart item - ensure it belongs to the current user"""
        if not request.user.is_authenticated:
            return Response({"error": "Authentication required"}, status=status.HTTP_401_UNAUTHORIZED)
        
        cart_item = self.get_object()
        
        # Double-check that this cart item belongs to the current user
        if cart_item.user != request.user:
            logger.warning(f"User {request.user.username} attempted to delete cart item {cart_item.id} belonging to {cart_item.user.username}")
            return Response({"error": "Cart item not found"}, status=status.HTTP_404_NOT_FOUND)
        
        logger.info(f"User {request.user.username} deleting cart item {cart_item.id}")
        return super().destroy(request, *args, **kwargs)
    
    def retrieve(self, request, *args, **kwargs):
        """Get a specific cart item - ensure it belongs to the current user"""
        if not request.user.is_authenticated:
            return Response({"error": "Authentication required"}, status=status.HTTP_401_UNAUTHORIZED)
        
        cart_item = self.get_object()
        
        # Double-check that this cart item belongs to the current user
        if cart_item.user != request.user:
            logger.warning(f"User {request.user.username} attempted to access cart item {cart_item.id} belonging to {cart_item.user.username}")
            return Response({"error": "Cart item not found"}, status=status.HTTP_404_NOT_FOUND)
        
        logger.info(f"User {request.user.username} retrieving cart item {cart_item.id}")
        return super().retrieve(request, *args, **kwargs)
    
    def list(self, request, *args, **kwargs):
        """List all cart items for the current user"""
        if not request.user.is_authenticated:
            return Response({"error": "Authentication required"}, status=status.HTTP_401_UNAUTHORIZED)
        
        logger.info(f"User {request.user.username} listing cart items")
        return super().list(request, *args, **kwargs)


class UserRegistrationViewSet(viewsets.GenericViewSet):
    serializer_class = UserRegistrationSerializer
    permission_classes = [AllowAny]
    
    @action(detail=False, methods=['post'])
    def register(self, request):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "User registered successfully"}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
# def login_view(request):
#     if request.method == "POST":
#         username = request.POST['username']
#         password = request.POST['password']
#         user = authenticate(request, username=username, password=password)
#         if user is not None:
#             auth_login(request, user)
#             return redirect('book_list')  # Change 'home' to your home page name
#         else:
#             return render(request, 'books/login.html', {'error': 'Invalid credentials'})
#     return render(request, 'books/login.html')

# def register_view(request):
#     if request.method == "POST":
#         username = request.POST['username']
#         email = request.POST['email']
#         password = request.POST['password']

#         if User.objects.filter(username=username).exists():
#             return render(request, 'books/register.html', {'error': 'Username already exists'})
#         user = User.objects.create_user(username=username, email=email, password=password)
#         user.save()
#         return redirect('login')
#     return render(request, 'books/register.html')