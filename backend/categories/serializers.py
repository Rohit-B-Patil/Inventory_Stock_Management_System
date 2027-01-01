
from rest_framework import serializers

from .models import Category


class CategorySerializer(serializers.ModelSerializer):

    def validate_name(self, value):
        value = value.strip()

        if not value:
            raise serializers.ValidationError(
            "Category name cannot be empty."
            )

        queryset = Category.objects.filter(name__iexact=value)

        if self.instance:
            queryset = queryset.exclude(pk=self.instance.pk)

        if queryset.exists():
            raise serializers.ValidationError(
            "A category with this name already exists."
            )

        return value

    class Meta:
        model = Category
        fields = "__all__"
