from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models

class AccessRequest(models.Model):
    class Status(models.TextChoices):
        PENDING='pending','Ожидает / Kutilmoqda'
        APPROVED='approved','Одобрен / Tasdiqlangan'
        REJECTED='rejected','Отклонён / Rad etilgan'
        REVOKED='revoked','Отозван / Bekor qilingan'
    user=models.OneToOneField(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    status=models.CharField(max_length=12,choices=Status.choices,default=Status.PENDING)
    created_at=models.DateTimeField(auto_now_add=True)
    reviewed_at=models.DateTimeField(null=True,blank=True)
    reviewed_by=models.ForeignKey(settings.AUTH_USER_MODEL,null=True,blank=True,on_delete=models.SET_NULL,related_name='access_reviews')
    def __str__(self): return f'{self.user}: {self.status}'

class Subject(models.Model):
    slug=models.SlugField(unique=True)
    title_ru=models.CharField(max_length=120)
    title_uz=models.CharField(max_length=120)
    position=models.PositiveSmallIntegerField(unique=True)
    class Meta: ordering=['position']
    def __str__(self): return self.title_ru

class Course(models.Model):
    slug=models.SlugField(unique=True)
    title_ru=models.CharField(max_length=200)
    title_uz=models.CharField(max_length=200)
    def __str__(self): return self.title_ru

class CurriculumUnit(models.Model):
    course=models.ForeignKey(Course,on_delete=models.PROTECT)
    subject=models.ForeignKey(Subject,on_delete=models.PROTECT)
    position=models.PositiveSmallIntegerField()
    title_ru=models.CharField(max_length=200)
    title_uz=models.CharField(max_length=200)
    class Meta:
        ordering=['position']
        constraints=[models.UniqueConstraint(fields=['course','position'],name='unique_course_unit_position')]
    def __str__(self): return self.title_ru

class Content(models.Model):
    """Stable shared identity for lessons, reference entries and exercises."""
    class Kind(models.TextChoices):
        LESSON='lesson','Урок / Dars'
        REFERENCE='reference','Справочник / Qoʻllanma'
        EXERCISE='exercise','Задача / Masala'
    slug=models.SlugField(unique=True)
    subject=models.ForeignKey(Subject,on_delete=models.PROTECT)
    unit=models.ForeignKey(CurriculumUnit,on_delete=models.PROTECT,null=True,blank=True)
    kind=models.CharField(max_length=12,choices=Kind.choices)
    position=models.PositiveSmallIntegerField(default=0)
    published=models.BooleanField(default=False)
    is_example=models.BooleanField(default=False)
    related=models.ManyToManyField('self',blank=True)
    updated_at=models.DateTimeField(auto_now=True)
    class Meta: ordering=['position','id']
    def __str__(self): return self.slug

class ContentTranslation(models.Model):
    content=models.ForeignKey(Content,on_delete=models.CASCADE,related_name='translations')
    language=models.CharField(max_length=2,choices=settings.LANGUAGES)
    title=models.CharField(max_length=200)
    summary=models.TextField(blank=True)
    prerequisites=models.TextField(blank=True)
    objectives=models.TextField(blank=True)
    class Meta: constraints=[models.UniqueConstraint(fields=['content','language'],name='unique_content_language')]

class LessonBlock(models.Model):
    content=models.ForeignKey(Content,on_delete=models.CASCADE,related_name='blocks')
    key=models.SlugField()
    kind=models.CharField(max_length=20,choices=[(x,x) for x in ['theory','code','visualization','practice','goal','architecture','files','implementation','explanation','execution','result','project']])
    position=models.PositiveSmallIntegerField()
    code=models.TextField(blank=True)
    config=models.JSONField(default=dict,blank=True,help_text='Visualization data: {"items": ["Ali", "Malika", "Aziz", "Lola"]}')
    correct_answer=models.CharField(max_length=80,blank=True,help_text='Server-only integer answer for practice; never included in content API.')
    visualization=models.CharField(max_length=80,blank=True,help_text='Allowlisted React component ID; never executable code.')
    class Meta:
        ordering=['position']
        constraints=[models.UniqueConstraint(fields=['content','key'],name='unique_block_key'),models.UniqueConstraint(fields=['content','position'],name='unique_block_position')]
    def clean(self):
        if self.visualization and self.visualization not in ['list-index','html-tree','css-lab','oop-state']:
            raise ValidationError({'visualization':'Unknown visualization ID'})
        if self.visualization == 'list-index':
            items=self.config.get('items') if isinstance(self.config,dict) else None
            if not isinstance(items,list) or not 1 <= len(items) <= 8 or any(not isinstance(x,str) or len(x)>30 for x in items):
                raise ValidationError({'config':'Provide 1–8 string items, at most 30 characters each.'})
        if self.content_id and self.content.subject.slug in ('html','css','bulma'):
            from .web_content import validate_config
            validate_config(self.config)
        if self.visualization == 'oop-state' and (not self.content_id or self.content.subject.slug != 'oop' or not isinstance(self.config,dict) or 'steps' not in self.config):
            raise ValidationError({'visualization':'OOP traces require an OOP lesson and steps.'})
        if self.content_id and self.content.subject.slug == 'oop':
            from .oop_content import validate_config
            validate_config(self.config)
        if self.content_id and self.content.subject.slug == 'python':
            from .python_content import validate_config
            validate_config(self.config)
        if self.content_id and self.content.subject.slug == 'django':
            from .django_content import validate_config
            validate_config(self.config, self.content.kind)
        if self.kind == 'practice':
            try: int(self.correct_answer)
            except (ValueError,TypeError): raise ValidationError({'correct_answer':'Provide an integer answer.'})

class BlockTranslation(models.Model):
    block=models.ForeignKey(LessonBlock,on_delete=models.CASCADE,related_name='translations')
    language=models.CharField(max_length=2,choices=settings.LANGUAGES)
    hint=models.TextField(blank=True)
    text=models.TextField(help_text='Plain text. HTML execution is not supported.')
    class Meta: constraints=[models.UniqueConstraint(fields=['block','language'],name='unique_block_language')]

class AuthThrottle(models.Model):
    key=models.CharField(max_length=64,unique=True)
    window=models.BigIntegerField()
    count=models.PositiveIntegerField(default=0)

class GoogleIdentity(models.Model):
    user=models.OneToOneField(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    subject=models.CharField(max_length=255,unique=True)

class AccessLink(models.Model):
    kind=models.CharField('Тип / Turi',max_length=10,choices=[('invite','Приглашение / Taklif'),('reset','Сброс пароля / Parolni tiklash')])
    label=models.CharField('Для кого / Kim uchun',max_length=120)
    target=models.ForeignKey(settings.AUTH_USER_MODEL,null=True,blank=True,on_delete=models.CASCADE,related_name='reset_links',verbose_name='Ученик для сброса / Oʻquvchi')
    token_hash=models.CharField(max_length=64,unique=True,editable=False)
    password_version=models.CharField(max_length=64,blank=True,editable=False)
    created_by=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.PROTECT,related_name='issued_links',editable=False)
    created_at=models.DateTimeField(auto_now_add=True)
    expires_at=models.DateTimeField(editable=False)
    used_at=models.DateTimeField(null=True,blank=True,editable=False)
    used_by=models.ForeignKey(settings.AUTH_USER_MODEL,null=True,blank=True,on_delete=models.SET_NULL,related_name='redeemed_links',editable=False)
    revoked=models.BooleanField('Отозвать / Bekor qilish',default=False)
    class Meta:
        verbose_name='Приглашение / сброс пароля — Taklif / parol'
        verbose_name_plural='Приглашения и сброс пароля / Takliflar va parol'
    def clean(self):
        if self.kind=='reset' and (not self.target_id or not self.target.is_active or self.target.is_staff or self.target.is_superuser):
            raise ValidationError({'target':'Выберите активного ученика / Faol oʻquvchini tanlang.'})
        if self.kind=='invite' and self.target_id:
            raise ValidationError({'target':'Для приглашения оставьте пустым / Taklif uchun boʻsh qoldiring.'})
    def __str__(self): return f'{self.kind}: {self.label}'

class TeacherTaskSolution(models.Model):
    """Separate table: never serialized by the learner content endpoint."""
    content=models.ForeignKey(Content,on_delete=models.CASCADE,related_name='teacher_solutions')
    task_key=models.SlugField()
    code=models.TextField()
    files=models.JSONField(default=list,blank=True)
    class Meta:
        constraints=[models.UniqueConstraint(fields=['content','task_key'],name='unique_teacher_task_solution')]
    def clean(self):
        subject = self.content.subject.slug if self.content_id else None
        if self.content_id and (subject not in {"python", "django", "bulma", "oop"} or self.content.kind != "exercise"):
            raise ValidationError("Teacher solutions belong to supported exercise collections.")
        if subject == "bulma":
            if not isinstance(self.files, list) or (self.files and (
                len(self.files) != 1
                or not isinstance(self.files[0], dict)
                or set(self.files[0]) != {"name", "code"}
                or self.files[0]["name"] != "styles.css"
                or not isinstance(self.files[0]["code"], str)
                or not 0 < len(self.files[0]["code"]) <= 20000
            )):
                raise ValidationError({"files": "Use at most one styles.css file."})
        elif subject == "django":
            from .django_content import validate_solution_files
            validate_solution_files(self.files)
        else:
            from .python_content import validate_files
            validate_files(self.files)
    def __str__(self):return f'{self.content.slug}: {self.task_key}'
