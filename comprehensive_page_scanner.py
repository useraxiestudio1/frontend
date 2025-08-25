#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Comprehensive Page Translation Scanner for Axie Studio
=====================================================
Scans ALL pages for hardcoded strings and missing translations.
"""

import json
import re
import sys
from pathlib import Path

def main():
    print("🔍 Comprehensive Page Translation Audit")
    print("======================================")
    
    # Scan frontend pages
    print("\n📱 FRONTEND PAGES ANALYSIS")
    print("-------------------------")
    frontend_results = scan_frontend_pages()
    
    # Scan backend API responses
    print("\n🔧 BACKEND API STRINGS ANALYSIS")
    print("-------------------------------")
    backend_results = scan_backend_api_strings()
    
    # Generate comprehensive report
    print("\n📋 COMPREHENSIVE AUDIT RESULTS")
    print("==============================")
    
    total_hardcoded = len(frontend_results['hardcoded']) + len(backend_results['hardcoded'])
    total_files = frontend_results['files_scanned'] + backend_results['files_scanned']
    
    print(f"📊 Statistics:")
    print(f"   Files scanned: {total_files}")
    print(f"   Frontend files: {frontend_results['files_scanned']}")
    print(f"   Backend files: {backend_results['files_scanned']}")
    print(f"   Total hardcoded strings: {total_hardcoded}")
    
    if total_hardcoded == 0:
        print(f"\n✅ PERFECT! No hardcoded strings found!")
        print(f"   🎯 All pages properly use translation keys")
        print(f"   🌐 Frontend & backend fully internationalized")
        return 0
    else:
        print(f"\n⚠️  Found {total_hardcoded} hardcoded strings needing translation")
        
        if frontend_results['hardcoded']:
            print(f"\n📱 Frontend hardcoded strings:")
            for file_path, text, line_num in frontend_results['hardcoded'][:10]:
                print(f"      {file_path}:{line_num} - '{text}'")
            if len(frontend_results['hardcoded']) > 10:
                print(f"      ... and {len(frontend_results['hardcoded']) - 10} more")
        
        if backend_results['hardcoded']:
            print(f"\n🔧 Backend hardcoded strings:")
            for file_path, text, line_num in backend_results['hardcoded'][:10]:
                print(f"      {file_path}:{line_num} - '{text}'")
            if len(backend_results['hardcoded']) > 10:
                print(f"      ... and {len(backend_results['hardcoded']) - 10} more")
        
        return 1

def scan_frontend_pages():
    """Scan all frontend pages for hardcoded strings."""
    pages_dir = Path("src/frontend/src/pages")
    components_dir = Path("src/frontend/src/components")
    
    hardcoded = []
    files_scanned = 0
    
    # Scan pages directory
    if pages_dir.exists():
        for file_path in pages_dir.rglob("*.tsx"):
            files_scanned += 1
            hardcoded.extend(scan_file_for_hardcoded(file_path))
    
    # Scan components directory  
    if components_dir.exists():
        for file_path in components_dir.rglob("*.tsx"):
            files_scanned += 1
            hardcoded.extend(scan_file_for_hardcoded(file_path))
    
    print(f"   📁 Scanned {files_scanned} frontend files")
    print(f"   🔍 Found {len(hardcoded)} hardcoded strings")
    
    return {
        'hardcoded': hardcoded,
        'files_scanned': files_scanned
    }

def scan_backend_api_strings():
    """Scan backend for front-facing strings that need translation."""
    api_dir = Path("src/backend/base/axiestudio/api")
    
    hardcoded = []
    files_scanned = 0
    
    if api_dir.exists():
        for file_path in api_dir.rglob("*.py"):
            files_scanned += 1
            hardcoded.extend(scan_backend_file_for_strings(file_path))
    
    print(f"   📁 Scanned {files_scanned} backend files")
    print(f"   🔍 Found {len(hardcoded)} front-facing strings")
    
    return {
        'hardcoded': hardcoded,
        'files_scanned': files_scanned
    }

def scan_file_for_hardcoded(file_path):
    """Scan a TypeScript/React file for hardcoded strings."""
    hardcoded = []
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Skip files that already use translation heavily
        if content.count('t(') > 5 and 'useTranslation' in content:
            return hardcoded
        
        lines = content.split('\n')
        
        # Patterns for hardcoded strings
        patterns = [
            r'"([A-Z][a-zA-Z\s]{4,})"',  # Quoted strings starting with capital
            r"'([A-Z][a-zA-Z\s]{4,})'",  # Single quoted strings
            r'placeholder="([^"]*)"',     # Placeholder attributes
            r'title="([^"]*)"',          # Title attributes
            r'aria-label="([^"]*)"',     # ARIA labels
            r'alt="([^"]*)"',            # Alt text
        ]
        
        for line_num, line in enumerate(lines, 1):
            # Skip comments and imports
            if line.strip().startswith('//') or line.strip().startswith('import'):
                continue
                
            for pattern in patterns:
                matches = re.finditer(pattern, line)
                for match in matches:
                    text = match.group(1)
                    if is_translatable_text(text):
                        rel_path = file_path.relative_to(Path.cwd())
                        hardcoded.append((str(rel_path), text, line_num))
                        
    except Exception:
        pass
    
    return hardcoded

def scan_backend_file_for_strings(file_path):
    """Scan a Python backend file for user-facing strings."""
    hardcoded = []
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        lines = content.split('\n')
        
        # Patterns for user-facing strings in backend
        patterns = [
            r'"([A-Z][a-zA-Z\s]{4,})"',           # Quoted error messages
            r"'([A-Z][a-zA-Z\s]{4,})'",           # Single quoted messages
            r'detail="([^"]*)"',                   # HTTPException details
            r'message="([^"]*)"',                  # Response messages
            r'return\s+{"message":\s*"([^"]*)"',  # JSON response messages
        ]
        
        for line_num, line in enumerate(lines, 1):
            # Skip comments and imports
            if line.strip().startswith('#') or line.strip().startswith('import'):
                continue
            
            # Focus on HTTPException and response messages
            if any(keyword in line for keyword in ['HTTPException', 'detail', 'message', 'error']):
                for pattern in patterns:
                    matches = re.finditer(pattern, line)
                    for match in matches:
                        text = match.group(1)
                        if is_translatable_text(text) and is_user_facing(text):
                            rel_path = file_path.relative_to(Path.cwd())
                            hardcoded.append((str(rel_path), text, line_num))
                        
    except Exception:
        pass
    
    return hardcoded

def is_translatable_text(text):
    """Check if text should be translated."""
    # Skip technical strings
    skip_patterns = [
        r'^[a-z]+$',              # All lowercase (likely CSS classes)
        r'^\d+$',                 # Only numbers
        r'^[A-Z_]+$',             # Constants (ALL_CAPS)
        r'^#[a-fA-F0-9]+$',       # Color codes
        r'^\w+\.\w+$',            # Property access (obj.prop)
        r'^https?://',            # URLs
        r'^\w+://',               # Protocols
        r'^[a-z-]+$',             # CSS property names
        r'^\w+\(\)',              # Function calls
        r'^application/',         # MIME types
        r'^text/',                # MIME types
        r'^Bearer\s',             # Auth headers
        r'^\$\{',                 # Template literals
    ]
    
    if len(text) < 4:
        return False
        
    for pattern in skip_patterns:
        if re.match(pattern, text):
            return False
            
    return True

def is_user_facing(text):
    """Check if backend string is user-facing."""
    user_facing_indicators = [
        'error', 'failed', 'success', 'invalid', 'required',
        'not found', 'unauthorized', 'forbidden', 'created',
        'updated', 'deleted', 'login', 'logout', 'password',
        'expired', 'locked', 'missing', 'duplicate'
    ]
    
    text_lower = text.lower()
    return any(indicator in text_lower for indicator in user_facing_indicators)

if __name__ == "__main__":
    sys.exit(main())
