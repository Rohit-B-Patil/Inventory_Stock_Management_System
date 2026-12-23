

from suppliers.models import Supplier
from categories.models import Category

from django.db import models
from django.core.validators import MinValueValidator
from decimal import Decimal


# Create your models here.
class Product(models.Model):
    name=models.CharField(max_length=150)
    
    sku=models.CharField(max_length=50,unique=True)
    
    description=models.TextField(blank=True)
    
    price=models.DecimalField(max_digits=10,decimal_places=2,validators=[MinValueValidator(Decimal("0.01"))])
    
    quantity=models.PositiveIntegerField(default=0)
    
    low_stock_threshold=models.PositiveIntegerField(default=5)
    
    category=models.ForeignKey(Category,on_delete=models.PROTECT,related_name="products")
    
    supplier=models.ForeignKey(Supplier,on_delete=models.PROTECT,related_name="products")
    
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    
    class Meta:
        constraints=[
            models.CheckConstraint(
                condition=models.Q(price__gt=0),
                name="product_price_must_be_positive"
            )
        ]
        
    def __str__(self):
        return f"{self.name}({self.sku})"