#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
StyleUtils Translation Analyzer
==============================
Analyzes all hardcoded strings in styleUtils.ts
"""

import re
import sys
from pathlib import Path

def main():
    print("🔍 StyleUtils.ts Translation Analysis")
    print("====================================")
    
    file_path = Path("src/frontend/src/utils/styleUtils.ts")
    
    if not file_path.exists():
        print(f"❌ File not found: {file_path}")
        return 1
    
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Find all display_name strings
    display_name_pattern = r'display_name:\s*"([^"]+)"'
    display_names = re.findall(display_name_pattern, content)
    
    print(f"📊 Found {len(display_names)} hardcoded display_name strings:")
    print()
    
    # Group by type
    categories = []
    bundles = []
    
    # Check if in SIDEBAR_CATEGORIES section
    categories_section = re.search(r'export const SIDEBAR_CATEGORIES = \[(.*?)\];', content, re.DOTALL)
    if categories_section:
        cat_content = categories_section.group(1)
        cat_names = re.findall(r'display_name:\s*"([^"]+)"', cat_content)
        categories.extend(cat_names)
    
    # Check if in SIDEBAR_BUNDLES section  
    bundles_section = re.search(r'export const SIDEBAR_BUNDLES = \[(.*?)\];', content, re.DOTALL)
    if bundles_section:
        bundle_content = bundles_section.group(1)
        bundle_names = re.findall(r'display_name:\s*"([^"]+)"', bundle_content)
        bundles.extend(bundle_names)
    
    print(f"📂 Categories ({len(categories)} items):")
    for i, cat in enumerate(categories, 1):
        print(f"   {i:2d}. {cat}")
    
    print(f"\n📦 Bundles ({len(bundles)} items):")
    for i, bundle in enumerate(bundles, 1):
        print(f"   {i:2d}. {bundle}")
    
    print(f"\n📋 Summary:")
    print(f"   Categories to translate: {len(categories)}")
    print(f"   Bundles to translate: {len(bundles)}")
    print(f"   Total display names: {len(display_names)}")
    
    # Generate suggested translation keys
    print(f"\n💡 Suggested approach:")
    print(f"   1. Create getSidebarBundles(t) function")
    print(f"   2. Add {len(bundles)} bundle translation keys")
    print(f"   3. Replace SIDEBAR_CATEGORIES with getSidebarCategories(t)")
    print(f"   4. Replace SIDEBAR_BUNDLES with getSidebarBundles(t)")
    
    return 0

if __name__ == "__main__":
    sys.exit(main())

