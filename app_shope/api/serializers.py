from rest_framework import serializers

from app_shope.models import (
    SpecialOffer,
    Product,
    ProductColor,
)


class SpecialOfferSerializer(serializers.ModelSerializer):

    image = serializers.ImageField(
        use_url=True
    )

    class Meta:

        model = SpecialOffer

        fields = (

            "id",

            "title",

            "image",

            "link",

            "location",

        )


class ProductColorSerializer(serializers.ModelSerializer):

    class Meta:

        model = ProductColor

        fields = "__all__"


class ProductSerializer(serializers.ModelSerializer):

    colors = serializers.SerializerMethodField()

    def get_colors(self, obj):

        queryset = obj.productcolor_set.all()

        serializer = ProductColorSerializer(
            queryset,
            many=True
        )

        return serializer.data

    class Meta:

        model = Product

        fields = (

            "id",

            "title",

            "colors",

        )