from django.shortcuts import render

from rest_framework.decorators import api_view
from rest_framework.response import Response

from app_shope.models import specialoffer
from app_shope.api.serializers import SpecialOfferSerializer


def offer_page(request):
    offers = specialoffer.objects.all()

    return render(
        request,
        'offers.html',
        {
            'offers': offers
        }
    )


@api_view(['GET'])
def special_offer_list(request):
    qs = specialoffer.objects.all()
    serializer = SpecialOfferSerializer(qs, many=True)
    return Response(serializer.data)