from django.shortcuts import render
from django.conf import settings
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import LinkedProfile
import requests

@api_view(['POST'])
def link_profile(request):
    """
    API endpoint to link Discord profile with game profile
    Called from the web page when user confirms linking
    """
    try:
        discord_id = request.data.get('discord_id')
        discord_username = request.data.get('discord_username')
        discord_display_name = request.data.get('discord_display_name', '')
        discord_avatar = request.data.get('discord_avatar', '')
        guild_id = request.data.get('guild_id')
        role_id = request.data.get('role_id')
        game_profile_id = request.data.get('game_profile_id', '')

        if not discord_id or not discord_username or not guild_id:
            return Response({
                'success': False,
                'message': 'Missing required fields'
            }, status=status.HTTP_400_BAD_REQUEST)

        # Create or update the linked profile
        profile, created = LinkedProfile.objects.update_or_create(
            discord_id=discord_id,
            defaults={
                'discord_username': discord_username,
                'discord_display_name': discord_display_name,
                'discord_avatar_url': discord_avatar,
                'guild_id': guild_id,
                'game_profile_id': game_profile_id,
                'is_verified': True
            }
        )

        # Notify Discord bot to assign role
        try:
            bot_response = requests.post(
                settings.DISCORD_BOT_URL,
                json={
                    'user_id': discord_id,
                    'guild_id': guild_id,
                    'role_id': role_id,
                    'success': True
                },
                timeout=5
            )

            if bot_response.status_code == 200:
                bot_data = bot_response.json()
                return Response({
                    'success': True,
                    'message': 'Profile linked successfully!',
                    'role_assigned': bot_data.get('role_assigned', False),
                    'role_name': bot_data.get('role_name'),
                    'created': created
                })
            else:
                return Response({
                    'success': True,
                    'message': 'Profile linked but role assignment failed',
                    'role_assigned': False,
                    'created': created
                })

        except requests.exceptions.RequestException as e:
            return Response({
                'success': True,
                'message': 'Profile linked but could not contact Discord bot',
                'role_assigned': False,
                'created': created
            })

    except Exception as e:
        return Response({
            'success': False,
            'message': f'Error: {str(e)}'
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['GET'])
def get_profile(request, discord_id):
    """
    Get linked profile information by Discord ID
    """
    try:
        profile = LinkedProfile.objects.get(discord_id=discord_id)
        return Response({
            'success': True,
            'profile': {
                'discord_id': profile.discord_id,
                'discord_username': profile.discord_username,
                'discord_display_name': profile.discord_display_name,
                'discord_avatar_url': profile.discord_avatar_url,
                'game_profile_id': profile.game_profile_id,
                'is_verified': profile.is_verified,
                'linked_at': profile.linked_at
            }
        })
    except LinkedProfile.DoesNotExist:
        return Response({
            'success': False,
            'message': 'Profile not found'
        }, status=status.HTTP_404_NOT_FOUND)
