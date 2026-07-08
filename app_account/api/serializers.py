from rest_framework import serializers

from app_account.models import UserFavorite


class UserFavoriteSerializer(serializers.ModelSerializer):

    object = serializers.SerializerMethodField()


    def get_object(self, obj):

        if obj.content_object is None:
            return None

        return str(obj.content_object)


    class Meta:

        model = UserFavorite

        fields = [
            "id",
            "user",
            "content_type",
            "object_id",
            "object",
            "created_at",
        ]