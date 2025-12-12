from Notifications.models import Notifications


def notify_members_workspace_deactivated(workspace):
    for member in workspace.memberships.all():
        if member.role=='owner':
            owner=member.user
        if member.status=='active' and member.role != 'admin':
            receiver=member.user
            sender=owner
            title='Dective Workspace'
            message = (f'Your workspace by name{workspace.name} has been deactivated!'
                       f'now you not available your project of this workspace.'
                       f'from:{sender.username} to {receiver.username}')
            notif=Notifications.objects.create(title=title,description=message,sender=sender,receiver=receiver)
            notif.save()