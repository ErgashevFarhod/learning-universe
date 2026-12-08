from django.contrib import admin,messages
from django.conf import settings
from django.core.exceptions import ValidationError
from django.utils import timezone
from .models import AccessRequest,Subject,Course,CurriculumUnit,Content,ContentTranslation,LessonBlock,BlockTranslation

@admin.register(AccessRequest)
class AccessAdmin(admin.ModelAdmin):
    list_display=['user','status','created_at','reviewed_by','reviewed_at']
    list_filter=['status']
    search_fields=['user__username','user__email']
    readonly_fields=['user','created_at','reviewed_by','reviewed_at']
    def save_model(self,request,obj,form,change):
        obj.reviewed_by=request.user;obj.reviewed_at=timezone.now()
        super().save_model(request,obj,form,change)

class TranslationInline(admin.StackedInline):
    model=ContentTranslation
    extra=0
class BlockInline(admin.TabularInline):
    model=LessonBlock
    extra=0
    show_change_link=True
@admin.register(Content)
class ContentAdmin(admin.ModelAdmin):
    list_display=['slug','subject','kind','position','published']
    list_filter=['subject','kind','published']
    search_fields=['slug','translations__title']
    inlines=[TranslationInline,BlockInline]
    readonly_fields=['published']
    actions=['publish','unpublish']
    def view_on_site(self,obj):
        section={'lesson':'lessons','reference':'reference','exercise':'tasks'}[obj.kind]
        return f'{settings.FRONTEND_ORIGIN}/?preview=1#/{obj.subject.slug}/{section}/{obj.slug}'
    @admin.action(description='Опубликовать / Nashr qilish (RU + UZ)')
    def publish(self,request,queryset):
        for item in queryset:
            complete=set(item.translations.exclude(title='').values_list('language',flat=True))=={'ru','uz'}
            complete=complete and all(set(b.translations.exclude(text='').values_list('language',flat=True))=={'ru','uz'} for b in item.blocks.all())
            if not complete or not item.blocks.exists():
                self.message_user(request,f'{item.slug}: нужны блоки и оба перевода',messages.ERROR);continue
            try:
                for block in item.blocks.all(): block.full_clean()
            except ValidationError as error:
                self.message_user(request,str(error),messages.ERROR);continue
            item.published=True;item.save()
    @admin.action(description='Снять с публикации / Nashrdan olish')
    def unpublish(self,request,queryset): queryset.update(published=False)
class BlockTranslationInline(admin.StackedInline):
    model=BlockTranslation
    extra=0
@admin.register(LessonBlock)
class BlockAdmin(admin.ModelAdmin):
    list_display=['content','key','kind','position']
    inlines=[BlockTranslationInline]
admin.site.register([Subject,Course,CurriculumUnit])
admin.site.site_header='Learning Universe — Content Studio'

from django.template.response import TemplateResponse
from django.utils.cache import add_never_cache_headers
from .models import AccessLink
from .access_links import prepare_link

@admin.register(AccessLink)
class AccessLinkAdmin(admin.ModelAdmin):
    list_display=['label','kind','target','created_by','expires_at','used_at','revoked']
    list_filter=['kind','revoked']
    search_fields=['label','target__username']
    def get_fields(self,request,obj=None):
        if obj: return ['kind','label','target','created_by','created_at','expires_at','used_at','used_by','revoked']
        return ['kind','label','target']
    def get_readonly_fields(self,request,obj=None):
        return ['kind','label','target','created_by','created_at','expires_at','used_at','used_by'] if obj else []
    def formfield_for_foreignkey(self,db_field,request,**kwargs):
        if db_field.name=='target':
            from django.contrib.auth.models import User
            kwargs['queryset']=User.objects.filter(is_active=True,is_staff=False,is_superuser=False)
        return super().formfield_for_foreignkey(db_field,request,**kwargs)
    def has_delete_permission(self,request,obj=None): return False
    def save_model(self,request,obj,form,change):
        if not change:
            request.issued_access_token=prepare_link(obj,request.user)
        super().save_model(request,obj,form,change)
    def response_add(self,request,obj,post_url_continue=None):
        # Without FRONTEND_ORIGIN (single-host deploy) the link uses the address the admin is opened on.
        origin=settings.FRONTEND_ORIGIN or request.build_absolute_uri('/').rstrip('/')
        url=f'{origin}/#/{obj.kind}/{request.issued_access_token}'
        response=TemplateResponse(request,'admin/learning/access_link_created.html',{
            **self.admin_site.each_context(request),'title':'Ссылка создана / Havola yaratildi','link_url':url,'expires':obj.expires_at})
        add_never_cache_headers(response)
        response['Referrer-Policy']='no-referrer'
        return response

from .models import TeacherTaskSolution
from .teacher_access import may_read_teacher_solutions
@admin.register(TeacherTaskSolution)
class TeacherTaskSolutionAdmin(admin.ModelAdmin):
    list_display=('content','task_key')
    def has_module_permission(self,request):return may_read_teacher_solutions(request.user)
    def has_view_permission(self,request,obj=None):return self.has_module_permission(request)
    def has_add_permission(self,request):return request.user.is_active and request.user.is_superuser
    def has_change_permission(self,request,obj=None):return request.user.is_active and request.user.is_superuser
    def has_delete_permission(self,request,obj=None):return request.user.is_active and request.user.is_superuser
