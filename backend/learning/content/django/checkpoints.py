"""Cumulative snapshots for a separate, local Django 5.2 teaching project."""
from textwrap import dedent

from .projects import CHECKPOINTS


def source(value):
    return dedent(value).strip() + "\n"


class CourseFiles:
    def __init__(self):
        self.files = CHECKPOINTS[3].copy()
        self.snapshots = {}
        self.changes = {}

    def save(self, number, updates=None):
        self.files.update(updates or {})
        self.snapshots[number] = self.files.copy()
        self.changes[number] = tuple(updates or {})

    def add(self, name, text):
        return self.files[name].rstrip() + "\n\n\n" + source(text)

    def replace(self, name, old, new):
        code = self.files[name]
        if code.count(old) != 1:
            raise ValueError(f"Expected one occurrence in {name}: {old!r}")
        return code.replace(old, new)


course = CourseFiles()
save = course.save
add = course.add
replace = course.replace
views = "blog/views.py"
urls = "blog/urls.py"
models = "blog/models.py"
forms = "blog/forms.py"
settings = "config/settings.py"
templates = "blog/templates/blog/"
detail = templates + "detail.html"
index = templates + "index.html"
base = templates + "base.html"

save(4, {views: course.files[views].replace(
    'return HttpResponse("<h1>Learning Blog</h1><p>Hello, Django!</p>")',
    '''name = request.GET.get("name", "Guest")
    response = HttpResponse(f"Hello, {name}!", content_type="text/plain")
    response["X-Lesson"] = "request"
    return response'''),
})
save(5, {
    views: source('''
        from django.http import Http404, HttpResponse
        from django.shortcuts import render

        POSTS = {1: "Hello Django", 2: "From Python to the web"}


        def index(request):
            return render(request, "blog/index.html", {
                "name": request.GET.get("name", "Guest"),
                "posts": POSTS.items(),
            })


        def about(request):
            return HttpResponse("Learning Blog: a classroom project")


        def detail(request, post_id):
            title = POSTS.get(post_id)
            if title is None:
                raise Http404("Post not found")
            return render(request, "blog/detail.html", {"title": title})
    '''),
    index: source('''
        <h1>Learning Blog</h1>
        <p>Hello, {{ name }}!</p>
        <ul>
          {% for id, title in posts %}
            <li><a href="{% url 'blog:detail' id %}">{{ title }}</a></li>
          {% empty %}
            <li>No posts yet.</li>
          {% endfor %}
        </ul>
    '''),
    detail: '<h1>{{ title }}</h1>\n',
})
save(6, {
    base: source('''
        <!doctype html>
        <html lang="en">
        <head>
          <meta charset="utf-8">
          <meta name="viewport" content="width=device-width, initial-scale=1">
          <title>{% block title %}Learning Blog{% endblock %}</title>
        </head>
        <body>
          <nav><a href="{% url 'blog:index' %}">Home</a></nav>
          <main>{% block content %}{% endblock %}</main>
        </body>
        </html>
    '''),
    index: '{% extends "blog/base.html" %}\n{% block content %}\n' + course.files[index] + '{% endblock %}\n',
    detail: source('''
        {% extends "blog/base.html" %}
        {% block title %}{{ title }} · Learning Blog{% endblock %}
        {% block content %}<h1>{{ title }}</h1>{% endblock %}
    '''),
})
save(7, {
    base: course.files[base].replace(
        '<!doctype html>', '{% load static %}\n<!doctype html>'
    ).replace(
        '</head>',
        '''  <link rel="stylesheet" href="{% static 'blog/site.css' %}">
        </head>'''
    ).replace(
        '<main>', '<main class="section"><div class="container">'
    ).replace('</main>', '</div></main>'),
    "blog/static/blog/site.css": source('''
        /* Small offline fallback for the Bulma layout used in this lesson. */
        body { font-family: system-ui, sans-serif; margin: 0; color: #182339; }
        nav { padding: 1rem 2rem; background: #e8effa; }
        .section { padding: 2rem 1rem; }
        .container { max-width: 52rem; margin-inline: auto; }
        .button { display: inline-block; padding: .4rem .8rem; }
    '''),
})
save(8, {"lab/tables.sql": source('''
    PRAGMA foreign_keys = ON;
    CREATE TABLE category (id INTEGER PRIMARY KEY, name TEXT NOT NULL);
    CREATE TABLE post (
        id INTEGER PRIMARY KEY,
        title TEXT NOT NULL,
        category_id INTEGER NOT NULL REFERENCES category(id)
    );
    INSERT INTO category VALUES (1, 'News'), (2, 'Guides');
    INSERT INTO post VALUES (1, 'First Post', 1), (2, 'Learn SQL', 2);

    SELECT post.title, category.name
    FROM post
    JOIN category ON post.category_id = category.id
    ORDER BY post.id;
'''), "lab/run_tables.py": source('''
    import sqlite3
    from pathlib import Path

    sql = Path(__file__).with_name("tables.sql").read_text(encoding="utf-8")
    setup, select = sql.rsplit("SELECT", maxsplit=1)

    with sqlite3.connect(":memory:") as database:
        database.executescript(setup)
        for title, category in database.execute("SELECT" + select):
            print(title, category, sep=" | ")
''')})
save(9, {models: source('''
    from django.db import models


    class Post(models.Model):
        title = models.CharField(max_length=100)
        body = models.TextField()
        published = models.BooleanField(default=False)
        created_at = models.DateTimeField(auto_now_add=True)

        def __str__(self):
            return self.title
''')})
save(10, {
    models: replace(models, '    published =', '    summary = models.CharField(max_length=160, blank=True)\n    published ='),
    "blog/migrations/0001_initial.py": source('''
        from django.db import migrations, models


        class Migration(migrations.Migration):
            initial = True
            dependencies = []
            operations = [
                migrations.CreateModel(name="Post", fields=[
                    ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                    ("title", models.CharField(max_length=100)),
                    ("body", models.TextField()),
                    ("published", models.BooleanField(default=False)),
                    ("created_at", models.DateTimeField(auto_now_add=True)),
                ]),
            ]
    '''),
    "blog/migrations/0002_post_summary.py": source('''
        from django.db import migrations, models


        def fill_summary(apps, schema_editor):
            Post = apps.get_model("blog", "Post")
            posts = Post.objects.using(schema_editor.connection.alias)
            for post in posts.filter(summary="").iterator():
                post.summary = post.body[:160]
                post.save(using=schema_editor.connection.alias, update_fields=["summary"])


        class Migration(migrations.Migration):
            dependencies = [("blog", "0001_initial")]
            operations = [
                migrations.AddField(
                    model_name="post", name="summary",
                    field=models.CharField(max_length=160, blank=True, default=""),
                    preserve_default=False,
                ),
                migrations.RunPython(fill_summary, migrations.RunPython.noop),
            ]
    '''),
})
save(11, {"blog/admin.py": source('''
    from django.contrib import admin
    from .models import Post


    @admin.register(Post)
    class PostAdmin(admin.ModelAdmin):
        list_display = ("title", "published", "created_at")
        list_filter = ("published",)
        search_fields = ("title", "body")
''')})
save(12, {"lab/create_read.py": source('''
    from blog.models import Post

    post = Post(title="First Post", body="Hello Django", published=True)
    print(post.pk)
    post.save()
    print(Post.objects.get(pk=post.pk).title)
''')})
save(13, {
    views: source('''
        from django.http import HttpResponse
        from django.shortcuts import get_object_or_404, render
        from .models import Post


        def index(request):
            posts = Post.objects.filter(published=True).order_by("-created_at", "-pk")
            return render(request, "blog/index.html", {"posts": posts})


        def about(request):
            return HttpResponse("Learning Blog: a classroom project")


        def detail(request, post_id):
            post = get_object_or_404(Post, pk=post_id, published=True)
            return render(request, "blog/detail.html", {"post": post})
    '''),
    index: replace(index, '{% for id, title in posts %}', '{% for post in posts %}').replace(
        "'blog:detail' id %}\">{{ title }}", "'blog:detail' post.pk %}\">{{ post.title }}"
    ).replace('<p>Hello, {{ name }}!</p>\n', ''),
    detail: course.files[detail].replace('{{ title }}', '{{ post.title }}').replace(
        '</h1>{% endblock %}', '</h1><p>{{ post.body }}</p>{% endblock %}'
    ),
})
save(14, {"lab/update_delete.py": source('''
    from blog.models import Post

    post = Post.objects.create(title="Temporary Draft", body="First version")
    post.body = "Second version"
    post.save(update_fields=["body"])
    post.refresh_from_db()
    print(post.body)
    pk = post.pk
    post.delete()
    print(Post.objects.filter(pk=pk).exists())
''')})
save(15, {
    models: replace(models, 'class Post', '''class Category(models.Model):
    name = models.CharField(max_length=60, unique=True)

    def __str__(self):
        return self.name


class Post''').replace('    title =', '''    category = models.ForeignKey(
        Category, on_delete=models.PROTECT, related_name="posts",
        null=True, blank=True,
    )
    title ='''),
    "blog/migrations/0003_category_post_category.py": source('''
        from django.db import migrations, models
        import django.db.models.deletion


        class Migration(migrations.Migration):
            dependencies = [("blog", "0002_post_summary")]
            operations = [
                migrations.CreateModel(name="Category", fields=[
                    ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                    ("name", models.CharField(max_length=60, unique=True)),
                ]),
                migrations.AddField(model_name="post", name="category", field=models.ForeignKey(
                    to="blog.category", on_delete=django.db.models.deletion.PROTECT,
                    related_name="posts", null=True, blank=True,
                )),
            ]
    '''),
})
save(16, {
    views: replace(views, 'Post.objects.filter(published=True)', 'Post.objects.select_related("category").filter(published=True)'),
    index: replace(index, '{{ post.title }}</a></li>', '''{{ post.title }}</a>
              {% if post.category %} · {{ post.category.name }}{% endif %}
            </li>'''),
    "lab/related.py": source('''
        from blog.models import Category, Post

        news, _ = Category.objects.get_or_create(name="News")
        post = Post.objects.create(title="School News", body="Hello", category=news, published=True)
        print(post.category.name)
        print(list(news.posts.filter(published=True).values_list("title", flat=True)))
    '''),
})
save(17, {
    forms: source('''
        from django import forms


        class TitleForm(forms.Form):
            title = forms.CharField(max_length=100, min_length=3)

            def clean_title(self):
                title = self.cleaned_data["title"]
                if title.casefold() == "draft":
                    raise forms.ValidationError("Choose a specific title.")
                return title
    '''),
})
def blog_route(line):
    return replace(urls, 'urlpatterns = [\n', 'urlpatterns = [\n    ' + line + '\n')


save(18, {
    views: add(views, '''
        def suggest(request):
            from .forms import TitleForm
            from django.shortcuts import redirect

            if request.method == "POST":
                form = TitleForm(request.POST)
                if form.is_valid():
                    return redirect("blog:index")
            else:
                form = TitleForm()
            return render(request, "blog/form.html", {"form": form})
    '''),
    urls: blog_route('path("suggest/", views.suggest, name="suggest"),'),
    templates + "form.html": source('''
        {% extends "blog/base.html" %}
        {% block content %}
          <h1>Post form</h1>
          <form method="post">
            {% csrf_token %}
            {{ form.as_p }}
            <button type="submit">Save</button>
          </form>
        {% endblock %}
    '''),
})
save(19, {
    forms: add(forms, '''
        class PostForm(forms.ModelForm):
            class Meta:
                from .models import Post
                model = Post
                fields = ("title", "body", "category")
    ''').replace('from django import forms\n', 'from django import forms\nfrom .models import Post\n').replace('        from .models import Post\n', ''),
    views: course.files[views].replace('from .forms import TitleForm', 'from .forms import PostForm').replace(
        'TitleForm(', 'PostForm(').replace('            return redirect("blog:index")', '            form.save()\n            return redirect("blog:index")'),
})
save(20, {
    forms: add(forms, '''
        class TextUploadForm(forms.Form):
            document = forms.FileField()

            def clean_document(self):
                document = self.cleaned_data["document"]
                if document.size > 64 * 1024 or not document.name.lower().endswith(".txt"):
                    raise forms.ValidationError("Choose a text file up to 64 KB.")
                try:
                    self.text = document.read().decode("utf-8")
                except UnicodeDecodeError as error:
                    raise forms.ValidationError("Use UTF-8 text.") from error
                return document
    '''),
    views: add(views, '''
        def upload(request):
            from .forms import TextUploadForm

            if request.method == "POST":
                form = TextUploadForm(request.POST, request.FILES)
                if form.is_valid():
                    return render(request, "blog/upload.html", {"form": form, "text": form.text})
            else:
                form = TextUploadForm()
            return render(request, "blog/upload.html", {"form": form})
    '''),
    urls: blog_route('path("upload/", views.upload, name="upload"),'),
    templates + "upload.html": source('''
        {% extends "blog/base.html" %}
        {% block content %}
          <h1>Preview a text file</h1>
          <form method="post" enctype="multipart/form-data">
            {% csrf_token %}
            {{ form.as_p }}
            <button type="submit">Preview</button>
          </form>
          {% if text %}<pre>{{ text }}</pre>{% endif %}
        {% endblock %}
    '''),
})
save(21)

# Build a second app in the same local workspace. The first blog stays intact.
save(22, {"project-plan.md": source('''
    # Reading Room

    - A reader opens published stories.
    - An author signs in, creates a draft, and can publish or edit their own stories.
    - A reader can leave a comment after signing in.
    - A category groups stories. A story may have no category.
    - Two different accounts must not edit each other's content.
''')})
p_views = "press/views.py"
p_urls = "press/urls.py"
p_models = "press/models.py"
p_forms = "press/forms.py"
p_templates = "press/templates/press/"
p_base = p_templates + "base.html"
p_list = p_templates + "list.html"
p_detail = p_templates + "detail.html"
p_form = p_templates + "form.html"


def press_route(line):
    return replace(p_urls, 'urlpatterns = [\n', 'urlpatterns = [\n    ' + line + '\n')


save(23, {
    settings: replace(settings, '    "blog.apps.BlogConfig",', '    "blog.apps.BlogConfig",\n    "press",'),
    "config/urls.py": replace("config/urls.py", '    path("admin/", admin.site.urls),', '    path("admin/", admin.site.urls),\n    path("press/", include("press.urls")),'),
    "press/__init__.py": "",
    "press/migrations/__init__.py": "",
    p_urls: source('''
        from django.urls import path
        from . import views

        app_name = "press"
        urlpatterns = [
            path("", views.story_list, name="list"),
        ]
    '''),
    p_views: source('''
        from django.shortcuts import render


        def story_list(request):
            return render(request, "press/list.html")
    '''),
    p_base: source('''
        <!doctype html>
        <html lang="en">
        <head>
          <meta charset="utf-8">
          <meta name="viewport" content="width=device-width, initial-scale=1">
          <title>{% block title %}Reading Room{% endblock %}</title>
        </head>
        <body>
          <nav aria-label="Main navigation">
            <a href="{% url 'press:list' %}">Reading Room</a>
            {% block account_links %}{% endblock %}
          </nav>
          <main>{% block content %}{% endblock %}</main>
        </body>
        </html>
    '''),
    p_list: source('''
        {% extends "press/base.html" %}
        {% block content %}
          <h1>Reading Room</h1>
        {% endblock %}
    '''),
})
save(24, {
    p_models: source('''
        from django.db import models
        from django.urls import reverse


        class Story(models.Model):
            title = models.CharField(max_length=100)
            slug = models.SlugField(max_length=100, unique=True)
            body = models.TextField()
            published = models.BooleanField(default=False)
            created_at = models.DateTimeField(auto_now_add=True)

            def __str__(self):
                return self.title
    '''),
    "press/migrations/0001_initial.py": source('''
        from django.db import migrations, models


        class Migration(migrations.Migration):
            initial = True
            dependencies = []
            operations = [
                migrations.CreateModel(name="Story", fields=[
                    ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                    ("title", models.CharField(max_length=100)),
                    ("slug", models.SlugField(max_length=100, unique=True)),
                    ("body", models.TextField()),
                    ("published", models.BooleanField(default=False)),
                    ("created_at", models.DateTimeField(auto_now_add=True)),
                ]),
            ]
    '''),
    "press/admin.py": source('''
        from django.contrib import admin
        from .models import Story

        admin.site.register(Story)
    '''),
    "lab/demo_stories.py": source('''
        from press.models import Story

        Story.objects.get_or_create(slug="first-story", defaults={
            "title": "First Story", "body": "A short story.", "published": True,
        })
        Story.objects.get_or_create(slug="first-draft", defaults={
            "title": "First Draft", "body": "Still in progress.", "published": False,
        })
    '''),
})
save(25, {
    p_views: source('''
        from django.shortcuts import render
        from .models import Story


        def story_list(request):
            stories = Story.objects.filter(published=True).order_by("-created_at", "-pk")
            return render(request, "press/list.html", {"stories": stories})
    '''),
    p_list: replace(p_list, '  <h1>Reading Room</h1>', '''  <h1>Reading Room</h1>
          <ul>
            {% for story in stories %}
              <li>{{ story.title }}</li>
            {% empty %}
              <li>No stories yet.</li>
            {% endfor %}
          </ul>'''),
})
save(26, {
    p_urls: press_route('path("stories/<slug:slug>/", views.story_detail, name="detail"),'),
    p_models: course.files[p_models] + '''
    def get_absolute_url(self):
        return reverse("press:detail", kwargs={"slug": self.slug})
''',
    p_views: add(p_views, '''
        def story_detail(request, slug):
            story = get_object_or_404(Story, slug=slug, published=True)
            return render(request, "press/detail.html", {"story": story})
    ''').replace('from django.shortcuts import render', 'from django.shortcuts import get_object_or_404, render'),
    p_list: replace(p_list, '<li>{{ story.title }}</li>', '<li><a href="{{ story.get_absolute_url }}">{{ story.title }}</a></li>'),
    p_detail: source('''
        {% extends "press/base.html" %}
        {% block title %}{{ story.title }} · Reading Room{% endblock %}
        {% block content %}
          <h1>{{ story.title }}</h1>
          {{ story.body|linebreaks }}
          {% block story_actions %}{% endblock %}
          {% block discussion %}{% endblock %}
        {% endblock %}
    '''),
})
save(27, {
    p_forms: source('''
        from django import forms
        from .models import Story


        class StoryForm(forms.ModelForm):
            class Meta:
                model = Story
                fields = ("title", "slug", "body", "published")
    '''),
    p_views: add(p_views, '''
        @staff_member_required
        def story_create(request):
            form = StoryForm(request.POST) if request.method == "POST" else StoryForm()
            if request.method == "POST" and form.is_valid():
                story = form.save()
                return redirect(story if story.published else "press:list")
            return render(request, "press/form.html", {"form": form, "heading": "New Story"})
    ''').replace('from django.shortcuts import get_object_or_404, render', '''from django.contrib.admin.views.decorators import staff_member_required
        from django.shortcuts import get_object_or_404, redirect, render
        from .forms import StoryForm'''.replace('\n        ', '\n')),
    p_urls: press_route('path("new/", views.story_create, name="create"),'),
    p_form: source('''
        {% extends "press/base.html" %}
        {% block content %}
          <h1>{{ heading }}</h1>
          <form method="post">
            {% csrf_token %}
            {{ form.as_p }}
            <button type="submit">Save</button>
          </form>
        {% endblock %}
    '''),
})
save(28, {
    p_views: add(p_views, '''
        @staff_member_required
        def story_edit(request, slug):
            story = get_object_or_404(Story, slug=slug)
            form = StoryForm(request.POST, instance=story) if request.method == "POST" else StoryForm(instance=story)
            form.fields["slug"].disabled = True
            if request.method == "POST" and form.is_valid():
                story = form.save()
                return redirect(story if story.published else "press:list")
            return render(request, "press/form.html", {"form": form, "heading": "Edit Story"})
    '''),
    p_urls: press_route('path("stories/<slug:slug>/edit/", views.story_edit, name="edit"),'),
})
save(29, {
    p_views: add(p_views, '''
        @staff_member_required
        @require_POST
        def story_delete(request, slug):
            get_object_or_404(Story, slug=slug).delete()
            return redirect("press:list")
    ''').replace('from .forms import StoryForm', 'from django.views.decorators.http import require_POST\nfrom .forms import StoryForm'),
    p_urls: press_route('path("stories/<slug:slug>/delete/", views.story_delete, name="delete"),'),
    p_detail: replace(p_detail, '{% block story_actions %}{% endblock %}', '''
          {% block story_actions %}
            {% if user.is_staff %}
              <a href="{% url 'press:edit' story.slug %}">Edit</a>
              <form method="post" action="{% url 'press:delete' story.slug %}">
                {% csrf_token %}
                <button type="submit">Delete</button>
              </form>
            {% endif %}
          {% endblock %}'''),
})
save(30, {
    settings: course.files[settings] + source('''
        AUTH_PASSWORD_VALIDATORS = [
            {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
            {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
            {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
            {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
        ]
    '''),
    p_views: add(p_views, '''
        def signup(request):
            form = UserCreationForm(request.POST) if request.method == "POST" else UserCreationForm()
            if request.method == "POST" and form.is_valid():
                form.save()
                return redirect("press:list")
            return render(request, "press/form.html", {"form": form, "heading": "Sign Up"})
    ''').replace('from django.shortcuts import', 'from django.contrib.auth.forms import UserCreationForm\nfrom django.shortcuts import'),
    p_urls: press_route('path("signup/", views.signup, name="signup"),'),
    p_base: replace(p_base, '{% block account_links %}{% endblock %}', '<a href="{% url \'press:signup\' %}">Sign up</a>'),
})
save(31, {
    settings: course.files[settings] + source('''
        LOGIN_URL = "press:login"
        LOGIN_REDIRECT_URL = "press:list"
        LOGOUT_REDIRECT_URL = "press:list"
    '''),
    p_urls: press_route('path("login/", auth_views.LoginView.as_view(template_name="press/login.html"), name="login"),\n    path("logout/", auth_views.LogoutView.as_view(), name="logout"),').replace(
        'from django.urls', 'from django.contrib.auth import views as auth_views\nfrom django.urls'
    ),
    p_base: replace(p_base, '<a href="{% url \'press:signup\' %}">Sign up</a>', '''
            {% if user.is_authenticated %}
              <span>{{ user.username }}</span>
              <form method="post" action="{% url 'press:logout' %}">
                {% csrf_token %}
                <button type="submit">Sign out</button>
              </form>
            {% else %}
              <a href="{% url 'press:login' %}">Sign in</a>
              <a href="{% url 'press:signup' %}">Sign up</a>
            {% endif %}'''),
    p_templates + "login.html": source('''
        {% extends "press/base.html" %}
        {% block content %}
          <h1>Sign In</h1>
          <form method="post">
            {% csrf_token %}
            {{ form.as_p }}
            {% if next %}<input type="hidden" name="next" value="{{ next }}">{% endif %}
            <button type="submit">Sign in</button>
          </form>
        {% endblock %}
    '''),
})
save(32, {
    p_models: replace(p_models, '    title =', '''    author = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.SET_NULL,
        null=True, blank=True, related_name="stories",
    )
    title =''').replace('from django.db', 'from django.conf import settings\nfrom django.db'),
    "press/migrations/0002_story_author.py": source('''
        from django.conf import settings
        from django.db import migrations, models
        import django.db.models.deletion


        class Migration(migrations.Migration):
            dependencies = [
                ("press", "0001_initial"),
                migrations.swappable_dependency(settings.AUTH_USER_MODEL),
            ]
            operations = [
                migrations.AddField(model_name="story", name="author", field=models.ForeignKey(
                    to=settings.AUTH_USER_MODEL, on_delete=django.db.models.deletion.SET_NULL,
                    null=True, blank=True, related_name="stories",
                )),
            ]
    '''),
    p_views: course.files[p_views].replace(
        'from django.contrib.admin.views.decorators import staff_member_required', 'from django.contrib.auth.decorators import login_required'
    ).replace('@staff_member_required', '@login_required').replace(
        'story = form.save()\n        return redirect(story if story.published else "press:list")',
        '''story = form.save(commit=False)
        story.author = request.user
        story.save()
        return redirect(story)''', 1
    ).replace('slug=slug, published=True)', 'slug=slug)\n    if not story.published and story.author_id != request.user.pk:\n        raise Http404("Story not found")\n    if not story.published and not request.user.is_authenticated:\n        raise Http404("Story not found")').replace(
        'story = get_object_or_404(Story, slug=slug)\n    form', 'story = get_object_or_404(Story, slug=slug, author=request.user)\n    form'
    ).replace('get_object_or_404(Story, slug=slug).delete()', 'get_object_or_404(Story, slug=slug, author=request.user).delete()').replace(
        'from django.shortcuts', 'from django.http import Http404\nfrom django.shortcuts'
    ).replace('if not story.published and story.author_id != request.user.pk:\n        raise Http404("Story not found")\n    if not story.published and not request.user.is_authenticated:', 'if not story.published and (not request.user.is_authenticated or story.author_id != request.user.pk):').replace(
        'return redirect(story if story.published else "press:list")', 'return redirect(story)'
    ),
    p_detail: replace(p_detail, '{% if user.is_staff %}', '{% if user.is_authenticated and user.pk == story.author_id %}'),
    p_base: replace(p_base, '<span>{{ user.username }}</span>', '<span>{{ user.username }}</span>\n          <a href="{% url \'press:create\' %}">New Story</a>'),
})
save(33, {
    p_urls: press_route('path("profile/", views.profile, name="profile"),\n    path("profile/edit/", views.profile_edit, name="profile-edit"),'),
    p_forms: add(p_forms, '''
        class ProfileForm(forms.ModelForm):
            class Meta:
                model = get_user_model()
                fields = ("first_name", "last_name")
    ''').replace("from django import forms", "from django import forms\nfrom django.contrib.auth import get_user_model"),
    p_views: add(p_views, '''
        @login_required
        def profile(request):
            stories = request.user.stories.order_by("-created_at", "-pk")
            return render(request, "press/profile.html", {"stories": stories})


        @login_required
        def profile_edit(request):
            form = ProfileForm(request.POST if request.method == "POST" else None, instance=request.user)
            if request.method == "POST" and form.is_valid():
                form.save()
                return redirect("press:profile")
            return render(request, "press/form.html", {"form": form, "heading": "Edit Profile"})
    ''').replace("from .forms import StoryForm", "from .forms import ProfileForm, StoryForm"),
    p_base: replace(p_base, '<span>{{ user.username }}</span>', '<a href="{% url \'press:profile\' %}">{{ user.username }}</a>'),
    p_templates + "profile.html": source('''
        {% extends "press/base.html" %}
        {% block content %}
          <h1>My Stories</h1>
          <p>{{ user.get_full_name|default:user.username }}</p>
          <a href="{% url 'press:profile-edit' %}">Edit profile</a>
          <ul>
            {% for story in stories %}
              <li><a href="{{ story.get_absolute_url }}">{{ story.title }}</a>
                  {% if not story.published %} · Draft{% endif %}</li>
            {% empty %}
              <li>No stories yet.</li>
            {% endfor %}
          </ul>
        {% endblock %}
    '''),
})
save(34, {
    p_models: replace(p_models, '    published =', '    cover = models.ImageField(upload_to="covers/", blank=True)\n    published ='),
    "press/migrations/0003_story_cover.py": source('''
        from django.db import migrations, models


        class Migration(migrations.Migration):
            dependencies = [("press", "0002_story_author")]
            operations = [
                migrations.AddField(model_name="story", name="cover", field=models.ImageField(
                    upload_to="covers/", blank=True,
                )),
            ]
    '''),
    settings: course.files[settings] + source('''
        MEDIA_URL = "/media/"
        MEDIA_ROOT = BASE_DIR / "media"
    '''),
    p_urls: press_route('path("stories/<slug:slug>/cover/", views.story_cover, name="cover"),'),
    p_forms: replace(p_forms, '("title", "slug", "body", "published")', '("title", "slug", "body", "cover", "published")') + '''
    def clean_cover(self):
        cover = self.cleaned_data.get("cover")
        if not cover or "cover" not in self.files:
            return cover
        if cover.size > 2 * 1024 * 1024:
            raise forms.ValidationError("Choose an image up to 2 MB.")
        if cover.image.format not in {"PNG", "JPEG"}:
            raise forms.ValidationError("Choose a PNG or JPEG image.")
        if max(cover.image.size) > 2400:
            raise forms.ValidationError("Image dimensions must be at most 2400 pixels.")
        return cover
''',
    p_views: add(p_views, '''
        def story_cover(request, slug):
            story = visible_story(request, slug)
            if not story.cover:
                raise Http404("Cover not found")
            try:
                cover = story.cover.open("rb")
            except FileNotFoundError as error:
                raise Http404("Cover not found") from error

            signature = cover.read(8)
            cover.seek(0)
            content_type = "image/png" if signature.startswith(b"\\x89PNG") else "image/jpeg"
            response = FileResponse(cover, content_type=content_type)
            response["X-Content-Type-Options"] = "nosniff"
            response["Cache-Control"] = "private, no-store"
            return response


        def visible_story(request, slug):
            story = get_object_or_404(Story, slug=slug)
            if not story.published and (not request.user.is_authenticated or story.author_id != request.user.pk):
                raise Http404("Story not found")
            return story
    ''').replace('StoryForm(request.POST', 'StoryForm(request.POST, request.FILES').replace(
        'from django.http import Http404', 'from django.http import FileResponse, Http404'
    ).replace('''    story = get_object_or_404(Story, slug=slug)
    if not story.published and (not request.user.is_authenticated or story.author_id != request.user.pk):
        raise Http404("Story not found")''', '    story = visible_story(request, slug)', 1),
    p_form: replace(p_form, '<form method="post">', '<form method="post" enctype="multipart/form-data">'),
    p_detail: replace(p_detail, '{{ story.body|linebreaks }}', '''{% if story.cover %}<img src="{% url 'press:cover' story.slug %}" alt="" width="320">{% endif %}
  {{ story.body|linebreaks }}'''),
    "requirements.txt": "Django>=5.2,<5.3\nPillow>=11,<13\n",
})
save(35, {
    p_models: add(p_models, '''
        class Comment(models.Model):
            story = models.ForeignKey(Story, on_delete=models.CASCADE, related_name="comments")
            author = models.ForeignKey(
                settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, related_name="comments"
            )
            body = models.CharField(max_length=300)
            created_at = models.DateTimeField(auto_now_add=True)
    '''),
    "press/migrations/0004_comment.py": source('''
        from django.conf import settings
        from django.db import migrations, models
        import django.db.models.deletion


        class Migration(migrations.Migration):
            dependencies = [
                ("press", "0003_story_cover"),
                migrations.swappable_dependency(settings.AUTH_USER_MODEL),
            ]
            operations = [
                migrations.CreateModel(name="Comment", fields=[
                    ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                    ("body", models.CharField(max_length=300)),
                    ("created_at", models.DateTimeField(auto_now_add=True)),
                    ("author", models.ForeignKey(to=settings.AUTH_USER_MODEL, on_delete=django.db.models.deletion.SET_NULL, null=True, related_name="comments")),
                    ("story", models.ForeignKey(to="press.story", on_delete=django.db.models.deletion.CASCADE, related_name="comments")),
                ]),
            ]
    '''),
    p_views: replace(p_views, '{"story": story}', '{"story": story, "comments": story.comments.select_related("author").order_by("created_at", "pk")}'),
    p_detail: replace(p_detail, '{% block discussion %}{% endblock %}', '''
          {% block discussion %}
            <h2>Comments</h2>
            {% for comment in comments %}
              <p><strong>{{ comment.author.username|default:"Former member" }}</strong> · {{ comment.body }}</p>
            {% empty %}
              <p>No comments yet.</p>
            {% endfor %}
          {% endblock %}'''),
})
save(36, {
    p_forms: add(p_forms, '''
        class CommentForm(forms.ModelForm):
            class Meta:
                model = Comment
                fields = ("body",)
    ''').replace('from .models import Story', 'from .models import Comment, Story'),
    p_views: add(p_views, '''
        @login_required
        @require_POST
        def comment_create(request, slug):
            story = get_object_or_404(Story, slug=slug, published=True)
            form = CommentForm(request.POST)
            if not form.is_valid():
                return render(request, "press/detail.html", discussion(story, form), status=400)
            comment = form.save(commit=False)
            comment.story = story
            comment.author = request.user
            comment.save()
            return redirect(story)


        @login_required
        @require_POST
        def comment_delete(request, pk):
            comment = get_object_or_404(Comment, pk=pk, author=request.user, story__published=True)
            story = comment.story
            comment.delete()
            return redirect(story)


        def discussion(story, form):
            return {
                "story": story,
                "comments": story.comments.select_related("author").order_by("created_at", "pk"),
                "comment_form": form,
            }
    ''').replace('from .forms import ProfileForm, StoryForm', 'from .forms import CommentForm, ProfileForm, StoryForm').replace(
        'from .models import Story', 'from .models import Comment, Story'
    ).replace('{"story": story, "comments": story.comments.select_related("author").order_by("created_at", "pk")}', 'discussion(story, CommentForm())'),
    p_urls: press_route('path("stories/<slug:slug>/comments/", views.comment_create, name="comment-create"),\n    path("comments/<int:pk>/delete/", views.comment_delete, name="comment-delete"),'),
    p_detail: replace(p_detail, '<h2>Comments</h2>', '''
            <h2>Comments</h2>
            {% if user.is_authenticated and story.published %}
              <form method="post" action="{% url 'press:comment-create' story.slug %}">
                {% csrf_token %}
                {{ comment_form.as_p }}
                <button type="submit">Comment</button>
              </form>
            {% endif %}''').replace(
        '{{ comment.body }}</p>', '''{{ comment.body }}</p>
              {% if user.is_authenticated and user.pk == comment.author_id and story.published %}
                <form method="post" action="{% url 'press:comment-delete' comment.pk %}">
                  {% csrf_token %}
                  <button type="submit">Delete comment</button>
                </form>
              {% endif %}'''
    ),
})
save(37, {
    p_models: replace(p_models, 'class Story', '''class Category(models.Model):
    name = models.CharField(max_length=60)
    slug = models.SlugField(max_length=60, unique=True)

    def __str__(self):
        return self.name


class Story''').replace('class Story(models.Model):\n', '''class Story(models.Model):
    category = models.ForeignKey(
        Category, on_delete=models.SET_NULL, null=True, blank=True, related_name="stories"
    )
'''),
    "press/migrations/0005_category_story_category.py": source('''
        from django.db import migrations, models
        import django.db.models.deletion


        class Migration(migrations.Migration):
            dependencies = [("press", "0004_comment")]
            operations = [
                migrations.CreateModel(name="Category", fields=[
                    ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                    ("name", models.CharField(max_length=60)),
                    ("slug", models.SlugField(max_length=60, unique=True)),
                ]),
                migrations.AddField(model_name="story", name="category", field=models.ForeignKey(
                    to="press.category", on_delete=django.db.models.deletion.SET_NULL,
                    null=True, blank=True, related_name="stories",
                )),
            ]
    '''),
    "press/admin.py": add("press/admin.py", 'admin.site.register(Category)').replace('from .models import Story', 'from .models import Category, Story'),
    p_forms: replace(p_forms, '"body", "cover"', '"body", "category", "cover"'),
    p_views: replace(p_views, '''    stories = Story.objects.filter(published=True).order_by("-created_at", "-pk")
    return render(request, "press/list.html", {"stories": stories})''', '''    category_slug = request.GET.get("category", "")
    stories = Story.objects.filter(published=True).select_related("category").order_by("-created_at", "-pk")
    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        stories = stories.filter(category=category)
    return render(request, "press/list.html", {
        "stories": stories,
        "categories": Category.objects.order_by("name", "pk"),
        "category_slug": category_slug,
    })''').replace('from .models import Comment, Story', 'from .models import Category, Comment, Story'),
    p_list: replace(p_list, '<h1>Reading Room</h1>', '''<h1>Reading Room</h1>
          <form method="get">
            <label for="category">Category</label>
            <select name="category" id="category">
              <option value="">All</option>
              {% for category in categories %}
                <option value="{{ category.slug }}"{% if category.slug == category_slug %} selected{% endif %}>{{ category.name }}</option>
              {% endfor %}
            </select>
            <button type="submit">Filter</button>
          </form>''').replace('{{ story.title }}</a></li>', '{{ story.title }}</a>{% if story.category %} · {{ story.category.name }}{% endif %}</li>'),
})
save(38, {
    p_views: replace(p_views, '    return render(request, "press/list.html", {', '''    query = request.GET.get("q", "").strip()[:100]
    if query:
        stories = stories.filter(Q(title__icontains=query) | Q(body__icontains=query))
    return render(request, "press/list.html", {
        "query": query,''').replace('from django.http import', 'from django.db.models import Q\nfrom django.http import'),
    p_list: replace(p_list, '<form method="get">', '''<form method="get">
            <label for="q">Search stories</label>
            <input type="search" id="q" name="q" value="{{ query }}" maxlength="100">'''),
})
save(39, {
    p_views: replace(p_views, '        "stories": stories,', '        "page": Paginator(stories, 5).get_page(request.GET.get("page")),').replace(
        'from django.db.models import Q', 'from django.core.paginator import Paginator\nfrom django.db.models import Q'
    ),
    p_list: replace(p_list, 'story in stories', 'story in page').replace('</ul>', '''</ul>
          {% if page.has_other_pages %}
            <nav aria-label="Story pages">
              {% if page.has_previous %}
                <a href="{% querystring page=page.previous_page_number %}">Previous</a>
              {% endif %}
              <span>Page {{ page.number }} of {{ page.paginator.num_pages }}</span>
              {% if page.has_next %}
                <a href="{% querystring page=page.next_page_number %}">Next</a>
              {% endif %}
            </nav>
          {% endif %}'''),
})
save(40, {
    "lab/qa.md": source('''
        | Actor | Action | Expected |
        | --- | --- | --- |
        | Guest | GET /press/stories/first-draft/ | 404 |
        | Guest | Open the profile | Sign-in redirect |
        | Owner | Submit an empty title | Errors, no change |
        | Other signed-in user | GET a foreign edit URL | 404 |
        | Signed-in user | Search and click Next | Query and category preserved |
        | Owner | GET the delete URL | 405, story preserved |
    '''),
})
save(41, {
    p_views: replace(p_views, '''@login_required
def profile(request):
    stories = request.user.stories.order_by("-created_at", "-pk")
    return render(request, "press/profile.html", {"stories": stories})''', '''class ProfileView(LoginRequiredMixin, ListView):
    template_name = "press/profile.html"
    context_object_name = "stories"

    def get_queryset(self):
        return self.request.user.stories.order_by("-created_at", "-pk")''').replace(
        'from django.contrib.auth.forms', 'from django.contrib.auth.mixins import LoginRequiredMixin\nfrom django.contrib.auth.forms'
    ).replace('from django.views.decorators.http import require_POST', 'from django.views.decorators.http import require_POST\nfrom django.views.generic import ListView'),
    p_urls: replace(p_urls, 'views.profile,', 'views.ProfileView.as_view(),'),
})
save(42, {"press/test_models_forms.py": source('''
    from django.test import TestCase
    from django.urls import reverse
    from .forms import CommentForm, StoryForm
    from .models import Story


    class ModelFormTests(TestCase):
        def setUp(self):
            self.story = Story.objects.create(title="First Story", slug="first", body="Hello")

        def test_story_title_and_url(self):
            self.assertEqual(str(self.story), "First Story")
            self.assertFalse(self.story.published)
            self.assertEqual(self.story.get_absolute_url(), reverse("press:detail", args=["first"]))

        def test_duplicate_slug_is_invalid(self):
            form = StoryForm({"title": "Second", "slug": "first", "body": "Hello"})
            self.assertFalse(form.is_valid())
            self.assertEqual(form.errors.as_data()["slug"][0].code, "unique")

        def test_empty_comment_is_invalid(self):
            self.assertFalse(CommentForm({"body": "   "}).is_valid())
''')})
save(43, {"press/test_access.py": source('''
    from django.contrib.auth import get_user_model
    from django.test import Client, TestCase
    from django.urls import reverse
    from .models import Comment, Story


    class AccessTests(TestCase):
        def setUp(self):
            User = get_user_model()
            self.owner = User.objects.create_user("alex")
            self.other = User.objects.create_user("sam")
            self.story = Story.objects.create(
                title="First Story", slug="first", body="Hello", author=self.owner,
            )
            self.edit = reverse("press:edit", args=[self.story.slug])
            self.delete = reverse("press:delete", args=[self.story.slug])

        def test_guest_and_other_cannot_read_draft(self):
            self.assertEqual(self.client.get(self.story.get_absolute_url()).status_code, 404)
            self.client.force_login(self.other)
            self.assertEqual(self.client.get(self.story.get_absolute_url()).status_code, 404)

        def test_other_cannot_edit_or_delete(self):
            self.client.force_login(self.other)
            self.assertEqual(self.client.post(self.edit, {"title": "Changed"}).status_code, 404)
            self.assertEqual(self.client.post(self.delete).status_code, 404)
            self.story.refresh_from_db()
            self.assertEqual(self.story.title, "First Story")

        def test_delete_requires_post_and_csrf(self):
            client = Client(enforce_csrf_checks=True)
            client.force_login(self.owner)
            self.assertEqual(client.get(self.delete).status_code, 405)
            self.assertEqual(client.post(self.delete).status_code, 403)
            client.get(self.story.get_absolute_url())
            token = client.cookies["csrftoken"].value
            self.assertRedirects(client.post(self.delete, {"csrfmiddlewaretoken": token}), reverse("press:list"))
            self.assertFalse(Story.objects.filter(pk=self.story.pk).exists())

        def test_comment_uses_signed_in_author_and_url_story(self):
            self.story.published = True
            self.story.save(update_fields=["published"])
            self.client.force_login(self.other)
            response = self.client.post(reverse("press:comment-create", args=["first"]), {
                "body": "Nice story", "author": self.owner.pk, "story": 999,
            })
            self.assertRedirects(response, self.story.get_absolute_url())
            comment = Comment.objects.get()
            self.assertEqual((comment.author, comment.story), (self.other, self.story))
            self.client.force_login(self.owner)
            self.assertEqual(self.client.post(reverse("press:comment-delete", args=[comment.pk])).status_code, 404)
''')})
save(44, {
    "config/urls.py": course.files["config/urls.py"] + '\nhandler404 = "press.views.not_found"\n',
    p_views: add(p_views, '''
        def not_found(request, exception):
            return render(request, "press/404.html", status=404)
    '''),
    p_templates + "404.html": source('''
        {% extends "press/base.html" %}
        {% block content %}
          <h1>Page not found</h1>
          <a href="{% url 'press:list' %}">Back to stories</a>
        {% endblock %}
    '''),
    "press/test_integration.py": source('''
        from django.test import TestCase, override_settings
        from django.urls import reverse
        from .models import Category, Story


        class IntegrationTests(TestCase):
            @override_settings(DEBUG=False)
            def test_custom_404_keeps_status(self):
                response = self.client.get("/missing/")
                self.assertContains(response, "Back to stories", status_code=404)

            def test_pagination_keeps_search_and_category(self):
                category = Category.objects.create(name="News", slug="news")
                for number in range(6):
                    Story.objects.create(
                        title=f"Guide {number}", slug=f"guide-{number}", body="Read more",
                        category=category, published=True,
                    )
                path = reverse("press:list")
                response = self.client.get(path, {"q": "Guide", "category": "news"})
                self.assertContains(response, "?q=Guide&amp;category=news&amp;page=2")
                response = self.client.get(path, {"q": "Guide", "category": "news", "page": "2"})
                self.assertContains(response, "Page 2 of 2")
                self.assertEqual(len(response.context["page"].object_list), 1)
    
            @override_settings(PASSWORD_HASHERS=["django.contrib.auth.hashers.MD5PasswordHasher"])
            def test_signup_login_create_edit_logout(self):
                from django.contrib.auth import get_user_model

                password = "Long!BookPassword-17"
                response = self.client.post(reverse("press:signup"), {
                    "username": "alex", "password1": password, "password2": password, "is_staff": True,
                })
                self.assertRedirects(response, reverse("press:list"))
                user = get_user_model().objects.get(username="alex")
                self.assertFalse(user.is_staff)
                self.assertTrue(user.check_password(password))

                response = self.client.post(reverse("press:login"), {"username": "alex", "password": password})
                self.assertRedirects(response, reverse("press:list"))
                self.assertRedirects(self.client.post(reverse("press:create"), {
                    "title": "Draft", "slug": "new", "body": "Hello",
                }), reverse("press:detail", args=["new"]))
                story = Story.objects.get(slug="new")
                self.assertEqual(story.author, user)
                self.assertFalse(story.published)
                self.assertContains(self.client.get(reverse("press:profile")), "Draft")
                self.assertRedirects(self.client.post(reverse("press:profile-edit"), {
                    "first_name": "Alex", "last_name": "Reed", "is_staff": True,
                }), reverse("press:profile"))
                user.refresh_from_db()
                self.assertEqual(user.first_name, "Alex")
                self.assertFalse(user.is_staff)

                response = self.client.post(reverse("press:edit", args=["new"]), {
                    "title": "Updated", "slug": "changed", "body": "Hello", "published": "on",
                })
                self.assertRedirects(response, story.get_absolute_url())
                story.refresh_from_db()
                self.assertEqual((story.slug, story.title, story.published), ("new", "Updated", True))
                self.assertRedirects(self.client.post(reverse("press:logout")), reverse("press:list"))
                self.assertNotIn("_auth_user_id", self.client.session)

            def test_cover_validation_and_draft_access(self):
                import tempfile
                from io import BytesIO
                from django.contrib.auth import get_user_model
                from django.core.files.uploadedfile import SimpleUploadedFile
                from PIL import Image

                user = get_user_model().objects.create_user("alex")
                self.client.force_login(user)
                fields = {"title": "Image Draft", "slug": "image-draft", "body": "Hello"}
                create = reverse("press:create")
                fake = SimpleUploadedFile("cover.png", b"not an image", content_type="image/png")
                self.assertEqual(self.client.post(create, {**fields, "cover": fake}).status_code, 200)
                self.assertFalse(Story.objects.filter(slug="image-draft").exists())

                data = BytesIO()
                Image.new("RGB", (4, 4), "blue").save(data, format="PNG")
                upload = SimpleUploadedFile("cover.png", data.getvalue(), content_type="image/png")
                with tempfile.TemporaryDirectory() as media, override_settings(MEDIA_ROOT=media):
                    self.assertEqual(self.client.post(create, {**fields, "cover": upload}).status_code, 302)
                    cover = reverse("press:cover", args=["image-draft"])
                    response = self.client.get(cover)
                    self.assertEqual(response.status_code, 200)
                    self.assertEqual(response["Content-Type"], "image/png")
                    self.assertEqual(b"".join(response.streaming_content), data.getvalue())
                    response.close()
                    self.client.logout()
                    self.assertEqual(self.client.get(cover).status_code, 404)
                    Story.objects.filter(slug="image-draft").update(published=True)
                    response = self.client.get(cover)
                    self.assertEqual(response.status_code, 200)
                    response.close()
'''),
})
save(45, {"lab/practical.md": source('''
    # Independent practical check

    Add an About page inside press. Use a named URL and the shared base template.
    Keep the page readable by a guest. Add a test for the 200 status and its heading.
    Then explain which separate test proves that a draft is still private.
''')})
save(46, {"lab/bug_report.md": source('''
    # Reproducible report

    - Account and starting data: Alex, two stories, one draft.
    - Reproduction: log in as Sam and open Alex's edit URL.
    - Expected: 404 and unchanged story in the database.
    - Actual: record the exact status and state.
    - Check: press.test_access.AccessTests.test_other_cannot_edit_or_delete
''')})
save(47, {"lab/defense.md": source('''
    # Defense checklist

    - Introduce the problem and show the publication flow as a visitor and author.
    - Follow one address through URL, view, ORM, template and response.
    - Demonstrate access with a second account, then run its regression test.
    - Name one real project limitation and one small next improvement.
''')})
