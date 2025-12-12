from django.apps import AppConfig


class WorkspaceConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'WorkSpace'
    def ready(self):
        import WorkSpace.signals
