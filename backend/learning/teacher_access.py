from django.contrib.auth import get_user_model
from .models import AccessRequest


def may_read_teacher_solutions(user):
    """Re-read roles/permissions each request; never trust a cached session role."""
    if not user.is_authenticated:
        return False
    current = get_user_model().objects.filter(pk=user.pk, is_active=True).first()
    return bool(current and (current.is_superuser or (
        current.is_staff and current.has_perm('learning.view_teachertasksolution')
        and AccessRequest.objects.filter(user=current,status='approved').exists())))
