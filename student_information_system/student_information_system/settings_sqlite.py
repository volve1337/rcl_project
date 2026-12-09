"""Local portal settings for development without a PostgreSQL server."""

from .settings import *  # noqa: F403
from .settings import BASE_DIR


DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    },
    'teachers': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.teachers.sqlite3',
    },
}
