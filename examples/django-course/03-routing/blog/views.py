from django.http import Http404, HttpResponse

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
