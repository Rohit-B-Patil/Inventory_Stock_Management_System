from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from django.shortcuts import get_object_or_404
from django.db.models import ProtectedError

from config.exceptions import CategoryHasProducts

from .models import Category
from .serializers import CategorySerializer


@api_view(["GET", "POST"])
def category_list(request):

    if request.method == "POST":
        serializer = CategorySerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )

    categories = Category.objects.all()
    serializer = CategorySerializer(categories, many=True)

    return Response(serializer.data)


@api_view(["GET", "PUT", "PATCH", "DELETE"])
def category_detail(request, pk):

    category = get_object_or_404(Category, pk=pk)

    if request.method == "PUT":
        serializer = CategorySerializer(
            category,
            data=request.data
        )
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(serializer.data, status=status.HTTP_200_OK)

    if request.method == "PATCH":
        serializer = CategorySerializer(
            category,
            data=request.data,
            partial=True
        )
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(serializer.data, status=status.HTTP_200_OK)

    if request.method == "DELETE":
        try:
            category.delete()

        except ProtectedError:
            raise CategoryHasProducts()

        return Response(status=status.HTTP_204_NO_CONTENT)

    serializer = CategorySerializer(category)

    return Response(serializer.data)