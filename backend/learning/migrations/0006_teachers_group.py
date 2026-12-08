"""Group «Учителя»: may read teacher solutions and export homework (owner, 2026-11-25).

A teacher = active staff user in this group with approved access (see teacher_access.py).
"""
from django.db import migrations

GROUP = 'Учителя'


def create(apps, schema_editor):
    from django.contrib.auth.management import create_permissions
    for config in apps.get_app_configs():
        config.models_module = True
        create_permissions(config, apps=apps, verbosity=0)
        config.models_module = None
    Group = apps.get_model('auth', 'Group')
    Permission = apps.get_model('auth', 'Permission')
    group, _ = Group.objects.get_or_create(name=GROUP)
    group.permissions.add(Permission.objects.get(content_type__app_label='learning', codename='view_teachertasksolution'))


def remove(apps, schema_editor):
    apps.get_model('auth', 'Group').objects.filter(name=GROUP).delete()


class Migration(migrations.Migration):
    dependencies = [('learning', '0005_teacher_task_solution'), ('auth', '0012_alter_user_first_name_max_length')]
    operations = [migrations.RunPython(create, remove)]
