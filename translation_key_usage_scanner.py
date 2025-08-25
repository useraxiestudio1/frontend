#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Translation Key Usage Scanner for Axie Studio
============================================
Scans for translation keys used in code but missing from translation files.
"""

import json
import re
import sys
from pathlib import Path

def main():
    print("🔍 Translation Key Usage Analysis")
    print("=================================")
    
    # Load existing translations
    frontend_en = load_translation_file("src/frontend/src/locales/en/translation.json")
    frontend_sv = load_translation_file("src/frontend/src/locales/sv/translation.json") 
    backend_en = load_translation_file("src/backend/base/axiestudio/locales/en/translation.json")
    backend_sv = load_translation_file("src/backend/base/axiestudio/locales/sv/translation.json")
    
    # Get all available keys
    all_frontend_keys = set(flatten_keys(frontend_en)) | set(flatten_keys(frontend_sv))
    all_backend_keys = set(flatten_keys(backend_en)) | set(flatten_keys(backend_sv))
    all_available_keys = all_frontend_keys | all_backend_keys
    
    print(f"📊 Available translation keys: {len(all_available_keys)}")
    
    # Scan for used keys in code
    print(f"\n🔍 Scanning code for translation key usage...")
    used_keys = scan_for_translation_keys()
    
    print(f"   📝 Found {len(used_keys)} unique translation keys in code")
    
    # Find missing keys
    missing_keys = used_keys - all_available_keys
    unused_keys = all_available_keys - used_keys
    
    print(f"\n📋 Analysis Results:")
    print(f"   ✅ Keys in use: {len(used_keys)}")
    print(f"   ❌ Missing keys: {len(missing_keys)}")
    print(f"   🔄 Unused keys: {len(unused_keys)}")
    
    if missing_keys:
        print(f"\n❌ Translation keys used in code but missing from translation files:")
        for key in sorted(missing_keys):
            print(f"      - {key}")
    
    if unused_keys and len(unused_keys) < 20:  # Only show if reasonable number
        print(f"\n🔄 Translation keys defined but not used in code:")
        for key in sorted(unused_keys):
            print(f"      - {key}")
    elif unused_keys:
        print(f"\n🔄 {len(unused_keys)} translation keys defined but not used in code")
    
    # Summary
    if not missing_keys:
        print(f"\n✅ Perfect! All translation keys used in code are properly defined!")
        return 0
    else:
        print(f"\n⚠️  Found {len(missing_keys)} missing translation keys that need to be added")
        return 1

def load_translation_file(file_path):
    """Load translation file, return empty dict if not found."""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except:
        return {}

def flatten_keys(obj, prefix=""):
    """Flatten nested translation keys."""
    keys = []
    for key, value in obj.items():
        full_key = f"{prefix}.{key}" if prefix else key
        if isinstance(value, dict):
            keys.extend(flatten_keys(value, full_key))
        else:
            keys.append(full_key)
    return keys

def scan_for_translation_keys():
    """Scan all code files for translation key usage."""
    used_keys = set()
    
    # Scan frontend files
    frontend_dirs = [
        "src/frontend/src/pages",
        "src/frontend/src/components", 
        "src/frontend/src/modals",
        "src/frontend/src/customization"
    ]
    
    for dir_path in frontend_dirs:
        dir_obj = Path(dir_path)
        if dir_obj.exists():
            for file_path in dir_obj.rglob("*.tsx"):
                used_keys.update(extract_translation_keys_from_file(file_path))
            for file_path in dir_obj.rglob("*.ts"):
                used_keys.update(extract_translation_keys_from_file(file_path))
    
    # Scan backend files
    backend_dirs = [
        "src/backend/base/axiestudio/api",
        "src/backend/base/axiestudio/services"
    ]
    
    for dir_path in backend_dirs:
        dir_obj = Path(dir_path)
        if dir_obj.exists():
            for file_path in dir_obj.rglob("*.py"):
                used_keys.update(extract_translation_keys_from_file(file_path))
    
    return used_keys

def extract_translation_keys_from_file(file_path):
    """Extract translation keys from a source file."""
    keys = set()
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Patterns for translation key usage
        patterns = [
            r't\([\'"]([^\'")]+)[\'"]',           # t('key') or t("key")
            r't\([\'"]([^\'")]+)[\'"],\s*{',     # t('key', {variables})
            r'useTranslation\(\)[\'"]([^\'")]+)[\'"]', # Direct key access
            r'i18n\.t\([\'"]([^\'")]+)[\'"]',     # i18n.t('key')
        ]
        
        for pattern in patterns:
            matches = re.finditer(pattern, content)
            for match in matches:
                key = match.group(1)
                if is_valid_translation_key(key):
                    keys.add(key)
                    
    except Exception:
        pass
    
    return keys

def is_valid_translation_key(key):
    """Check if string looks like a valid translation key."""
    # Should contain dots and be properly formatted
    if not key or len(key) < 3:
        return False
    
    # Should not be a URL, file path, or other non-translation string
    invalid_patterns = [
        r'^https?://',
        r'^/[a-z]',
        r'^\.',
        r'\.(js|ts|tsx|css|html|json)$',
        r'^[A-Z_]+$',  # Constants
    ]
    
    for pattern in invalid_patterns:
        if re.match(pattern, key):
            return False
    
    return True

if __name__ == "__main__":
    sys.exit(main())
