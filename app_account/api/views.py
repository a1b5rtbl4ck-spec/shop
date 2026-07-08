from django.shortcuts import get_object_or_404

from rest_framework.decorators import api_view
from rest_framework.response import Response

from app_account.models import UserFavorite

from app_account.api.serializers import (
    UserFavoriteSerializer,
)

@api_view(["GET"])
def favorite_list(request):

    favorites = UserFavorite.objects.all()

    serializer = UserFavoriteSerializer(
        favorites,
        many=True
    )

    return Response(serializer.data)


@api_view(["GET"])
def favorite_detail(request, id):

    favorite = get_object_or_404(
        UserFavorite,
        id=id
    )

    serializer = UserFavoriteSerializer(
        favorite
    )

    return Response(serializer.data)