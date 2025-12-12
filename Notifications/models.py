from django.db import models

from User.models import UserCustom


# Create your models here.
class Notifications(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    receiver = models.ForeignKey(UserCustom,on_delete=models.CASCADE,null=False,blank=False,related_name='me_notifications')
    sender=models.ForeignKey(UserCustom,on_delete=models.CASCADE,null=False,blank=False,related_name='my_notifications')