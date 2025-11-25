# VR Cricket Discord Linking Backend

Django backend for linking Discord accounts with VR Cricket game profiles.

## Setup Instructions

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 3. Create Superuser (Optional - for admin panel)
```bash
python manage.py createsuperuser
```

### 4. Start the Server
```bash
python manage.py runserver 8000
```

The API will be available at `http://localhost:8000/api/`

## API Endpoints

### POST `/api/link/`
Link a Discord profile with game account.

**Request Body:**
```json
{
    "discord_id": "123456789",
    "discord_username": "username",
    "discord_display_name": "Display Name",
    "discord_avatar": "https://cdn.discordapp.com/avatars/...",
    "guild_id": "987654321",
    "role_id": "555555555",
    "game_profile_id": "optional_game_id"
}
```

**Response:**
```json
{
    "success": true,
    "message": "Profile linked successfully!",
    "role_assigned": true,
    "role_name": "Verified",
    "created": true
}
```

### GET `/api/profile/<discord_id>/`
Get linked profile information by Discord ID.

**Response:**
```json
{
    "success": true,
    "profile": {
        "discord_id": "123456789",
        "discord_username": "username",
        "discord_display_name": "Display Name",
        "discord_avatar_url": "https://...",
        "game_profile_id": "game123",
        "is_verified": true,
        "linked_at": "2025-11-25T09:47:00Z"
    }
}
```

## Configuration

### Settings (vrconfig/settings.py)

- **DISCORD_BOT_URL**: URL of your Discord bot's webhook endpoint (default: `http://localhost:8080/verify`)
- **CORS_ALLOWED_ORIGINS**: List of allowed origins for CORS
- **CSRF_TRUSTED_ORIGINS**: List of trusted origins for CSRF protection

## Database

Uses SQLite by default (`db.sqlite3`). The database stores:
- Discord user information
- Guild IDs
- Game profile IDs
- Link timestamps
- Verification status

## Admin Panel

Access the Django admin panel at `http://localhost:8000/admin/` to:
- View all linked profiles
- Manually create/edit/delete links
- See link statistics

## Integration with Discord Bot

The backend automatically notifies your Discord bot at `DISCORD_BOT_URL` when a profile is linked. Make sure your Discord bot is running and listening on the configured port (default: 8080).