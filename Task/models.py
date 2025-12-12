from django.db import models
from Project.models import Project
from User.models import UserCustom
from django.core.validators import MinValueValidator, MaxValueValidator

# Create your models here.
class Task(models.Model):
    STATUS_CHOICES = [
    ("todo", "To Do"),
        ("in_progress", "In Progress"),
        ("done", "Done"),
    ]
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    status=models.CharField(max_length=20,choices=STATUS_CHOICES,)
    priority = models.IntegerField(
        default=1,
    validators=[MinValueValidator(1), MaxValueValidator(10)])
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name="tasks")
    assignee = models.ManyToManyField(UserCustom, related_name="assigned_tasks", blank=True)
    create_at=models.DateTimeField(auto_now_add=True)
    update_at=models.DateTimeField(auto_now=True)
    def __str__(self):
        return self.title
