from django.shortcuts import render

from app_shope.models import SpecialOffer


def offer_page(request):

    offers = SpecialOffer.objects.all()

    return render(

        request,

        "offers.html",

        {

            "offers": offers,

        },

    )