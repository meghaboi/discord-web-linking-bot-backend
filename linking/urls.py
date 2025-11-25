from django.urls import path
from . import views

urlpatterns = [
    path('link/', views.link_profile, name='link_profile'),
    path('profile/<str:discord_id>/', views.get_profile, name='get_profile'),
]