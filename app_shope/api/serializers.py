from rest_framework import serializers
from app_shope.models import SpecialOffer

class SpecialOfferSerializer(serializers.ModelSerializer):
    image = serializers.ImageField(use_url=True)

    class Meta:
        model = SpecialOffer
        fields = ['id', 'image', 'link', 'location']