from django.db import models

from User.models import UserCustom
from WorkSpace.models import WorkSpace


# Create your models here.
class Project(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    workspace = models.ForeignKey(WorkSpace, on_delete=models.CASCADE, related_name="projects")
    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey(UserCustom, on_delete=models.SET_NULL,null=True,blank=True, related_name="prjects")
    updated_at = models.DateTimeField(auto_now=True)
    def __str__(self):
        return self.name
