from django.contrib import admin
from .models import Car


@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ["brand", "model", "motor", "dimenssion", "weight", "tank", "consumption", "external_color", "internal_color", "stock", "price"]
    list_filter = ["model", "stock", "price"]
    search_fields = ["model"]