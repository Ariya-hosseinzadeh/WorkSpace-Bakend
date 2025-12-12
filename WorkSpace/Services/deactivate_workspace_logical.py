from Notifications.models import Notifications


def deactivate_workspace_logical(workspace):
    for project in workspace.projects.all():
        if project.is_active:
            project.is_active = False
            project.save(update_fields=["is_active"])


