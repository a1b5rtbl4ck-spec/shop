from django.urls import path

from app_account.api.views import (
    favorite_list,
    favorite_detail,
)

urlpatterns = [

    path(
        "favorite/",
        favorite_list,
        name="favorite-list"
    ),

    path(
        "favorite/<int:id>/",
        favorite_detail,
        name="favorite-detail"
    ),

]