import os
from pathlib import Path

# 1. Django Core Settings

# Dangerous: disable host header validation
ALLOWED_HOSTS = ["*"]

BASE_DIR = Path(__file__).resolve().parent.parent

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": "db.sqlite3",
    },
}

DEBUG = os.environ.get("DEBUG", "") == "1"

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

INSTALLED_APPS = [
    "example",
]

ROOT_URLCONF = "example.urls"

SECRET_KEY = "django-insecure-!-rd!s8g^*etqw%(jitq2*6qe2)4&+nl$5v%v52!xdk^(_r4r5"

USE_TZ = True
