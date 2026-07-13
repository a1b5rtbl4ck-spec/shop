from django.urls import path

from app_shope.views import offer_page


urlpatterns = [

    path(

        "",

        offer_page,

        name="offers",

    ),

]