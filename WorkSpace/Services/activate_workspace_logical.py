from Notifications.models import *


def activate_workspace_logical(workspace):

    for project in workspace.projects.all():
        if not project.is_active:
            project.is_active = True
            project.save(update_fields=["is_active"])




