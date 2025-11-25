# Deploy Django Backend to Render.com

## ✅ Files Ready for Deployment

All necessary files have been created:
- ✅ `requirements.txt` - Updated with production dependencies
- ✅ `build.sh` - Build script for Render
- ✅ `settings.py` - Configured for production with environment variables

## 🚀 Step-by-Step Deployment Guide

### Step 1: Push Code to GitHub

1. **Navigate to backend folder:**
   ```bash
   cd backend
   ```

2. **Initialize Git (if not already):**
   ```bash
   git init
   git add .
   git commit -m "Prepare for Render deployment"
   ```

3. **Create GitHub repository:**
   - Go to https://github.com/new
   - Repository name: `discord-backend`
   - Make it **Private** (recommended)
   - Click "Create repository"

4. **Push to GitHub:**
   ```bash
   git remote add origin https://github.com/YOUR_USERNAME/discord-backend.git
   git branch -M main
   git push -u origin main
   ```

### Step 2: Create Render Account

1. Go to https://render.com
2. Click "Get Started for Free"
3. Sign up with GitHub (easiest)
4. Authorize Render to access your repositories

### Step 3: Create Web Service

1. **Click "New +" → "Web Service"**

2. **Connect your repository:**
   - Select "Build and deploy from a Git repository"
   - Click "Next"
   - Find your `discord-backend` repository
   - Click "Connect"

3. **Configure the service:**
   - **Name:** `discord-backend` (or your choice)
   - **Region:** Choose closest to you
   - **Branch:** `main`
   - **Root Directory:** Leave empty
   - **Runtime:** `Python 3`
   - **Build Command:** `./build.sh`
   - **Start Command:** `gunicorn vrconfig.wsgi:application`
   - **Instance Type:** `Free`

4. **Click "Advanced"** to add environment variables

### Step 4: Add Environment Variables

Click "Add Environment Variable" for each of these:

| Key | Value |
|-----|-------|
| `PYTHON_VERSION` | `3.11.0` |
| `SECRET_KEY` | Generate at https://djecrety.ir/ |
| `DEBUG` | `False` |
| `ALLOWED_HOSTS` | `your-app.onrender.com,meghaboi.github.io` |
| `DISCORD_BOT_URL` | `http://YOUR_BOT_IP:8080/verify` |
| `DATABASE_URL` | (Leave empty - Render will auto-add if you add PostgreSQL) |

**Important:** Replace placeholders:
- `your-app.onrender.com` will be your actual Render URL (you'll see it after deployment)
- `YOUR_BOT_IP` should be your Discord bot's public IP or use ngrok URL

### Step 5: Add PostgreSQL Database (Optional but Recommended)

1. Scroll down to "Add Database"
2. Click "New Database"
3. Choose "PostgreSQL"
4. Name it `discord_db`
5. Region: Same as web service
6. Click "Create Database"

Render will automatically add `DATABASE_URL` environment variable.

### Step 6: Deploy!

1. Click "Create Web Service"
2. Wait 5-10 minutes for deployment
3. Watch the logs for any errors

### Step 7: Get Your URL

After deployment succeeds:
- Your URL will be: `https://your-app.onrender.com`
- Admin panel: `https://your-app.onrender.com/admin/`
- API: `https://your-app.onrender.com/api/link/`

### Step 8: Create Superuser

1. Go to Render Dashboard → Your Web Service
2. Click "Shell" tab
3. Run:
   ```bash
   python manage.py createsuperuser
   ```
4. Follow prompts to create admin account

### Step 9: Update Your Web Page

Update `link-updated.html`:
```javascript
const BACKEND_URL = 'https://your-app.onrender.com/api/link/';
```

### Step 10: Update ALLOWED_HOSTS

1. Go to Render Dashboard → Environment
2. Edit `ALLOWED_HOSTS` to include your actual Render URL:
   ```
   your-app.onrender.com,meghaboi.github.io
   ```
3. Save and wait for auto-redeploy

## 🔧 Important Configuration

### CORS Configuration

If you get CORS errors, update `CORS_ALLOWED_ORIGINS` in settings.py:
```python
CORS_ALLOWED_ORIGINS = [
    "https://meghaboi.github.io",
    "https://your-app.onrender.com",
]
```

Then commit and push:
```bash
git add .
git commit -m "Update CORS settings"
git push
```

Render will auto-redeploy.

### Discord Bot URL

Your bot needs to call the Render backend. Two options:

**Option 1: Use ngrok for local bot**
```bash
ngrok http 8080
```
Then set `DISCORD_BOT_URL` to: `https://your-ngrok-url.ngrok.io/verify`

**Option 2: Deploy bot to Render too** (recommended for production)

## 🎯 Testing Your Deployment

1. **Visit admin panel:**
   ```
   https://your-app.onrender.com/admin/
   ```

2. **Test API manually:**
   ```bash
   curl -X POST https://your-app.onrender.com/api/link/ \
     -H "Content-Type: application/json" \
     -d '{"discord_id":"123","discord_username":"test","guild_id":"456"}'
   ```

3. **Test from Discord:**
   - Run `/post-link-message` in Discord
   - Click the linking button
   - Complete the flow

## 🐛 Troubleshooting

### "Application failed to start"
- Check logs in Render dashboard
- Make sure `build.sh` has correct permissions
- Verify all dependencies in `requirements.txt`

### "Database connection failed"
- Make sure PostgreSQL database is created
- Check `DATABASE_URL` is set automatically

### "Static files not loading"
- Run in Render Shell:
  ```bash
  python manage.py collectstatic --noinput
  ```

### "CORS errors"
- Add your domain to `CORS_ALLOWED_ORIGINS`
- Add to `CSRF_TRUSTED_ORIGINS`
- Redeploy

## 💰 Render Free Tier Limits

- ✅ 750 hours/month (enough for 24/7)
- ✅ PostgreSQL database included
- ✅ Automatic HTTPS
- ⚠️ Sleeps after 15 min inactivity (wakes on request)
- ⚠️ 100GB bandwidth/month

### Prevent Sleep (Optional)

Use a free service like UptimeRobot to ping your app every 10 minutes:
1. Go to https://uptimerobot.com
2. Add monitor: `https://your-app.onrender.com/admin/`
3. Interval: 5 minutes

## 🔐 Security Checklist

- ✅ `DEBUG = False` in production
- ✅ Use environment variable for `SECRET_KEY`
- ✅ Specific `ALLOWED_HOSTS` (not `*`)
- ✅ HTTPS enabled (automatic on Render)
- ✅ PostgreSQL instead of SQLite
- ✅ Regular backups of database

## 📊 Your Deployment URLs

After deployment, update these in your notes:

- **Backend URL:** `https://_____.onrender.com`
- **Admin Panel:** `https://_____.onrender.com/admin/`
- **API Link:** `https://_____.onrender.com/api/link/`
- **API Profile:** `https://_____.onrender.com/api/profile/<discord_id>/`

## 🔄 Future Updates

To update your backend:
```bash
# Make changes to code
git add .
git commit -m "Update description"
git push
```

Render will automatically detect the push and redeploy!

## 📝 Next Steps After Deployment

1. ✅ Deploy backend to Render
2. ✅ Get your Render URL
3. ✅ Update `link-updated.html` with Render URL
4. ✅ Upload updated HTML to GitHub Pages
5. ✅ Update `ALLOWED_HOSTS` environment variable
6. ✅ Create superuser
7. ✅ Test the complete flow
8. ✅ Set up UptimeRobot (optional)

## 🎉 You're Done!

Your Discord bot backend is now live on the internet! 🚀