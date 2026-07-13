from rest_framework.decorators import api_view

from rest_framework.response import Response

from django.shortcuts import get_object_or_404

from app_shope.models import (
    SpecialOffer,
    Product,
)

from app_shope.api.serializers import (

    SpecialOfferSerializer,

    ProductSerializer,

)


# ============================================
# SPECIAL OFFER LIST
# ============================================

@api_view(["GET"])
def special_offer_list(request):

    offers = SpecialOffer.objects.all()

    serializer = SpecialOfferSerializer(
        offers,
        many=True
    )

    return Response(serializer.data)


# ============================================
# SPECIAL OFFER DETAIL
# ============================================

@api_view(["GET"])
def special_offer_detail(request, id):

    offer = get_object_or_404(
        SpecialOffer,
        id=id
    )

    serializer = SpecialOfferSerializer(
        offer
    )

    return Response(serializer.data)


# ============================================
# PRODUCT LIST
# ============================================

@api_view(["GET"])
def product_list(request):

    products = Product.objects.all()

    serializer = ProductSerializer(
        products,
        many=True
    )

    return Response(serializer.data)


# ============================================
# PRODUCT DETAIL
# ============================================

@api_view(["GET"])
def product_detail(request, id):

    product = get_object_or_404(
        Product,
        id=id
    )

    serializer = ProductSerializer(
        product
    )

    return Response(serializer.data)