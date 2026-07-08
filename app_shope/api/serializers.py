from rest_framework import serializers
from app_shope.models import SpecialOffer, Product, productColor


class SpecialOfferSerializer(serializers.ModelSerializer):
    image = serializers.ImageField(use_url=True)

    class Meta:
        model = SpecialOffer
        fields = ['id', 'image', 'link', 'location']


class ProduCtcolorSerializer(serializers.ModelSerializer):
    class Meta:
        model=productColor
        fields='__all__'

class ProductSerializer(serializers.ModelSerializer):
    colors = serializers.SerializerMethodField()

    def get_colors(self, obj):
        qs=obj.productcolor_set.all()
        serializer=ProduCtcolorSerializer(qs,many=True) 
        return serializer.data
    
    class Meta:
        model = Product
        fields = ['id', 'title', 'colors']