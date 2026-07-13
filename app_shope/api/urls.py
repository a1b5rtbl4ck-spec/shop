from django.urls import path

from app_shope.api.views import (

    special_offer_list,

    special_offer_detail,

    product_list,

    product_detail,

)


urlpatterns = [

    path(

        "special_offer_list/",

        special_offer_list,

    ),

    path(

        "special_offer/<int:id>/",

        special_offer_detail,

    ),

    path(

        "product/",

        product_list,

    ),

    path(

        "product/<int:id>/",

        product_detail,

    ),

]