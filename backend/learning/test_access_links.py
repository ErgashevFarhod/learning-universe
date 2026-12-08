import json
from datetime import timedelta
from django.test import TestCase,Client
from django.contrib.auth.models import User,Permission
from django.utils import timezone
from django.core.exceptions import ValidationError
from .models import AccessLink,AccessRequest
from .access_links import prepare_link,digest

class InvitationTests(TestCase):
    def setUp(self):
        self.teacher=User.objects.create_user('teacher',is_staff=True)
        self.student=User.objects.create_user('student',password='Old-secret-2947!')
        AccessRequest.objects.create(user=self.student,status='approved')
        self.password='Fresh-random-5948!'
    def issue(self,kind='invite',target=None):
        link=AccessLink(kind=kind,label='Test student',target=target)
        raw=prepare_link(link,self.teacher);link.save()
        return link,{'kind':kind,'token':raw}
    def post(self,path,data,client=None):
        return (client or self.client).post('/api/access-links/'+path+'/',json.dumps(data),content_type='application/json')
    def credentials(self,data,**extra):
        return {**data,'username':'new-student','password':self.password,'confirmation':self.password,**extra}
    def test_invitation_approved_once_no_privilege_or_raw_token(self):
        link,data=self.issue()
        self.assertEqual(link.token_hash,digest(data['token']))
        self.assertNotIn(data['token'],str(link.__dict__))
        self.assertEqual(self.post('inspect',data).status_code,200)
        response=self.post('redeem',self.credentials(data,is_staff='true',is_superuser='true',status='revoked'))
        self.assertEqual(response.status_code,201);self.assertEqual(response.json()['status'],'approved')
        user=User.objects.get(username='new-student')
        self.assertFalse(user.is_staff);self.assertFalse(user.is_superuser);self.assertTrue(user.check_password(self.password))
        self.assertEqual(user.email,'');self.assertEqual(user.accessrequest.reviewed_by,self.teacher)
        link.refresh_from_db();self.assertEqual(link.used_by,user)
        self.assertEqual(self.post('redeem',self.credentials(data,username='another')).status_code,400)
        self.assertEqual(self.post('inspect',data).status_code,400)
        user.accessrequest.status='revoked';user.accessrequest.save()
        self.assertEqual(self.client.get('/api/content/').status_code,403)
    def test_expired_revoked_unknown_and_wrong_kind_fail(self):
        for field,value in [('expires_at',timezone.now()-timedelta(seconds=1)),('revoked',True)]:
            link,data=self.issue();setattr(link,field,value);link.save()
            self.assertEqual(self.post('redeem',self.credentials(data)).json()['error'],'link_invalid')
        link,data=self.issue()
        self.assertEqual(self.post('redeem',self.credentials({**data,'kind':'reset'})).status_code,400)
        self.assertEqual(self.post('inspect',{'kind':'invite','token':'x'*43}).status_code,400)
        self.assertEqual(self.post('inspect',{'kind':'invite','token':''}).status_code,400)
    def test_bad_password_confirmation_or_duplicate_does_not_consume(self):
        link,data=self.issue()
        for extra in [{'password':'short','confirmation':'short'},{'confirmation':'Different-3294!'},{'username':'student'}]:
            self.assertEqual(self.post('redeem',self.credentials(data,**extra)).status_code,400)
            link.refresh_from_db();self.assertIsNone(link.used_at)
        self.assertEqual(self.post('redeem',self.credentials(data)).status_code,201)
    def test_reset_invalidates_old_sessions_and_other_links_preserves_revocation(self):
        old=Client();old.force_login(self.student)
        link,data=self.issue('reset',self.student);other,other_data=self.issue('reset',self.student)
        self.student.accessrequest.status='revoked';self.student.accessrequest.save()
        self.assertEqual(self.post('redeem',self.credentials(data)).status_code,200)
        self.student.refresh_from_db();self.assertTrue(self.student.check_password(self.password))
        self.assertFalse(self.student.check_password('Old-secret-2947!'))
        self.assertEqual(old.get('/api/session/').json()['status'],'guest')
        self.assertEqual(self.student.accessrequest.status,'revoked')
        self.assertEqual(self.post('redeem',self.credentials(data)).status_code,400)
        self.assertEqual(self.post('inspect',other_data).status_code,400)
        self.assertEqual(self.client.get('/api/session/').json()['status'],'guest')
    def test_reset_rejects_inactive_promoted_and_changed_password(self):
        for field,value in [('is_active',False),('is_staff',True),('is_superuser',True),('password','changed')]:
            self.student.refresh_from_db();link,data=self.issue('reset',self.student)
            old=getattr(self.student,field);setattr(self.student,field,value);self.student.save()
            self.assertEqual(self.post('redeem',self.credentials(data)).status_code,400)
            setattr(self.student,field,old);self.student.save()
        with self.assertRaises(ValidationError): self.issue('reset',self.teacher)
    def test_csrf_get_and_throttle(self):
        c=Client(enforce_csrf_checks=True);link,data=self.issue()
        self.assertEqual(self.post('redeem',self.credentials(data),c).status_code,403)
        self.assertEqual(self.client.get('/api/access-links/redeem/').status_code,405)
        for _ in range(20): response=self.post('inspect',data)
        self.assertEqual(response.status_code,200)
        self.assertEqual(self.post('inspect',data).status_code,429)
        csrf=c.get('/api/session/').json()['csrfToken']
        response=c.post('/api/access-links/redeem/',json.dumps(self.credentials(data)),content_type='application/json',HTTP_X_CSRFTOKEN=csrf)
        self.assertEqual(response.status_code,201)
    def test_admin_issue_permissions_and_show_once(self):
        url='/admin/learning/accesslink/add/'
        self.client.force_login(self.student)
        self.assertEqual(self.client.get(url).status_code,302)
        self.client.force_login(self.teacher)
        self.assertEqual(self.client.get(url).status_code,403)
        self.teacher.user_permissions.add(*Permission.objects.filter(content_type__app_label='learning',codename__in=['add_accesslink','view_accesslink','change_accesslink']))
        response=self.client.post(url,{'kind':'invite','label':'Ali','target':'','_save':'Save'})
        self.assertEqual(response.status_code,200)
        self.assertIn('/#/invite/',response.content.decode())
        self.assertIn('no-store',response.headers['Cache-Control'])
        link=AccessLink.objects.get(label='Ali')
        self.assertEqual(link.created_by,self.teacher)
        self.assertNotIn('/#/invite/',self.client.get(f'/admin/learning/accesslink/{link.pk}/change/').content.decode())
        response=self.client.post(url,{'kind':'reset','label':'Teacher','target':self.teacher.pk,'_save':'Save'})
        self.assertEqual(AccessLink.objects.count(),1)
