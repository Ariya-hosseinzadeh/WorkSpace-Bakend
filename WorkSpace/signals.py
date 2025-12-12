from django.db.models.signals import post_save, pre_save
from django.dispatch import receiver
from .models import WorkSpace,Membership
@receiver(post_save, sender=WorkSpace,dispatch_uid='create_workspace')
def create_workspace(sender, instance, created, **kwargs):
    if created:
        user = instance.owner
        membership=Membership.objects.create(
            workspace=instance,
            user=user,role='owner',
            status='active'
        )





from WorkSpace.handlers.handler_change_activate_workspace import handler_change_activate_workspace
from WorkSpace.models import WorkSpace


@receiver(pre_save,sender=WorkSpace,dispatch_uid="change_activate_workspace")
def detect_active_change(sender,instance,**kwargs):
    if instance.pk:
        ws = WorkSpace.objects.get(pk=instance.id)
        instance.is_change=ws.is_active !=instance.is_active

@receiver(post_save,sender=WorkSpace,dispatch_uid="change_activate_workspace")
def handle_active_change(sender,instance,created,**kwargs):
    if not created and instance.is_change:
        handler_change_activate_workspace(instance)

