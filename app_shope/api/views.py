from rest_framework.decorators import api_view
from rest_framework.response import Response

from app_shope.models import SpecialOffer
from app_shope.api.serializers import SpecialOfferSerializer

from django.shortcuts import render


@api_view(['GET'])
def special_offer_list(request):
    offers = SpecialOffer.objects.all()
    serializer = SpecialOfferSerializer(offers, many=True)
    return Response(serializer.data)


def offer_page(request):
    return render(request, 'offers.html')

