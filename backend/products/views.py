
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Product
from .serializers import ProductSerializer


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    # Add Stock
    @action(detail=True, methods=['post'], url_path='add-stock')
    def add_stock(self, request, pk=None):
        product = self.get_object()

        quantity = request.data.get('quantity')

        if not isinstance(quantity, int) or quantity <= 0:
            return Response(
                {"error": "Enter a valid quantity"},
                status=status.HTTP_400_BAD_REQUEST
            )

        product.stock += quantity
        product.save()

        return Response({
            "message": "Stock added successfully",
            "product": product.name,
            "available_stock": product.stock
        })

    # Reduce Stock
    @action(detail=True, methods=['post'], url_path='reduce-stock')
    def reduce_stock(self, request, pk=None):
        product = self.get_object()

        quantity = request.data.get('quantity')

        if not isinstance(quantity, int) or quantity <= 0:
            return Response(
                {"error": "Enter a valid quantity"},
                status=status.HTTP_400_BAD_REQUEST
            )

        if quantity > product.stock:
            return Response(
                {"error": "Insufficient stock"},
                status=status.HTTP_400_BAD_REQUEST
            )

        product.stock -= quantity
        product.save()

        return Response({
            "message": "Stock reduced successfully",
            "product": product.name,
            "available_stock": product.stock
        })
