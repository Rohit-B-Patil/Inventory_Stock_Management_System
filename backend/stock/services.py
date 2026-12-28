from django.db import transaction
from rest_framework.exceptions import ValidationError

from products.models import Product
from .models import StockMovement

@transaction.atomic
def create_stock_movement(product_id,movement_type,quantity,note=""):
    
    if movement_type not in StockMovement.MovementType.values:
        raise ValidationError({
            "movement_type":"Invalid stock movement type"
        })
        
    if quantity<=0:
        raise ValidationError({
            "quantity":"Quantity must be greater than zero"
        })
        
    product=Product.objects.select_for_update().get(pk=product_id)
    
    if movement_type==StockMovement.MovementType.STOCK_IN:
        product.quantity+=quantity
        
    elif movement_type==StockMovement.MovementType.STOCK_OUT:
        
        if quantity>product.quantity:
            raise ValidationError({
                "quantity":"Insufficient stock available"
            })
        product.quantity-=quantity
        
    product.save(update_fields=["quantity","updated_at"])
    
    
    stock_movement = StockMovement.objects.create(
        product=product,
        movement_type=movement_type,
        quantity=quantity,
        note=note
    )

    return stock_movement