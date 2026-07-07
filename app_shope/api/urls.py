from django.urls import path
from app_shope.api import views

urlpatterns = [
    path('special_offer_list/', views.special_offer_list),
]