from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Wallet
from User.models import UserCustom
@receiver(post_save, sender=UserCustom)
def create_Wallet(sender, instance, created, **kwargs):
    if created:
        Wallet.objects.create(user=instance)


