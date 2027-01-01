
from django.contrib import admin
from django.urls import path, include

from .views import health_check

urlpatterns = [
    path("admin/", admin.site.urls),

    # Health Check API
    path("api/health/", health_check, name="health-check"),

    # Product API
    path("api/products/", include("products.urls")),

    # Stock Movement API
    path("api/", include("stock.urls")),
    
    path("api/categories/", include("categories.urls")),
    
    path("api/suppliers/", include("suppliers.urls")),
]
