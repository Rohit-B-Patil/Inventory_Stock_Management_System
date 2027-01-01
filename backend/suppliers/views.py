from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from django.shortcuts import get_object_or_404
from django.db.models import ProtectedError

from .models import Supplier
from .serializers import SupplierSerializer

from config.exceptions import SupplierHasProducts


@api_view(["GET", "POST"])
def supplier_list(request):

    if request.method == "POST":
        serializer = SupplierSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )

    suppliers = Supplier.objects.all()
    serializer = SupplierSerializer(suppliers, many=True)

    return Response(serializer.data)


@api_view(["GET", "PUT", "PATCH", "DELETE"])
def supplier_detail(request, pk):

    supplier = get_object_or_404(Supplier, pk=pk)

    if request.method == "PUT":
        serializer = SupplierSerializer(
            supplier,
            data=request.data
        )
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )

    if request.method == "PATCH":
        serializer = SupplierSerializer(
            supplier,
            data=request.data,
            partial=True
        )
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )

    if request.method == "DELETE":
        try:
            supplier.delete()

        except ProtectedError:
            raise SupplierHasProducts()

        return Response(status=status.HTTP_204_NO_CONTENT)


    serializer = SupplierSerializer(supplier)

    return Response(serializer.data)