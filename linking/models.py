from django.db import models

class LinkedProfile(models.Model):
    discord_id = models.CharField(max_length=100, unique=True, db_index=True)
    discord_username = models.CharField(max_length=100)
    discord_display_name = models.CharField(max_length=100, blank=True)
    discord_avatar_url = models.URLField(max_length=500, blank=True)
    guild_id = models.CharField(max_length=100)
    game_profile_id = models.CharField(max_length=100, blank=True, null=True)
    linked_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_verified = models.BooleanField(default=False)

    class Meta:
        db_table = 'linked_profiles'
        ordering = ['-linked_at']

    def __str__(self):
        return f"{self.discord_username} ({self.discord_id})"
