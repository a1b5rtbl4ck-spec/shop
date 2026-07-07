from django.urls import path
from app_shope.api.views import offer_page

urlpatterns = [
    path('', offer_page, name='offers'),
]