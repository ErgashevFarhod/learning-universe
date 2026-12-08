import hashlib,json,time,re
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.core.validators import validate_email
from django.db import transaction
from django.views.decorators.cache import never_cache
from django.http import FileResponse, JsonResponse
from django.middleware.csrf import get_token
from django.views.decorators.http import require_GET,require_POST
from .models import AccessRequest,AuthThrottle,Content
from .web_content import public_config
from .content.web.html_practice import PRACTICE

from .content.web_intro import SLUG as PUBLIC_INTRO_SLUG

def public_intro(slug):
    return slug == PUBLIC_INTRO_SLUG and Content.objects.filter(slug=slug,subject__slug='html',kind='lesson',published=True).exists()

def status(user):
    if not user.is_authenticated: return 'guest'
    if user.is_superuser: return 'approved'
    return AccessRequest.objects.filter(user=user).values_list('status',flat=True).first() or 'pending'

def session_data(request):
    return {'username':request.user.username if request.user.is_authenticated else None,'status':status(request.user),'csrfToken':get_token(request)}

@require_GET
def session(request): return JsonResponse(session_data(request))

def payload(request):
    try:
        data=json.loads(request.body)
        if not isinstance(data,dict) or any(not isinstance(v,str) for v in data.values()): return None
        return data
    except (ValueError,UnicodeError): return None

def throttled(request,operation):
    # Database-backed, shared between workers. Ignore untrusted forwarded IP headers.
    key=hashlib.sha256(f'{operation}:{request.META.get("REMOTE_ADDR", "")}'.encode()).hexdigest()
    window=int(time.time()//600)
    with transaction.atomic():
        record,_=AuthThrottle.objects.get_or_create(key=key,defaults={'window':window})
        record=AuthThrottle.objects.select_for_update().get(pk=record.pk)
        if record.window!=window: record.window=window;record.count=0
        record.count+=1;record.save(update_fields=['window','count'])
        return record.count>20

@require_POST
def register(request):
    return JsonResponse({'error':'invitation_required'},status=403)

@require_POST
def sign_in(request):
    if throttled(request,'login'): return JsonResponse({'error':'rate_limited'},status=429)
    data=payload(request)
    if not data: return JsonResponse({'error':'validation'},status=400)
    user=authenticate(request,username=data.get('username',''),password=data.get('password',''))
    if not user: return JsonResponse({'error':'invalid'},status=400)
    login(request,user)
    return JsonResponse(session_data(request))

@require_POST
def sign_out(request):
    logout(request)
    return JsonResponse(session_data(request))

@never_cache
@require_GET
def content(request):
    approved=status(request.user)=='approved'
    if not approved and not (request.GET.get('subject')=='html' and request.GET.get('kind')=='lesson' and public_intro(PUBLIC_INTRO_SLUG)):
        return JsonResponse({'error':'access_required'},status=403)
    language=request.GET.get('lang','ru')
    if language not in ['ru','uz']: return JsonResponse({'error':'validation'},status=400)
    items=Content.objects.filter(published=True,subject__slug=request.GET.get('subject'),kind=request.GET.get('kind')).prefetch_related('translations')
    if request.GET.get('subject') == 'html' and request.GET.get('kind') == 'exercise':
        practice_slugs = [slug for slug, _ in PRACTICE]
        items = items.exclude(slug__in=[*practice_slugs, 'html-task-navigation'])
    if request.GET.get('subject') == 'css' and request.GET.get('kind') == 'exercise':
        items = items.exclude(slug__startswith='css-practice-')
    if request.GET.get('subject') == 'django' and request.GET.get('kind') == 'exercise':
        items = items.exclude(slug__startswith='django-practice-')
    if request.GET.get('subject') == 'oop' and request.GET.get('kind') == 'exercise':
        items = items.exclude(slug__startswith='oop-practice-')
    if request.GET.get('subject') == 'bulma' and request.GET.get('kind') == 'exercise':
        items = items.exclude(slug__startswith='bulma-practice-')
    if not approved:
        items=items.filter(slug=PUBLIC_INTRO_SLUG)
        if not readable_content(PUBLIC_INTRO_SLUG,language): return JsonResponse({'items':[]})
    # No fallback to a different language; incomplete translations are not exposed.
    return JsonResponse({'items':[{'slug':item.slug,'title':translation.title} for item in items for translation in item.translations.all() if translation.language==language]})

@require_GET
def health(request): return JsonResponse({'status':'ok'})


def readable_content(slug,language,preview=False):
    """Fail closed if an editor removes a translation from published material."""
    query=Content.objects.filter(slug=slug)
    if not preview: query=query.filter(published=True)
    item=query.select_related('subject').prefetch_related('translations','blocks__translations').first()
    if not item: return None
    translations={t.language:t for t in item.translations.all()}
    if not all(lang in translations and translations[lang].title.strip() for lang in ('ru','uz')): return None
    blocks=[]
    for block in item.blocks.all():
        localized={t.language:t for t in block.translations.all()}
        if not all(lang in localized and localized[lang].text.strip() for lang in ('ru','uz')): return None
        try: block.full_clean()
        except ValidationError: return None
        blocks.append((block,localized[language]))
    if not blocks: return None
    return item,translations[language],blocks


@never_cache
@require_GET
def content_detail(request,slug):
    if status(request.user)!='approved' and not (request.GET.get('preview')!='1' and public_intro(slug)):
        return JsonResponse({'error':'access_required'},status=403)
    language=request.GET.get('lang','ru')
    if language not in ('ru','uz'): return JsonResponse({'error':'validation'},status=400)
    preview=request.GET.get('preview')=='1'
    if preview and not (request.user.is_staff and request.user.has_perm('learning.change_content')):
        return JsonResponse({'error':'access_required'},status=403)
    result=readable_content(slug,language,preview)
    if not result: return JsonResponse({'error':'not_found'},status=404)
    item,translation,blocks=result
    related=[]
    if item.kind in ('reference','exercise'):
        for linked in item.related.filter(kind='lesson',published=True):
            readable=readable_content(linked.slug,language)
            if readable:
                lesson,title,lesson_blocks=readable
                related.append({'slug':lesson.slug,'subject':lesson.subject.slug,'title':title.title,
                    'topics':{topic:b.key for b,_ in reversed(lesson_blocks) for topic in b.config.get('topics',[])}})
    return JsonResponse({'slug':item.slug,'subject':item.subject.slug,'kind':item.kind,'is_example':item.is_example,
        'can_view_teacher_answers':item.subject.slug in ('python','django','bulma','oop','html','css') and item.kind=='exercise' and may_read_teacher_solutions(request.user),
        'related':related,'title':translation.title,'summary':translation.summary,'prerequisites':translation.prerequisites,'objectives':translation.objectives,
        'blocks':[{'key':block.key,'kind':block.kind,'text':text.text,'hint':text.hint,'code':block.code,
                   'visualization':block.visualization,'config':public_config(block)}
                  for block,text in blocks]})


@never_cache
@require_GET
def django_checkpoint(request, slug):
    if status(request.user) != "approved":
        return JsonResponse({"error": "access_required"}, status=403)
    from .content.django.downloads import NUMBERS, checkpoint_archive

    number = NUMBERS.get(slug)
    result = readable_content(slug, "ru") if number else None
    if not result or result[0].subject.slug != "django" or result[0].kind != "lesson":
        return JsonResponse({"error": "not_found"}, status=404)
    return FileResponse(checkpoint_archive(number), as_attachment=True, filename=f"{slug}.zip")


@never_cache
@require_POST
def check_answer(request,slug,key):
    if status(request.user)!='approved': return JsonResponse({'error':'access_required'},status=403)
    data=payload(request)
    if not data or not re.fullmatch(r'-?\d{1,6}',data.get('answer','').strip()):
        return JsonResponse({'error':'validation'},status=400)
    language=data.get('language','ru')
    if language not in ('ru','uz'): return JsonResponse({'error':'validation'},status=400)
    preview=data.get('preview')=='1'
    if preview and not (request.user.is_staff and request.user.has_perm('learning.change_content')):
        return JsonResponse({'error':'access_required'},status=403)
    result=readable_content(slug,language,preview)
    if not result: return JsonResponse({'error':'not_found'},status=404)
    selected=next(((b,t) for b,t in result[2] if b.key==key and b.kind=='practice'),None)
    if not selected: return JsonResponse({'error':'not_found'},status=404)
    block,translation=selected
    correct=int(data['answer'])==int(block.correct_answer)
    return JsonResponse({'correct':correct,'hint':'' if correct else translation.hint})


from .teacher_access import may_read_teacher_solutions

@never_cache
@require_GET
def teacher_solution(request,slug,key):
    if status(request.user)!='approved' or not may_read_teacher_solutions(request.user):
        return JsonResponse({'error':'access_required'},status=403)
    from .models import TeacherTaskSolution
    result=readable_content(slug,'ru')
    if not result:return JsonResponse({'error':'not_found'},status=404)
    item,_,blocks=result
    if item.subject.slug not in ('python','django','bulma','oop') or item.kind!='exercise':return JsonResponse({'error':'not_found'},status=404)
    if not any(b.key==key+'-instructions' for b,_ in blocks):return JsonResponse({'error':'not_found'},status=404)
    solution=TeacherTaskSolution.objects.filter(content=item,task_key=key).first()
    if not solution:return JsonResponse({'error':'not_found'},status=404)
    solution.full_clean()
    return JsonResponse({'code':solution.code,'files':solution.files})
