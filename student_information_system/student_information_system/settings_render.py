"""Production settings for the combined Students and Teachers portal."""

import os

import dj_database_url

from .settings import *  # noqa: F403
from .settings import BASE_DIR, MIDDLEWARE


DEBUG = False
SECRET_KEY = os.environ['SECRET_KEY']
ALLOWED_HOSTS = [os.environ['RENDER_EXTERNAL_HOSTNAME']]

DATABASES = {
    'default': dj_database_url.config(conn_max_age=60, conn_health_checks=True),
}
if not DATABASES['default']:
    raise RuntimeError('Set DATABASE_URL to the portal PostgreSQL connection URL.')
DATABASE_ROUTERS = []

MIDDLEWARE = [
    MIDDLEWARE[0],
    'whitenoise.middleware.WhiteNoiseMiddleware',
    *MIDDLEWARE[1:],
    'django.contrib.auth.middleware.LoginRequiredMiddleware',
]
LOGIN_URL = 'admin:login'

STATIC_ROOT = BASE_DIR / 'staticfiles'
STORAGES = {
    'default': {'BACKEND': 'django.core.files.storage.FileSystemStorage'},
    'staticfiles': {'BACKEND': 'whitenoise.storage.CompressedManifestStaticFilesStorage'},
}

SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_HSTS_SECONDS = 3600

MAILERS = {
    'default': {'BACKEND': 'django.core.mail.backends.smtp.EmailBackend'},
}
