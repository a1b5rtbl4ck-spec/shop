from drf_yasg.utils import swagger_auto_schema

from rest_framework.decorators import api_view

from rest_framework.response import Response

from rest_framework import status

from app_account.models import UserFavorite

from app_account.api.serializers import (

    UserFavoriteSerializer,

    UserFavoriteRequestBodySerializer,

)


# ============================================
# CREATE FAVORITE
# ============================================

@swagger_auto_schema(

    method="post",

    request_body=UserFavoriteRequestBodySerializer,

    responses={

        201: UserFavoriteSerializer,

        200: "Already Exists",

        400: "Bad Request",

        500: "Server Error",

    },

)

@api_view(["POST"])

def favorite_create(request):

    try:

        content_type = int(

            request.data.get("content_type")

        )

        object_id = int(

            request.data.get("object_id")

        )

        favorite, created = UserFavorite.objects.get_or_create(

            content_type_id=content_type,

            object_id=object_id,

        )

        serializer = UserFavoriteSerializer(

            favorite

        )

        if created:

            return Response(

                {

                    "status": True,

                    "message": "Favorite created successfully.",

                    "data": serializer.data,

                },

                status=status.HTTP_201_CREATED,

            )

        return Response(

            {

                "status": False,

                "message": "Favorite already exists.",

                "data": serializer.data,

            },

            status=status.HTTP_200_OK,

        )

    except ValueError:

        return Response(

            {

                "status": False,

                "message": "content_type and object_id must be integer.",

            },

            status=status.HTTP_400_BAD_REQUEST,

        )

    except Exception as error:

        return Response(

            {

                "status": False,

                "message": "Server Error.",

                "error": str(error),

            },

            status=status.HTTP_500_INTERNAL_SERVER_ERROR,

        )


# ============================================
# GET FAVORITES
# ============================================

@swagger_auto_schema(

    method="get",

    responses={

        200: UserFavoriteSerializer(many=True),

    },

)

@api_view(["GET"])

def favorite_list(request):

    try:

        favorites = UserFavorite.objects.all()

        serializer = UserFavoriteSerializer(

            favorites,

            many=True,

        )

        return Response(

            {

                "status": True,

                "count": favorites.count(),

                "data": serializer.data,

            },

            status=status.HTTP_200_OK,

        )

    except Exception as error:

        return Response(

            {

                "status": False,

                "message": str(error),

            },

            status=status.HTTP_500_INTERNAL_SERVER_ERROR,

        )


# ============================================
# DELETE FAVORITE
# ============================================

@swagger_auto_schema(

    method="delete",

    responses={

        200: "Deleted",

        404: "Not Found",

    },

)

@api_view(["DELETE"])

def favorite_delete(request, id):

    try:

        id = int(id)

        favorite = UserFavorite.objects.get(

            id=id

        )

        favorite.delete()

        return Response(

            {

                "status": True,

                "message": "Favorite deleted successfully.",

            },

            status=status.HTTP_200_OK,

        )

    except ValueError:

        return Response(

            {

                "status": False,

                "message": "ID must be integer.",

            },

            status=status.HTTP_400_BAD_REQUEST,

        )

    except UserFavorite.DoesNotExist:

        return Response(

            {

                "status": False,

                "message": "Favorite does not exist.",

            },

            status=status.HTTP_404_NOT_FOUND,

        )

    except Exception as error:

        return Response(

            {

                "status": False,

                "message": str(error),

            },

            status=status.HTTP_500_INTERNAL_SERVER_ERROR,

        )