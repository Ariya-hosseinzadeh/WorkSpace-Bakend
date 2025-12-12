from django.db.models import Q
from rest_framework.exceptions import ValidationError
from User.models import UserCustom
from django.db import models
from django.core.exceptions import ValidationError
# Create your models here.


class WorkSpace(models.Model):
    name = models.CharField(max_length=255)
    owner = models.ForeignKey(UserCustom, on_delete=models.CASCADE,related_name="owned_workspaces")
    create_at =models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    def delete(self, *args, **kwargs):
        # فقط owner اجازه حذف دارد
        user = kwargs.get("user")
        if user != self.owner:
            raise ValidationError("Only owner can delete this workspace.")
        return super().delete(*args, **kwargs)

    def clean(self):
        if self.pk:
            old = WorkSpace.objects.get(pk=self.pk)
            if old.owner != self.owner and old.is_active != self.is_active:
                raise ValidationError({
                    'owner': 'Cannot change the data of the workspace after creation.'
                })
            if old.name!=self.name and old.owner != self.owner:
                raise ValidationError({
                    'owner': 'Cannot change the name of the workspace after creation.'
                })
        super().clean()
    def save(self, *args, **kwargs):
        owner = kwargs.get("owner")
        if owner:
            self.owner=owner

        self.full_clean()
        super().save(*args, **kwargs)
    def __str__(self):
        return self.name

class Membership(models.Model):
    ROLE_CHOICES = (
        ("admin", "Admin"),
        ("member", "Member"),
        ("owner", "Owner"),
    )
    STATUS_CHOICES = (
        ("active", "Active"),
        ("inactive", "Inactive"),
        ('invited','Invited')

    )
    user = models.ForeignKey(UserCustom, on_delete=models.CASCADE ,related_name="workspace")
    workspace = models.ForeignKey(WorkSpace, on_delete=models.CASCADE, related_name="memberships")
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default="member")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="invited")
    joined_at = models.DateTimeField(auto_now_add=True)



    class Meta:
        unique_together = ("user", "workspace")
        constraints = [
            models.UniqueConstraint(
                fields=['workspace'],
                condition=Q(role='owner'),
                name='unique_workspace_owner'
            )
        ]
    def __str__(self):
        return f"{self.user.username} in {self.workspace.name}({self.role})"
    # def delete(self,*args,**kwargs):
    #     if self.role=="owner":
    #         raise ValidationError("Owner can not be deleted")
    #     return super().delete(*args,**kwargs)

    def clean(self):
        if self.pk:
            old = Membership.objects.get(pk=self.pk)
            if old.role=='owner' and self.role != 'owner':
                raise ValidationError({
                    'role': 'Cannot change the owner of the workspace after creation.'
                })
        super().clean()

    def save(self, *args, **kwargs):
        if kwargs.pop('validate', True):
            self.full_clean()
        super().save(*args, **kwargs)
