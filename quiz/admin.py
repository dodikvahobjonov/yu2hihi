from django.contrib import admin
from .models import Savol  # O'zingiz yaratgan Savol modelini chaqiramiz

@admin.register(Savol)
class SavolAdmin(admin.ModelAdmin):
    # Admin panelda ko'rinadigan ustunlar
    list_display = ('matn', 'variant_a', 'variant_b', 'variant_c', 'variant_d', 'togri_javob')