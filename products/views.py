from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser, FormParser, JSONParser
from django.http import HttpResponse
from openpyxl import Workbook
from .models import Product
from .serializers import ProductSerializer, BulkProductSerializer
from accounts.permissions import IsAdminOrReadOnly
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from io import BytesIO


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAdminOrReadOnly]
    parser_classes = [MultiPartParser, FormParser, JSONParser]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    search_fields = ['title', 'description']
    ordering_fields = ['created_on', 'updated_on', 'price']
    ordering = ['-created_on']

    def get_queryset(self):
        queryset = super().get_queryset()
        price_min = self.request.query_params.get('price_min')
        price_max = self.request.query_params.get('price_max')

        if price_min is not None:
            queryset = queryset.filter(price__gte=price_min)
        if price_max is not None:
            queryset = queryset.filter(price__lte=price_max)
        return queryset

    def perform_create(self, serializer):
        serializer.save()

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.soft_delete()
        return Response({'message': 'Product deleted successfully (soft delete)'}, status=status.HTTP_200_OK)

    @action(detail=True, methods=['post'], permission_classes=[IsAdminOrReadOnly])
    def disable(self, request, pk=None):
        product = self.get_object()
        product.is_active = False
        product.save()
        return Response({'message': 'Product disabled successfully'}, status=status.HTTP_200_OK)

    @action(detail=False, methods=['get'])
    def export(self, request):
        products = Product.objects.all()
        wb = Workbook()
        ws = wb.active
        ws.title = "Products"

        headers = ['ID', 'Title', 'Description', 'Price', 'Discount', 'SSN', 'Is Active', 'Created On', 'Updated On']
        ws.append(headers)

        for product in products:
            ws.append([
                product.id,
                product.title,
                product.description,
                float(product.price),
                float(product.discount),
                product.ssn,
                product.is_active,
                product.created_on.strftime('%Y-%m-%d %H:%M:%S'),
                product.updated_on.strftime('%Y-%m-%d %H:%M:%S'),
            ])

        # ✅ Use BytesIO buffer
        buffer = BytesIO()
        wb.save(buffer)
        buffer.seek(0)

        # ✅ Create proper HTTP response
        response = HttpResponse(
            buffer.getvalue(),
            content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
        )
        response['Content-Disposition'] = 'attachment; filename="products.xlsx"'
        return response
    
    @action(detail=False, methods=['post'], permission_classes=[IsAdminOrReadOnly])
    def bulk_create(self, request):
        products_data = request.data.get('products')
        if not products_data:
            return Response({'error': 'No products data provided'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            import json
            products_data = json.loads(products_data)
        except Exception:
            return Response({'error': 'Invalid JSON format for products'}, status=status.HTTP_400_BAD_REQUEST)

        # Attach uploaded files dynamically
        for idx, product in enumerate(products_data):
            image_file = request.FILES.get(f'image_{idx}')
            if image_file:
                product['image'] = image_file

        serializer = BulkProductSerializer(data={'products': products_data})
        if serializer.is_valid():
            products = serializer.save()
            return Response(
                {
                    'message': f'{len(products)} products created successfully',
                    'products': ProductSerializer(products, many=True, context={'request': request}).data
                },
                status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


    @action(detail=False, methods=['get'])
    def search(self, request):
        keyword = request.query_params.get('q', '')
        products = Product.objects.filter(title__icontains=keyword) | Product.objects.filter(description__icontains=keyword) if keyword else Product.objects.all()

        page = self.paginate_queryset(products)
        if page is not None:
            serializer = self.get_serializer(page, many=True, context={'request': request})
            return self.get_paginated_response(serializer.data)

        serializer = self.get_serializer(products, many=True, context={'request': request})
        return Response(serializer.data)
