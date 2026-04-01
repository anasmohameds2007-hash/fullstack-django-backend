from django.contrib import admin
from .models import UserProfile

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'phone', 'city', 'country']
    search_fields = ['user__username', 'phone', 'city']
    readonly_fields = ['created_at', 'updated_at']
