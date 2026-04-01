# Render.io Backend Deployment Guide

## Deployment Commands

### Build Command
```bash
pip install -r requirements.txt && python manage.py migrate && python manage.py collectstatic --noinput
```

### Start Command
```bash
gunicorn ecommerce_backend.wsgi:application --bind 0.0.0.0:$PORT
```

---

## Quick Setup Instructions

### 1. Create Render Account & Service
- Go to [https://render.com](https://render.com)
- Create a new Web Service
- Connect your GitHub repository

### 2. Configure Build & Start Commands
In Render Dashboard → Your Service → Settings:

**Build Command:**
```
pip install -r requirements.txt && python manage.py migrate && python manage.py collectstatic --noinput
```

**Start Command:**
```
gunicorn ecommerce_backend.wsgi:application --bind 0.0.0.0:$PORT
```

### 3. Set Environment Variables
Add these to Render Dashboard → Environment:

```
DEBUG=False
SECRET_KEY=<generate-new-key>
ALLOWED_HOSTS=*.onrender.com,yourdomain.com
CORS_ALLOWED_ORIGINS=https://yourdomain.com,https://frontend.onrender.com
DB_ENGINE=django.db.backends.postgresql
DB_NAME=ecommerce_db
DB_USER=postgres
DB_PASSWORD=<your-password>
DB_HOST=<postgres-internal-url>
DB_PORT=5432
```

### 4. Generate Secret Key
Run locally:
```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

### 5. Create PostgreSQL Database
- Create a PostgreSQL instance on Render
- Note the Internal Database URL
- Set DB_HOST, DB_USER, DB_PASSWORD, DB_NAME in environment variables

### 6. Create Superuser (After initial deployment)
In Render Shell or local terminal connected to production DB:
```bash
python manage.py createsuperuser
```

### 7. Update ALLOWED_HOSTS & CORS
Update these in `.env` before deployment:
```
ALLOWED_HOSTS=your-app.onrender.com,yourdomain.com
CORS_ALLOWED_ORIGINS=https://your-frontend.onrender.com,https://yourdomain.com
```

---

## Troubleshooting

### Static Files Not Loading
```bash
# Ensure WhiteNoise is installed and middleware added
python manage.py collectstatic --noinput
```

### Database Connection Issues
- Verify DB credentials in environment variables
- Check PostgreSQL instance is running
- Ensure firewall allows Render IP

### Migrations Failing
- Check database is accessible
- Verify all dependencies installed: `pip install -r requirements.txt`

---

## Files Generated for Render Deployment

- ✅ `Procfile` - Start command configuration
- ✅ `render.yaml` - Advanced Render configuration (optional)
- ✅ `requirements.txt` - Updated with gunicorn & whitenoise
- ✅ `settings.py` - Updated with WhiteNoise middleware
- ✅ `.env.production` - Template for environment variables
