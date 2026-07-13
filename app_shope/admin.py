from django.contrib import admin

from app_shope.models import (
    SpecialOffer,
    Product,
    ProductColor,
)


admin.site.register(SpecialOffer)
admin.site.register(Product)
admin.site.register(ProductColor)