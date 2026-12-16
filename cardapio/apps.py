from django.apps import AppConfig
# outro comentaruio
#cometário
class CardapioConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "cardapio"

    def ready(self):
        from . import signals  # noqa: F401  (liga a limpeza das imagens trocadas)
