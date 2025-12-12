from django.contrib.auth.models import AbstractUser
from django.db import models
import os
from django.conf import settings

# Create your models here.
def user_avatar_path(instance, filename):
    return f"media/avatars/{instance.id}/{filename}"


class UserCustom(AbstractUser):
    email = models.EmailField(unique=True,db_index=True)
    is_verified = models.BooleanField(default=False)
    avatar = models.ImageField(upload_to=user_avatar_path, null=True, blank=True)
    REQUIRED_FIELDS = ['email']

    def save(self, *args, **kwargs):
        old=None
        if self.pk:
            try:
                old = UserCustom.objects.get(pk=self.pk).avatar
            except UserCustom.DoesNotExist:
                old = None

        super().save(*args, **kwargs)  # ابتدا عکس جدید ذخیره شود تا مسیر نهایی مشخص شود

        # حذف آواتار قبلی اگر مسیر جدید متفاوت باشد
        if old and old.name and self.avatar and old.path != self.avatar.path:

            if os.path.exists(old.path):
                os.remove(old.path)


    def __str__(self):
        return self.username





