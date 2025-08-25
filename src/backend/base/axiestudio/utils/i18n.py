"""
Simple i18n implementation for Axie Studio backend
Supports English (primary) and Swedish (secondary) languages
"""

import json
import os
from pathlib import Path
from typing import Dict, Any, Optional

class BackendI18n:
    def __init__(self, default_language: str = "en"):
        self.default_language = default_language
        self.current_language = default_language
        self.translations = {}
        self._load_translations()
    
    def _load_translations(self):
        """Load translation files from the locales directory"""
        base_path = Path(__file__).parent.parent / "locales"
        
        for lang in ["en", "sv"]:
            translation_file = base_path / lang / "translation.json"
            if translation_file.exists():
                try:
                    with open(translation_file, 'r', encoding='utf-8') as f:
                        self.translations[lang] = json.load(f)
                except Exception as e:
                    print(f"Warning: Could not load translations for {lang}: {e}")
                    self.translations[lang] = {}
            else:
                self.translations[lang] = {}
    
    def set_language(self, language: str):
        """Set the current language"""
        if language in self.translations:
            self.current_language = language
    
    def get_language(self) -> str:
        """Get the current language"""
        return self.current_language
    
    def t(self, key: str, language: Optional[str] = None) -> str:
        """
        Get translation for a key
        Args:
            key: Translation key (e.g., "auth.welcome")
            language: Optional language override
        Returns:
            Translated string or the key if translation not found
        """
        lang = language or self.current_language
        
        # Get translation for the specified language
        translation = self.translations.get(lang, {})
        
        # Navigate through nested keys
        keys = key.split('.')
        value = translation
        
        for k in keys:
            if isinstance(value, dict) and k in value:
                value = value[k]
            else:
                # Fallback to default language
                if lang != self.default_language:
                    return self.t(key, self.default_language)
                # Return key if no translation found
                return key
        
        return str(value) if value is not None else key
    
    def get_available_languages(self) -> list:
        """Get list of available languages"""
        return list(self.translations.keys())

# Global instance
i18n = BackendI18n()

def t(key: str, language: Optional[str] = None) -> str:
    """Convenience function to get translation"""
    return i18n.t(key, language)

def set_language(language: str):
    """Convenience function to set language"""
    i18n.set_language(language)

def get_language() -> str:
    """Convenience function to get current language"""
    return i18n.get_language()
