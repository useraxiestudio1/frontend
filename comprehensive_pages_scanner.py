#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Comprehensive Pages Scanner for Axie Studio
===========================================
Scans ALL pages in /pages/ directory for front-facing strings that need translation.
"""

import json
import re
import sys
from pathlib import Path

def main():
    print("🔍 Comprehensive Pages Translation Scanner")
    print("=========================================")
    
    pages_dir = Path("src/frontend/src/pages")
    
    if not pages_dir.exists():
        print(f"❌ Pages directory not found: {pages_dir}")
        return 1
    
    # Get all TypeScript/React files in pages
    all_files = list(pages_dir.rglob("*.tsx")) + list(pages_dir.rglob("*.ts"))
    
    print(f"📁 Found {len(all_files)} files to scan")
    print()
    
    total_hardcoded = 0
    files_with_issues = []
    
    for file_path in all_files:
        hardcoded_strings = scan_file_for_hardcoded(file_path)
        if hardcoded_strings:
            files_with_issues.append((file_path, hardcoded_strings))
            total_hardcoded += len(hardcoded_strings)
            
            rel_path = file_path.relative_to(pages_dir.parent.parent.parent)
            print(f"📄 {rel_path}")
            for line_num, text, context in hardcoded_strings:
                print(f"   Line {line_num}: '{text}'")
                if len(context) > 50:
                    context = context[:50] + "..."
                print(f"              Context: {context}")
            print()
    
    print(f"📊 Summary:")
    print(f"   Files scanned: {len(all_files)}")
    print(f"   Files with hardcoded strings: {len(files_with_issues)}")
    print(f"   Total hardcoded strings: {total_hardcoded}")
    
    if total_hardcoded == 0:
        print(f"\n✅ Perfect! All pages properly use translation keys!")
        return 0
    else:
        print(f"\n⚠️  Found {total_hardcoded} hardcoded strings that need translation")
        print(f"📋 Recommendations:")
        print(f"   1. Add translation keys for all hardcoded strings")
        print(f"   2. Import useTranslation hook where missing")
        print(f"   3. Replace strings with t('key') calls")
        return 1

def scan_file_for_hardcoded(file_path):
    """Scan a file for hardcoded strings that should be translated."""
    hardcoded = []
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Skip files that already use translation heavily
        uses_translation = 'useTranslation' in content or 'import.*useTranslation' in content
        
        lines = content.split('\n')
        
        # Patterns for hardcoded user-facing strings
        patterns = [
            r'"([A-Z][a-zA-Z\s]{3,})"',      # Quoted strings starting with capital
            r"'([A-Z][a-zA-Z\s]{3,})'",      # Single quoted strings
            r'placeholder="([^"]*)"',         # Placeholder attributes
            r'title="([^"]*)"',              # Title attributes
            r'aria-label="([^"]*)"',         # ARIA labels
            r'alt="([^"]*)"',                # Alt text (but skip logo)
            r'<h[1-6][^>]*>([A-Z][^<]+)</h[1-6]>', # Header content
            r'<p[^>]*>([A-Z][^<]+)</p>',     # Paragraph content
            r'<span[^>]*>([A-Z][^<]+)</span>', # Span content
            r'<button[^>]*>([A-Z][^<]+)</button>', # Button content
        ]
        
        for line_num, line in enumerate(lines, 1):
            # Skip comments, imports, and technical lines
            if any(skip in line for skip in ['//', 'import ', 'export ', 'const ', 'data-testid', 'className', 'console.', 'href=', 'src=']):
                continue
            
            # Skip lines that already use translation
            if 't(' in line and uses_translation:
                continue
                
            for pattern in patterns:
                matches = re.finditer(pattern, line)
                for match in matches:
                    text = match.group(1)
                    if is_user_facing_text(text):
                        # Get some context
                        context = line.strip()
                        hardcoded.append((line_num, text, context))
                        
    except Exception as e:
        print(f"Error reading {file_path}: {e}")
    
    return hardcoded

def is_user_facing_text(text):
    """Check if text is user-facing and should be translated."""
    # Skip technical strings
    skip_patterns = [
        r'^[a-z]+$',              # All lowercase (likely variables)
        r'^\d+$',                 # Only numbers
        r'^[A-Z_]+$',             # Constants (ALL_CAPS)
        r'^#[a-fA-F0-9]+$',       # Color codes
        r'^\w+\.\w+$',            # Property access (obj.prop)
        r'^https?://',            # URLs
        r'^\w+://',               # Protocols
        r'^[a-z-]+$',             # CSS classes
        r'^\$\{',                 # Template literals
        r'^[A-Z]{2,}$',           # Abbreviations like API, UI
        r'Logo$',                 # Logo references
        r'\.svg$',                # File extensions
        r'\.png$',                # File extensions
        r'\.jpg$',                # File extensions
        r'^/[a-z]',               # Paths
    ]
    
    if len(text) < 4:
        return False
    
    # Special exclusions
    exclusions = [
        'Axie Studio',            # Brand name
        'DataStax',               # Company name
        'JSON',                   # Technical term
        'API',                    # Technical term
        'URL',                    # Technical term
        'HTTP',                   # Technical term
        'CSS',                    # Technical term
        'HTML',                   # Technical term
        'React',                  # Framework name
        'TypeScript',             # Language name
        'JavaScript',             # Language name
        'Node.js',                # Technology name
    ]
    
    if text in exclusions:
        return False
        
    for pattern in skip_patterns:
        if re.match(pattern, text, re.IGNORECASE):
            return False
            
    return True

if __name__ == "__main__":
    sys.exit(main())
