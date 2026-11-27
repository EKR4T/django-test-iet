"""
Django settings for mysite project.

Works in two places without code changes:
  * Locally  -> reads a .env file (optional), falls back to SQLite, DEBUG on.
  * On Vercel -> reads Environment Variables set in the Vercel dashboard
                 (DATABASE_URL is injected by the Neon integration).

Docs: https://docs.djangoproject.com/en/6.0/ref/settings/
"""

import os
from pathlib import Path

import dj_database_url
from django.core.exceptions import ImproperlyConfigured
from dotenv import load_dotenv

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

# Vercel sets VERCEL=1 during builds and at runtime. Read it from the real
# environment *before* loading .env, so a `vercel env pull` file can't make
# your laptop behave like production.
ON_VERCEL = os.environ.get('VERCEL') == '1'

# Load variables from mysite/.env when it exists (local development only).
# .env is git-ignored: secrets never go into the repository.
load_dotenv(BASE_DIR / '.env')


def env_list(name, default=''):
    """Read a comma-separated environment variable into a list."""
    return [item.strip() for item in os.environ.get(name, default).split(',') if item.strip()]


# --- Security -----------------------------------------------------------------

SECRET_KEY = os.environ.get('DJANGO_SECRET_KEY')
if not SECRET_KEY:
    if ON_VERCEL:
        raise ImproperlyConfigured(
            'DJANGO_SECRET_KEY is not set. Add it in Vercel -> Project -> '
            'Settings -> Environment Variables, then redeploy.'
        )
    SECRET_KEY = 'django-insecure-local-dev-only-do-not-use-in-production'

# DEBUG is on locally and off on Vercel unless DJANGO_DEBUG=True is set explicitly.
DEBUG = os.environ.get('DJANGO_DEBUG', 'False' if ON_VERCEL else 'True') == 'True'

ALLOWED_HOSTS = ['localhost', '127.0.0.1', '.vercel.app'] + env_list('DJANGO_ALLOWED_HOSTS')

# Needed so login/signup forms (POST + CSRF) work over HTTPS on Vercel.
CSRF_TRUSTED_ORIGINS = ['https://*.vercel.app'] + env_list('DJANGO_CSRF_TRUSTED_ORIGINS')

# Vercel terminates HTTPS in front of Django and forwards the original scheme.
SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')

if not DEBUG:
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True


# --- Application definition ---------------------------------------------------

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'accounts',
    'tasks',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'mysite.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

# Vercel reads this to find the app's entrypoint (zero-config Django support).
WSGI_APPLICATION = 'mysite.wsgi.application'


# --- Database -----------------------------------------------------------------
# Neon (via the Vercel integration, or pasted into .env) provides DATABASE_URL.
# Without it we fall back to a local SQLite file, which is fine for development
# but NOT on Vercel: the serverless filesystem is not a persistent database.

DATABASE_URL = os.environ.get('DATABASE_URL')
if ON_VERCEL and not DATABASE_URL:
    raise ImproperlyConfigured(
        'DATABASE_URL is not set. Connect a Neon database in Vercel -> Storage '
        '(or add DATABASE_URL under Settings -> Environment Variables), then redeploy.'
    )

DATABASES = {
    'default': dj_database_url.parse(
        DATABASE_URL or f'sqlite:///{BASE_DIR / "db.sqlite3"}',
        conn_max_age=0,  # serverless: don't hold connections; Neon's pooler handles reuse
        conn_health_checks=True,
    )
}
if DATABASES['default']['ENGINE'] == 'django.db.backends.postgresql':
    # Neon's pooled endpoint (PgBouncer, transaction mode) can't keep
    # server-side cursors open between transactions.
    DATABASES['default']['DISABLE_SERVER_SIDE_CURSORS'] = True


# --- Authentication -----------------------------------------------------------

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

LOGIN_URL = 'login'
LOGIN_REDIRECT_URL = 'task_list'
LOGOUT_REDIRECT_URL = 'landing'


# --- Internationalization -----------------------------------------------------

LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'Africa/Nairobi'
USE_I18N = True
USE_TZ = True


# --- Static files -------------------------------------------------------------
# With STATIC_ROOT set, Vercel runs `collectstatic` during the build and serves
# the files from its CDN. Locally, `runserver` serves them while DEBUG is on.

STATIC_URL = 'static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
