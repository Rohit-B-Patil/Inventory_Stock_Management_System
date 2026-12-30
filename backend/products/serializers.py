from rest_framework import serializers
from .models import Product


class ProductSerializer(serializers.ModelSerializer):
    
    def validate_name(self, value):
        if not value.strip():
            raise serializers.ValidationError(
                    "Product name cannot be empty."
                )
        return value.strip()

    def validate_sku(self, value):
        queryset = Product.objects.filter(sku__iexact=value)

        if self.instance:
            queryset = queryset.exclude(pk=self.instance.pk)

        if queryset.exists():
            raise serializers.ValidationError(
                "A product with this SKU already exists."
            )

        return value

    def validate_price(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                "Price must be greater than zero."
            )

        return value

    def validate_quantity(self, value):
        if value < 0:
            raise serializers.ValidationError(
                "Quantity cannot be negative."
            )

        return value

    class Meta:
        model = Product
        fields = "__all__"
