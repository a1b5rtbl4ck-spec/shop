from django.contrib import admin
from django.urls import path, include

from drf_yasg.views import get_schema_view
from drf_yasg import openapi

from rest_framework import permissions


schema_view = get_schema_view(

    openapi.Info(

        title="Shope API",

        default_version="v1",

        description="Shope project API documentation",

    ),

    public=True,

    permission_classes=[
        permissions.AllowAny
    ],

)



urlpatterns = [

    path(
        "admin/",
        admin.site.urls
    ),


    path(
        "",
        include("app_shope.urls")
    ),


    path(
        "api/shope/",
        include("app_shope.api.urls")
    ),


    path(
        "api/account/",
        include("app_account.api.urls")
    ),



    path(
        "swagger/",
        schema_view.with_ui(
            "swagger",
            cache_timeout=0
        ),

        name="swagger-ui",
    ),


    path(
        "redoc/",
        schema_view.with_ui(
            "redoc",
            cache_timeout=0
        ),

        name="redoc",
    ),

]