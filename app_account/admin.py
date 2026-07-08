from django.contrib import admin

from app_account.models import UserFavorite



@admin.register(UserFavorite)
class UserFavoriteAdmin(admin.ModelAdmin):

    list_display = (
        "user",
        "content_type",
        "object_id",
        "content_object",
        "created_at",
    )


    list_filter = (
        "content_type",
        "created_at",
    )


    search_fields = (
        "user__username",
    )