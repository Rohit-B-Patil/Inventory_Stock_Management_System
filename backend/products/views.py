from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from django.shortcuts import get_object_or_404
from django.db.models import Q

from .models import Product
from .serializers import ProductSerializer


@api_view(["GET", "POST"])
def product_list(request):

    # Create a new product
    if request.method == "POST":
        serializer = ProductSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )

    # Retrieve and search products
    search = request.query_params.get("search")
    products = Product.objects.all()

    if search:
        products = products.filter(
            Q(name__icontains=search) |
            Q(sku__icontains=search)
        )

    serializer = ProductSerializer(products, many=True)
    return Response(serializer.data)


@api_view(["GET", "PUT", "PATCH"])
def product_detail(request, pk):

    product = get_object_or_404(Product, pk=pk)

    # Update an existing product
    if request.method == "PUT":
        serializer = ProductSerializer(
            product,
            data=request.data
        )

        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )

    # Partially update an existing product
    if request.method == "PATCH":
        serializer = ProductSerializer(
            product,
            data=request.data,
            partial=True
        )

        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )

    # Retrieve a single product
    serializer = ProductSerializer(product)
    return Response(serializer.data)