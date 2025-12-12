from django.apps import AppConfig




class BildingConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'Bilding'

    def ready(self):
        import Bilding.signals