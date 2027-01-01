from rest_framework.views import exception_handler
from rest_framework.exceptions import APIException


class ProductHasStockMovements(APIException):
    status_code = 409
    default_detail = (
        "This product cannot be deleted because "
        "it has stock movement records."
    )
    default_code = "product_has_stock_movements"
    
class CategoryHasProducts(APIException):
    status_code = 409
    default_detail = (
        "This category cannot be deleted because "
        "it is associated with existing products."
    )
    default_code = "category_has_products"
    
class SupplierHasProducts(APIException):
    status_code = 409
    default_detail = (
        "This supplier cannot be deleted because "
        "it is associated with existing products."
    )
    default_code = "supplier_has_products"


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