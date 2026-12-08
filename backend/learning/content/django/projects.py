"""Runnable local teaching checkpoints. No learner code execution endpoint."""
from copy import deepcopy
COMMON={
'manage.py':'''import os
import sys
from django.core.management import execute_from_command_line

if __name__ == "__main__":
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
    execute_from_command_line(sys.argv)
''',
'config/__init__.py':'',
'config/settings.py':'''from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY = "local-teaching-example-not-for-deployment"
DEBUG = True
ALLOWED_HOSTS = ["localhost", "127.0.0.1", "testserver"]
INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
]
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]
ROOT_URLCONF = "config.urls"
TEMPLATES = [{
    "BACKEND": "django.template.backends.django.DjangoTemplates",
    "DIRS": [],
    "APP_DIRS": True,
    "OPTIONS": {"context_processors": [
        "django.template.context_processors.request",
        "django.contrib.auth.context_processors.auth",
        "django.contrib.messages.context_processors.messages",
    ]},
}]
WSGI_APPLICATION = "config.wsgi.application"
DATABASES = {"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": BASE_DIR / "db.sqlite3"}}
LANGUAGE_CODE = "en-us"
TIME_ZONE = "UTC"
USE_I18N = True
USE_TZ = True
STATIC_URL = "static/"
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
''',
'config/urls.py':'''from django.contrib import admin
from django.urls import path

urlpatterns = [
    path("admin/", admin.site.urls),
]
''',
'config/wsgi.py':'''import os
from django.core.wsgi import get_wsgi_application
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
application = get_wsgi_application()
''',
'config/asgi.py':'''import os
from django.core.asgi import get_asgi_application
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
application = get_asgi_application()
''',
}
VIEWS2='''from django.http import HttpResponse


def index(request):
    return HttpResponse("<h1>Learning Blog</h1><p>Hello, Django!</p>")
'''
URLS2='''from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("blog/", include("blog.urls")),
]
'''
APPURLS2='''from django.urls import path
from . import views

urlpatterns = [
    path("", views.index),
]
'''
VIEWS3='''from django.http import Http404, HttpResponse

POSTS = {
    1: "Hello Django",
    2: "From Python to the web",
}


def index(request):
    return HttpResponse("<h1>Learning Blog</h1><p>Hello, Django!</p>")


def about(request):
    return HttpResponse("Learning Blog: a classroom project")


def detail(request, post_id):
    title = POSTS.get(post_id)
    if title is None:
        raise Http404("Post not found")
    return HttpResponse(f"Post {post_id}: {title}")
'''
APPURLS3='''from django.urls import path
from . import views

app_name = "blog"

urlpatterns = [
    path("", views.index, name="index"),
    path("about/", views.about, name="about"),
    path("<int:post_id>/", views.detail, name="detail"),
]
'''
CHECKPOINTS={1:deepcopy(COMMON)}
second=deepcopy(COMMON)
second['config/settings.py']=second['config/settings.py'].replace('    \"django.contrib.staticfiles\",','    \"django.contrib.staticfiles\",\n    \"blog.apps.BlogConfig\",')
second.update({'config/urls.py':URLS2,'blog/__init__.py':'','blog/apps.py':'''from django.apps import AppConfig

class BlogConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "blog"
''','blog/views.py':VIEWS2,'blog/urls.py':APPURLS2,'blog/models.py':'','blog/admin.py':'','blog/migrations/__init__.py':''})
CHECKPOINTS[2]=second
third=deepcopy(second);third.update({'blog/views.py':VIEWS3,'blog/urls.py':APPURLS3});CHECKPOINTS[3]=third
