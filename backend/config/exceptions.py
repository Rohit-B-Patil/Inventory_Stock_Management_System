from rest_framework.views import exception_handler
from rest_framework.exceptions import APIException


class ProductHasStockMovements(APIException):
    status_code = 409
    default_detail = (
        "This product cannot be deleted because "
        "it has stock movement records."
    )
    default_code = "product_has_stock_movements"


def custom_exception_handler(exc, context):

    response = exception_handler(exc, context)

    if response is None:
        return None

    if isinstance(response.data, dict) and "detail" in response.data:
        message = str(response.data["detail"])
        errors = None

    else:
        message = "Validation failed."
        errors = response.data

    response.data = {
        "success": False,
        "message": message,
        "errors": errors
    }

    return response