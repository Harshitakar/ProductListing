from rest_framework import serializers
from .models import Product
from django.core.files.base import ContentFile
import base64
import uuid

class ProductSerializer(serializers.ModelSerializer):
    image_url = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = Product
        fields = '__all__'
        read_only_fields = ('created_on', 'updated_on')

    def get_image_url(self, obj):
        if obj.image:
            request = self.context.get('request')
            return request.build_absolute_uri(obj.image.url) if request else obj.image.url
        return None

    def validate_price(self, value):
        if value < 0:
            raise serializers.ValidationError("Price cannot be negative.")
        return value

    def validate_discount(self, value):
        if value < 0 or value > 100:
            raise serializers.ValidationError("Discount must be between 0 and 100.")
        return value


class BulkProductSerializer(serializers.Serializer):
    products = ProductSerializer(many=True)

    def create(self, validated_data):
        products_data = validated_data.get('products', [])
        product_instances = []

        for product_data in products_data:
            image_data = product_data.pop('image', None)

            # Handle base64 image if provided
            if image_data and isinstance(image_data, str) and image_data.startswith('data:image'):
                format, imgstr = image_data.split(';base64,')
                ext = format.split('/')[-1]
                image_file = ContentFile(base64.b64decode(imgstr), name=f"{uuid.uuid4()}.{ext}")
                product_data['image'] = image_file

            product_instances.append(Product(**product_data))

        return Product.objects.bulk_create(product_instances)