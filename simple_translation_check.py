#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Simple Translation Checker for Axie Studio
==========================================
Checks translation completeness and reports missing keys.
"""

import json
import os
import re
import sys
from pathlib import Path

def main():
    print("🌐 Axie Studio Translation Analysis")
    print("===================================")
    
    # Configuration
    locales_dir = Path("src/frontend/src/locales")
    en_file = locales_dir / "en" / "translation.json"
    sv_file = locales_dir / "sv" / "translation.json"
    
    if not en_file.exists():
        print(f"❌ English translations not found: {en_file}")
        return 1
        
    if not sv_file.exists():
        print(f"❌ Swedish translations not found: {sv_file}")
        return 1
    
    # Load translations
    print("\n📂 Loading translations...")
    
    with open(en_file, 'r', encoding='utf-8') as f:
        en_data = json.load(f)
    print(f"   ✅ English: {count_keys(en_data)} keys")
    
    with open(sv_file, 'r', encoding='utf-8') as f:
        sv_data = json.load(f)
    print(f"   ✅ Swedish: {count_keys(sv_data)} keys")
    
    # Compare translations
    print("\n🔍 Analyzing translation coverage...")
    
    en_keys = set(flatten_keys(en_data))
    sv_keys = set(flatten_keys(sv_data))
    
    missing_in_sv = en_keys - sv_keys
    missing_in_en = sv_keys - en_keys
    
    print(f"\n📊 Results:")
    print(f"   English keys: {len(en_keys)}")
    print(f"   Swedish keys: {len(sv_keys)}")
    print(f"   Missing in Swedish: {len(missing_in_sv)}")
    print(f"   Missing in English: {len(missing_in_en)}")
    
    if missing_in_sv:
        print(f"\n❌ Keys missing in Swedish:")
        for key in sorted(missing_in_sv):
            print(f"      - {key}")
    
    if missing_in_en:
        print(f"\n❌ Keys missing in English:")
        for key in sorted(missing_in_en):
            print(f"      - {key}")
    
    # Check for hardcoded strings
    print(f"\n🔍 Scanning for hardcoded strings...")
    frontend_dir = Path("src/frontend/src")
    hardcoded = scan_hardcoded_strings(frontend_dir)
    
    if hardcoded:
        print(f"   ⚠️  Found {len(hardcoded)} potentially hardcoded strings:")
        for file_path, text, line_num in hardcoded[:10]:  # Show first 10
            print(f"      {file_path}:{line_num} - '{text}'")
        if len(hardcoded) > 10:
            print(f"      ... and {len(hardcoded) - 10} more")
    else:
        print(f"   ✅ No hardcoded strings found!")
    
    # Summary
    if not missing_in_sv and not missing_in_en and not hardcoded:
        print(f"\n✅ Perfect! All translations are complete and no hardcoded strings found!")
    elif not missing_in_sv and not missing_in_en:
        print(f"\n✅ All translation keys are complete!")
        if hardcoded:
            print(f"   ⚠️  Consider replacing {len(hardcoded)} hardcoded strings with translation keys")
    else:
        print(f"\n⚠️  Translation system needs attention:")
        if missing_in_sv or missing_in_en:
            print(f"      - Complete missing translation keys")
        if hardcoded:
            print(f"      - Replace hardcoded strings with translation keys")
    
    print(f"\n🎉 Analysis complete!")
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

def scan_hardcoded_strings(directory):
    hardcoded = []
    patterns = [
        r'"([A-Z][a-zA-Z\s]{4,})"',  # Quoted strings starting with capital
        r"'([A-Z][a-zA-Z\s]{4,})'",  # Single quoted strings
    ]
    
    for file_path in directory.rglob("*.tsx"):
        if "test" in str(file_path) or "node_modules" in str(file_path):
            continue
            
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                
            # Skip files that already use translation
            if 't(' in content and 'useTranslation' in content:
                continue
                
            lines = content.split('\n')
            for line_num, line in enumerate(lines, 1):
                for pattern in patterns:
                    matches = re.finditer(pattern, line)
                    for match in matches:
                        text = match.group(1)
                        if is_translatable(text):
                            rel_path = file_path.relative_to(Path.cwd())
                            hardcoded.append((str(rel_path), text, line_num))
        except:
            continue
    
    return hardcoded

def is_translatable(text):
    # Skip common non-translatable patterns
    skip_patterns = [
        r'^[a-z]+$',           # All lowercase
        r'^\d+$',              # Only numbers
        r'^[A-Z_]+$',          # Constants
        r'^#[a-fA-F0-9]+$',    # Color codes
        r'^\w+\.\w+$',         # Property access
        r'^https?://',         # URLs
    ]
    
    if len(text) < 4:
        return False
        
    for pattern in skip_patterns:
        if re.match(pattern, text):
            return False
            
    return True

if __name__ == "__main__":
    sys.exit(main())
