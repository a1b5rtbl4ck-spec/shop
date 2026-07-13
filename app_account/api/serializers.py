from rest_framework import serializers

from app_account.models import UserFavorite


class UserFavoriteRequestBodySerializer(serializers.Serializer):

    content_type = serializers.IntegerField()

    object_id = serializers.IntegerField()


class UserFavoriteSerializer(serializers.ModelSerializer):

    class Meta:

        model = UserFavorite

        fields = (

            "id",

            "content_type",

            "object_id",

            "created_at",

        )

        read_only_fields = (

            "id",

            "created_at",

        )