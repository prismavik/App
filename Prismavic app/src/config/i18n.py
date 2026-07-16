import json
import os

class TranslationManager:
    def __init__(self, default_lang="es"):
        self.current_lang = default_lang
        self.translations = {}
        self.load_translations(default_lang)

    def load_translations(self, lang):
        self.current_lang = lang
        base_path = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
        file_path = os.path.join(base_path, "locales", f"{lang}.json")
        
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                self.translations = json.load(f)
        except Exception as e:
            print(f"Error cargando idioma {lang}: {e}")
            self.translations = {}

    def get(self, key):
        return self.translations.get(key, key)

i18n = TranslationManager("es")