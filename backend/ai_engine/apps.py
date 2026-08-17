from django.apps import AppConfig

class AiEngineConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'ai_engine'

    def ready(self):
        # Load AI models once when Django starts up
        from ai_engine.services import AiPredictionService
        try:
            AiPredictionService.load_models()
            print("[AI ENGINE] Successfully loaded trained ML models (.pkl) into memory.")
        except Exception as e:
            print(f"[AI ENGINE WARNING] Could not load ML models on startup: {e}")
