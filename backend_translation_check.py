#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Backend Translation Checker for Axie Studio
===========================================
Checks backend translation completeness.
"""

import json
import sys
from pathlib import Path

def main():
    print("🔧 Axie Studio Backend Translation Analysis")
    print("==========================================")
    
    # Configuration
    backend_locales_dir = Path("src/backend/base/axiestudio/locales")
    en_file = backend_locales_dir / "en" / "translation.json"
    sv_file = backend_locales_dir / "sv" / "translation.json"
    
    if not en_file.exists():
        print(f"❌ Backend English translations not found: {en_file}")
        return 1
        
    if not sv_file.exists():
        print(f"❌ Backend Swedish translations not found: {sv_file}")
        return 1
    
    # Load translations
    print("\n📂 Loading backend translations...")
    
    with open(en_file, 'r', encoding='utf-8') as f:
        en_data = json.load(f)
    en_count = count_keys(en_data)
    print(f"   ✅ English: {en_count} keys")
    
    with open(sv_file, 'r', encoding='utf-8') as f:
        sv_data = json.load(f)
    sv_count = count_keys(sv_data)
    print(f"   ✅ Swedish: {sv_count} keys")
    
    # Compare translations
    print("\n🔍 Analyzing backend translation coverage...")
    
    en_keys = set(flatten_keys(en_data))
    sv_keys = set(flatten_keys(sv_data))
    
    missing_in_sv = en_keys - sv_keys
    missing_in_en = sv_keys - en_keys
    
    print(f"\n📊 Backend Results:")
    print(f"   English keys: {len(en_keys)}")
    print(f"   Swedish keys: {len(sv_keys)}")
    print(f"   Missing in Swedish: {len(missing_in_sv)}")
    print(f"   Missing in English: {len(missing_in_en)}")
    
    if missing_in_sv:
        print(f"\n❌ Backend keys missing in Swedish:")
        for key in sorted(missing_in_sv):
            print(f"      - {key}")
    
    if missing_in_en:
        print(f"\n❌ Backend keys missing in English:")
        for key in sorted(missing_in_en):
            print(f"      - {key}")
    
    # Summary
    if not missing_in_sv and not missing_in_en:
        print(f"\n✅ Perfect! All backend translations are complete!")
    else:
        print(f"\n⚠️  Backend translation system needs attention:")
        if missing_in_sv or missing_in_en:
            print(f"      - Complete missing backend translation keys")
    
    print(f"\n🎉 Backend analysis complete!")
    return 0

def count_keys(obj, prefix=""):
    count = 0
    for key, value in obj.items():
        if isinstance(value, dict):
            count += count_keys(value, f"{prefix}.{key}" if prefix else key)
        else:
            count += 1
    return count

def flatten_keys(obj, prefix=""):
    keys = []
    for key, value in obj.items():
        full_key = f"{prefix}.{key}" if prefix else key
        if isinstance(value, dict):
            keys.extend(flatten_keys(value, full_key))
        else:
            keys.append(full_key)
    return keys

if __name__ == "__main__":
    sys.exit(main())
