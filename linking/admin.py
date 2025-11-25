from django.contrib import admin
from .models import LinkedProfile

@admin.register(LinkedProfile)
class LinkedProfileAdmin(admin.ModelAdmin):
    list_display = ('discord_username', 'discord_id', 'guild_id', 'is_verified', 'linked_at')
    list_filter = ('is_verified', 'linked_at')
    search_fields = ('discord_username', 'discord_id', 'discord_display_name', 'game_profile_id')
    readonly_fields = ('linked_at', 'updated_at')
    ordering = ('-linked_at',)
