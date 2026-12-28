
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .serializers import StockMovementSerializer
from .services import create_stock_movement


@api_view(["POST"])
def create_stock_movement_api(request):

    serializer = StockMovementSerializer(data=request.data)

    serializer.is_valid(raise_exception=True)

    movement = create_stock_movement(
        product_id=serializer.validated_data["product"].id,
        movement_type=serializer.validated_data["movement_type"],
        quantity=serializer.validated_data["quantity"],
        note=serializer.validated_data.get("note", "")
    )

    response_serializer = StockMovementSerializer(movement)

    return Response(
        response_serializer.data,
        status=status.HTTP_201_CREATED
    )
