"""Google authorization-code login. Credentials and tokens stay on the server."""
import base64
import hashlib
import secrets
import time
from urllib.parse import urlencode
import requests
from google.auth.exceptions import GoogleAuthError
from google.auth.transport.requests import Request as GoogleRequest
from google.oauth2.id_token import verify_oauth2_token
from django.conf import settings
from django.contrib.auth import login
from django.contrib.auth.models import User
from django.db import transaction
from django.http import JsonResponse, HttpResponseRedirect
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_GET, require_POST
from .models import GoogleIdentity, AccessRequest
from .views import throttled


def enabled():
    return bool(settings.GOOGLE_CLIENT_ID and settings.GOOGLE_CLIENT_SECRET and settings.GOOGLE_REDIRECT_URI)


@never_cache
@require_POST
def start(request):
    if not enabled():
        return JsonResponse({'error':'google_unavailable'},status=503)
    if throttled(request,'google'):
        return JsonResponse({'error':'rate_limited'},status=429)
    state,nonce,verifier=(secrets.token_urlsafe(32) for _ in range(3))
    request.session['google_flow']={'state':state,'nonce':nonce,'verifier':verifier,'created':time.time()}
    challenge=base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest()).decode().rstrip('=')
    query=urlencode({'client_id':settings.GOOGLE_CLIENT_ID,'redirect_uri':settings.GOOGLE_REDIRECT_URI,
        'response_type':'code','scope':'openid email profile','state':state,'nonce':nonce,
        'code_challenge':challenge,'code_challenge_method':'S256','prompt':'select_account'})
    return JsonResponse({'url':'https://accounts.google.com/o/oauth2/v2/auth?'+query})


def verified_claims(code,flow):
    response=requests.post('https://oauth2.googleapis.com/token',data={
        'code':code,'client_id':settings.GOOGLE_CLIENT_ID,'client_secret':settings.GOOGLE_CLIENT_SECRET,
        'redirect_uri':settings.GOOGLE_REDIRECT_URI,'grant_type':'authorization_code','code_verifier':flow['verifier']},timeout=10)
    response.raise_for_status()
    # Official library validates signature, issuer, audience and expiry.
    claims=verify_oauth2_token(response.json()['id_token'],GoogleRequest(),settings.GOOGLE_CLIENT_ID)
    if (claims.get('nonce')!=flow['nonce'] or claims.get('email_verified') is not True
        or not isinstance(claims.get('sub'),str) or not claims['sub'] or len(claims['sub'])>255
        or not isinstance(claims.get('email'),str) or len(claims['email'])>254):
        raise ValueError('Invalid Google identity')
    return claims


@never_cache
@require_GET
def callback(request):
    flow=request.session.pop('google_flow',None)
    def failed():
        return HttpResponseRedirect(settings.FRONTEND_ORIGIN+'/?auth_error=google')
    if not enabled() or not flow or time.time()-flow['created']>600:
        return failed()
    if not secrets.compare_digest(request.GET.get('state',''),flow['state']) or not request.GET.get('code'):
        return failed()
    try:
        claims=verified_claims(request.GET['code'],flow)
    except (ValueError,KeyError,requests.RequestException,GoogleAuthError):
        return failed()
    with transaction.atomic():
        identity=GoogleIdentity.objects.select_related('user').filter(subject=claims['sub']).first()
        if identity:
            user=identity.user
        else:
            # Never link to a password/admin account based only on matching email.
            user=User.objects.create_user(username='g_'+secrets.token_hex(16),email=claims['email'],password=None,
                first_name=str(claims.get('given_name',''))[:150])
            GoogleIdentity.objects.create(user=user,subject=claims['sub'])
            AccessRequest.objects.create(user=user)
        if not user.is_active:
            return failed()
    login(request,user,backend='django.contrib.auth.backends.ModelBackend')
    return HttpResponseRedirect(settings.FRONTEND_ORIGIN+'/?auth=google')
