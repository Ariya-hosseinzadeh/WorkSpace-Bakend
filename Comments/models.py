from django.db import models

from Task.models import Task
from User.models import UserCustom


# Create your models here.
class Comment(models.Model):
    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name="comments")
    author = models.ForeignKey(UserCustom, on_delete=models.CASCADE)
    text = models.TextField()
    create_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"{self.author.username}: {self.text[:30]}"