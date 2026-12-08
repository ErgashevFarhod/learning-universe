from django.http import HttpResponse


def index(request):
    return HttpResponse("<h1>Learning Blog</h1><p>Hello, Django!</p>")
