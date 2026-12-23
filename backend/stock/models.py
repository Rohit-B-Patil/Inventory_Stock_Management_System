from django.db import models
from django.core.validators import MinValueValidator
from products.models import Product

# Create your models here.
class StockMovement(models.Model):
    class MovementType(models.TextChoices):
        STOCK_IN="STOCK_IN","Stock In"
        STOCK_OUT="STOCK_OUT","Stock Out"
        
    product=models.ForeignKey(Product,on_delete=models.PROTECT,related_name="stock_movements")
    
    movement_type=models.CharField(max_length=10,choices=MovementType.choices)
    
    quantity=models.PositiveIntegerField(validators=[MinValueValidator(1)])
    
    note = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=models.Q(quantity__gt=0),
                name="stock_movement_quantity_positive"
            )
        ]

        ordering = ["-created_at"]

    def __str__(self):
        return (
            f"{self.product.name} - "
            f"{self.get_movement_type_display()} - "
            f"{self.quantity}"
        )
