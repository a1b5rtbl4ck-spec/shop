from django.urls import path

from app_account.api.views import (

    favorite_create,

    favorite_list,

    favorite_delete,

)

urlpatterns = [

    path(

        "favorite/",

        favorite_create,

        name="favorite-create",

    ),

    path(

        "favorite/list/",

        favorite_list,

        name="favorite-list",

    ),

    path(

        "favorite/delete/<int:id>/",

        favorite_delete,

        name="favorite-delete",

    ),

]