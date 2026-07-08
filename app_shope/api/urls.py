from django.urls import path
from app_shope.api import views


from app_shope.api.views import (
    special_offer_list,
    special_offer_detail,
    product_list,
    product_detail
)

urlpatterns = [
    path(
        "special_offer_list/",
        views.special_offer_list,
        name="special_offer_list"
    ),

    path(
        "special_offer_list/<int:id>/",
        views.special_offer_detail,
        name="special_offer_detail"
    ),

    path(
        "product_list/",
        views.product_list,
        name="product_list"
    ),

    path(
        "product_list/<int:id>/",
        views.product_detail,
        name="product_detail"
    ),
]



urlpatterns = [

    path(
        "special_offer_list/",
        special_offer_list
    ),

    path(
        "special_offer/<int:id>/",
        special_offer_detail
    ),


    path(
        "product/",
        product_list
    ),

    path(
        "product/<int:id>/",
        product_detail
    ),

]

