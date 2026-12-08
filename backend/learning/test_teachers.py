from io import StringIO

from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.test import TestCase

from .models import AccessRequest
from .teacher_access import may_read_teacher_solutions


class TeacherRoleTests(TestCase):
    def test_make_teacher_gives_and_removes_the_role(self):
        user = get_user_model().objects.create_user('teacher1', password='unused-test-value')
        AccessRequest.objects.create(user=user, status='approved')
        self.assertFalse(may_read_teacher_solutions(user))
        call_command('make_teacher', 'teacher1', stdout=StringIO())
        user = get_user_model().objects.get(pk=user.pk)
        self.assertTrue(user.is_staff)
        self.assertTrue(may_read_teacher_solutions(user))
        call_command('make_teacher', 'teacher1', '--remove', stdout=StringIO())
        self.assertFalse(may_read_teacher_solutions(get_user_model().objects.get(pk=user.pk)))

    def test_make_teacher_approves_access_of_a_user_created_in_admin(self):
        get_user_model().objects.create_user('teacher2', password='unused-test-value')
        call_command('make_teacher', 'teacher2', stdout=StringIO())
        user = get_user_model().objects.get(username='teacher2')
        self.assertEqual(AccessRequest.objects.get(user=user).status, 'approved')
        self.assertTrue(may_read_teacher_solutions(user))
