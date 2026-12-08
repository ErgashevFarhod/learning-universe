from django.contrib import admin
from django.urls import path
from learning import views, access_links
urlpatterns=[path('api/access-links/inspect/',access_links.inspect_link),path('api/access-links/redeem/',access_links.redeem),path('admin/',admin.site.urls),path('api/health/',views.health),path('api/session/',views.session),path('api/register/',views.register),path('api/login/',views.sign_in),path('api/logout/',views.sign_out),path('api/content/',views.content),path('api/content/<slug:slug>/',views.content_detail),path('api/content/<slug:slug>/checkpoint/',views.django_checkpoint),path('api/content/<slug:slug>/teacher-solution/<slug:key>/',views.teacher_solution),path('api/content/<slug:slug>/answer/<slug:key>/',views.check_answer)]


# Single-host deploy: the built React page and its root-level worker scripts (folders like assets/ are static mappings).
from django.conf import settings  # noqa: E402
if settings.FRONTEND_DIST:
    from pathlib import Path
    from django.http import FileResponse, Http404

    ROOT_FILES = {'': 'index.html', 'python-files.js': 'python-files.js', 'python-input.js': 'python-input.js', 'python-worker.js': 'python-worker.js', 'favicon.svg': 'favicon.svg'}

    def frontend(request, name=''):
        path = Path(settings.FRONTEND_DIST) / ROOT_FILES.get(name, '')
        if name not in ROOT_FILES or not path.is_file():
            raise Http404
        kind = 'text/html; charset=utf-8' if name == '' else 'image/svg+xml' if name.endswith('.svg') else 'text/javascript; charset=utf-8'
        response = FileResponse(path.open('rb'), content_type=kind)
        if name == '':
            response['Cache-Control'] = 'no-cache'
        return response

    # Exact paths only, so /admin (no slash) still gets Django's redirect to /admin/.
    urlpatterns += [path(name, frontend, {'name': name}) for name in ROOT_FILES]
