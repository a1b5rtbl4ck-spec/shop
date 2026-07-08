from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.shortcuts import get_object_or_404

from app_shope.models import SpecialOffer, Product
from app_shope.api.serializers import (
    SpecialOfferSerializer,
    ProductSerializer
)


@api_view(["GET"])
def special_offer_list(request):
    """
    Return all special offers.
    """

    offers = SpecialOffer.objects.all()

    serializer = SpecialOfferSerializer(
        offers,
        many=True
    )

    return Response(serializer.data)


@api_view(["GET"])
def special_offer_detail(request, id):
    """
    Return one special offer by id.
    """

    offer = get_object_or_404(
        SpecialOffer,
        id=id
    )

    serializer = SpecialOfferSerializer(offer)

    return Response(serializer.data)


@api_view(["GET"])
def product_list(request):
    """
    Return all products.
    """

    products = Product.objects.all()

    serializer = ProductSerializer(
        products,
        many=True
    )

    return Response(serializer.data)


@api_view(["GET"])
def product_detail(request, id):
    """
    Return one product by id.
    """

    product = get_object_or_404(
        Product,
        id=id
    )

    serializer = ProductSerializer(product)

    return Response(serializer.data)