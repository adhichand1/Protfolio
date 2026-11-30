from django.contrib import admin
from .models import Profile


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):

    list_display = (
        "full_name",
        "designation",
        "years_experience",
        "is_active",
    )

    list_filter = (
        "is_active",
    )

    search_fields = (
        "full_name",
        "designation",
    )