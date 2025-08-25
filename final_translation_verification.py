#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Final Translation System Verification for Axie Studio
====================================================
Comprehensive check of both frontend and backend translations.
"""

import json
import sys
from pathlib import Path

def main():
    print("🎉 Axie Studio Complete Translation System Verification")
    print("=====================================================")
    
    # Check frontend translations
    print("\n🎨 FRONTEND ANALYSIS")
    print("-------------------")
    frontend_status = check_frontend_translations()
    
    # Check backend translations  
    print("\n🔧 BACKEND ANALYSIS")
    print("------------------")
    backend_status = check_backend_translations()
    
    # Overall summary
    print("\n📋 FINAL SUMMARY")
    print("================")
    
    total_frontend = frontend_status['en_count'] + frontend_status['sv_count']
    total_backend = backend_status['en_count'] + backend_status['sv_count']
    total_keys = total_frontend + total_backend
    
    print(f"📊 Translation Statistics:")
    print(f"   Frontend: {frontend_status['en_count']} EN + {frontend_status['sv_count']} SV = {total_frontend} keys")
    print(f"   Backend:  {backend_status['en_count']} EN + {backend_status['sv_count']} SV = {total_backend} keys")
    print(f"   TOTAL:    {total_keys} translation keys")
    
    print(f"\n✅ Status Report:")
    if frontend_status['complete'] and backend_status['complete']:
        print("   🎯 PERFECT! Complete translation coverage")
        print("   🌐 English & Swedish fully supported")
        print("   🚀 Production ready!")
        final_status = 0
    else:
        print("   ⚠️  Translation system needs attention")
        if not frontend_status['complete']:
            print("   📱 Frontend has missing translations")
        if not backend_status['complete']:
            print("   🔧 Backend has missing translations")
        final_status = 1
    
    print(f"\n🎉 Verification complete!")
    return final_status

def check_frontend_translations():
    locales_dir = Path("src/frontend/src/locales")
    en_file = locales_dir / "en" / "translation.json"
    sv_file = locales_dir / "sv" / "translation.json"
    
    if not en_file.exists() or not sv_file.exists():
        print("❌ Frontend translation files not found")
        return {'complete': False, 'en_count': 0, 'sv_count': 0}
    
    with open(en_file, 'r', encoding='utf-8') as f:
        en_data = json.load(f)
    en_count = count_keys(en_data)
    
    with open(sv_file, 'r', encoding='utf-8') as f:
        sv_data = json.load(f)
    sv_count = count_keys(sv_data)
    
    en_keys = set(flatten_keys(en_data))
    sv_keys = set(flatten_keys(sv_data))
    
    missing_in_sv = en_keys - sv_keys
    missing_in_en = sv_keys - en_keys
    
    complete = len(missing_in_sv) == 0 and len(missing_in_en) == 0
    
    print(f"   ✅ English: {en_count} keys")
    print(f"   ✅ Swedish: {sv_count} keys")
    print(f"   📊 Missing in Swedish: {len(missing_in_sv)}")
    print(f"   📊 Missing in English: {len(missing_in_en)}")
    
    if complete:
        print("   🎯 Frontend translations: COMPLETE!")
    else:
        print("   ⚠️  Frontend translations: INCOMPLETE")
    
    return {
        'complete': complete,
        'en_count': en_count,
        'sv_count': sv_count,
        'missing_sv': missing_in_sv,
        'missing_en': missing_in_en
    }

def check_backend_translations():
    locales_dir = Path("src/backend/base/axiestudio/locales")
    en_file = locales_dir / "en" / "translation.json"
    sv_file = locales_dir / "sv" / "translation.json"
    
    if not en_file.exists() or not sv_file.exists():
        print("❌ Backend translation files not found")
        return {'complete': False, 'en_count': 0, 'sv_count': 0}
    
    with open(en_file, 'r', encoding='utf-8') as f:
        en_data = json.load(f)
    en_count = count_keys(en_data)
    
    with open(sv_file, 'r', encoding='utf-8') as f:
        sv_data = json.load(f)
    sv_count = count_keys(sv_data)
    
    en_keys = set(flatten_keys(en_data))
    sv_keys = set(flatten_keys(sv_data))
    
    missing_in_sv = en_keys - sv_keys
    missing_in_en = sv_keys - en_keys
    
    complete = len(missing_in_sv) == 0 and len(missing_in_en) == 0
    
    print(f"   ✅ English: {en_count} keys")
    print(f"   ✅ Swedish: {sv_count} keys")
    print(f"   📊 Missing in Swedish: {len(missing_in_sv)}")
    print(f"   📊 Missing in English: {len(missing_in_en)}")
    
    if complete:
        print("   🎯 Backend translations: COMPLETE!")
    else:
        print("   ⚠️  Backend translations: INCOMPLETE")
    
    return {
        'complete': complete,
        'en_count': en_count,
        'sv_count': sv_count,
        'missing_sv': missing_in_sv,
        'missing_en': missing_in_en
    }

def count_keys(obj):
    count = 0
    for key, value in obj.items():
        if isinstance(value, dict):
            count += count_keys(value)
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
