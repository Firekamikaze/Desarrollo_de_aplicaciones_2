from django.apps import AppConfig

class GamesConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.games'
    verbose_name = 'Catalogo de Juegos'
    
    def ready(self):
        # Al iniciar runserver, borrar TODAS las sesiones para forzar logout
        import os
        if os.environ.get('RUN_MAIN') != 'true':
            return  # Evita que se ejecute dos veces por el autoreload

        from django.contrib.sessions.models import Session
        try:
            count, _ = Session.objects.all().delete()
            if count:
                print(f"\n[DEV] {count} sesión(es) eliminada(s). Todos los usuarios han sido deslogueados.\n")
        except Exception:
            pass