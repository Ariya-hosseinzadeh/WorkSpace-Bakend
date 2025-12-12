from WorkSpace.Services.activate_workspace_logical import activate_workspace_logical
from WorkSpace.Services.deactivate_workspace_logical import deactivate_workspace_logical
from WorkSpace.Services.notify_members_workspace_activated import notify_members_workspace_activated
from WorkSpace.Services.notify_members_workspace_deactivated import notify_members_workspace_deactivated
from WorkSpace.models import WorkSpace


def handler_change_activate_workspace(workspace):
    if workspace.is_active==False:

        deactivate_workspace_logical(workspace)
        notify_members_workspace_deactivated(workspace)
    if workspace.is_active==True:

        activate_workspace_logical(workspace)
        notify_members_workspace_activated(workspace)