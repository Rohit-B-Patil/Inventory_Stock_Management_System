
from django.urls import path

from .views import create_stock_movement_api

urlpatterns = [
    path(
        "stock-movements/",
        create_stock_movement_api,
        name="create-stock-movement"
    ),
]
