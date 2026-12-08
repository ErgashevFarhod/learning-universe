import hashlib
import secrets
from datetime import timedelta
from django.contrib.auth import login, logout
from django.contrib.auth.forms import UserCreationForm, SetPasswordForm
from django.contrib.auth.models import User
from django.db import transaction, IntegrityError
from django.http import JsonResponse
from django.utils import timezone
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_POST
from .models import AccessLink, AccessRequest
from .views import payload, throttled, session_data


def digest(value): return hashlib.sha256(value.encode()).hexdigest()


def prepare_link(link,issuer):
    link.clean()
    raw=secrets.token_urlsafe(32)
    link.token_hash=digest(raw)
    link.created_by=issuer
    link.expires_at=timezone.now()+timedelta(hours=1 if link.kind=='reset' else 168)
    if link.kind=='reset': link.password_version=digest(link.target.password)
    return raw


def available(data):
    token=data.get('token','')
    if len(token)!=43 or data.get('kind') not in ('invite','reset'): return AccessLink.objects.none()
    return AccessLink.objects.filter(token_hash=digest(token),kind=data['kind'],used_at__isnull=True,revoked=False,expires_at__gt=timezone.now())


def usable_target(link):
    return link.kind=='invite' or (link.target and link.target.is_active and not link.target.is_staff and not link.target.is_superuser and digest(link.target.password)==link.password_version)


def invalid(): return JsonResponse({'error':'link_invalid'},status=400)


@never_cache
@require_POST
def inspect_link(request):
    if throttled(request,'link-inspect'): return JsonResponse({'error':'rate_limited'},status=429)
    data=payload(request)
    link=available(data).select_related('target').first() if data else None
    if not link or not usable_target(link): return invalid()
    return JsonResponse({'kind':link.kind})


@never_cache
@require_POST
def redeem(request):
    if throttled(request,'link-redeem'): return JsonResponse({'error':'rate_limited'},status=429)
    data=payload(request)
    if not data: return invalid()
    try:
        with transaction.atomic():
            link=available(data).select_related('target').first()
            if not link or not usable_target(link): return invalid()
            values={'password1':data.get('password',''),'password2':data.get('confirmation','')}
            if link.kind=='invite':
                form=UserCreationForm({**values,'username':data.get('username','')})
            else: form=SetPasswordForm(link.target,{'new_password1':values['password1'],'new_password2':values['password2']})
            if not form.is_valid(): return JsonResponse({'error':'validation'},status=400)
            # Conditional write makes consumption single-use even without SELECT FOR UPDATE (SQLite).
            if available(data).filter(pk=link.pk).update(used_at=timezone.now())!=1: return invalid()
            if link.kind=='invite':
                user=form.save()
                AccessRequest.objects.create(user=user,status='approved',reviewed_by=link.created_by,reviewed_at=timezone.now())
            else:
                user=link.target
                old_password=user.password
                user=form.save(commit=False)
                # A parallel reset/password change invalidates this link, too.
                if User.objects.filter(pk=user.pk,password=old_password,is_active=True,is_staff=False,is_superuser=False).update(password=user.password)!=1:
                    raise IntegrityError('Password changed concurrently')
                AccessLink.objects.filter(target=user,kind='reset',used_at__isnull=True).update(revoked=True)
            AccessLink.objects.filter(pk=link.pk).update(used_by=user)
    except IntegrityError:
        return JsonResponse({'error':'validation'},status=400)
    if link.kind=='invite':
        login(request,user,backend='django.contrib.auth.backends.ModelBackend')
        return JsonResponse(session_data(request),status=201)
    # Password hash change invalidates every previous Django session for this user.
    logout(request)
    return JsonResponse({'reset':True,**session_data(request)})
