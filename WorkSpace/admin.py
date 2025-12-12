from django.contrib import admin

from WorkSpace.models import *

# Register your models here.
@admin.register(WorkSpace)
class WorkSpaceAdmin(admin.ModelAdmin):
    def save_model(self, request, obj, form, change):
        obj.full_clean()
        super().save_model(request, obj, form, change)
    def has_delete_permission(self, request, obj=None):
        if request.user.is_superuser:
            return True
        if obj.owner == request.user:
            return True
        return False

admin.site.register(Membership)