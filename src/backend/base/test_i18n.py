#!/usr/bin/env python3
"""
Test script for Axie Studio i18n functionality
Demonstrates English and Swedish translations for both frontend and backend
"""

import sys
import os
from pathlib import Path

# Add the axiestudio package to the path
sys.path.insert(0, str(Path(__file__).parent / "axiestudio"))

from utils.i18n import t, set_language, get_language

def test_backend_i18n():
    """Test the backend i18n functionality"""
    print("=== Backend i18n Test ===")
    
    # Test English (default)
    print(f"Current language: {get_language()}")
    print(f"Welcome message: {t('auth.welcome')}")
    print(f"Login success: {t('api.auth.login_success')}")
    print(f"Validation error: {t('api.errors.validation_error')}")
    print()
    
    # Test Swedish
    set_language('sv')
    print(f"Current language: {get_language()}")
    print(f"Welcome message: {t('auth.welcome')}")
    print(f"Login success: {t('api.auth.login_success')}")
    print(f"Validation error: {t('api.errors.validation_error')}")
    print()
    
    # Test fallback to English for missing keys
    print("Testing fallback for missing key:")
    print(f"Missing key: {t('nonexistent.key')}")
    print()

def test_frontend_translations():
    """Test that frontend translation files exist and are valid"""
    print("=== Frontend Translation Files Test ===")
    
    # Correct path to frontend locales
    frontend_locales = Path(__file__).parent.parent.parent / "frontend" / "src" / "locales"
    
    for lang in ["en", "sv"]:
        translation_file = frontend_locales / lang / "translation.json"
        if translation_file.exists():
            print(f"✓ {lang.upper()} translation file exists")
            try:
                import json
                with open(translation_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                print(f"  - Contains {len(data)} top-level keys")
                # Show some sample keys
                sample_keys = list(data.keys())[:3]
                print(f"  - Sample keys: {', '.join(sample_keys)}")
            except Exception as e:
                print(f"  ✗ Error reading {lang} file: {e}")
        else:
            print(f"✗ {lang.upper()} translation file missing at: {translation_file}")
    print()

def main():
    """Main test function"""
    print("Axie Studio i18n Test Suite")
    print("=" * 40)
    print()
    
    test_backend_i18n()
    test_frontend_translations()
    
    print("Test completed!")
    print()
    print("To use i18n in your code:")
    print("Frontend: import { useTranslation } from 'react-i18next'")
    print("Backend:  from utils.i18n import t, set_language")

if __name__ == "__main__":
    main()
