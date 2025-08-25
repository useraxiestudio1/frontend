#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Manual Page Verification for Axie Studio
========================================
Manually verify specific high-traffic pages for translation completeness.
"""

import re
import sys
from pathlib import Path

def main():
    print("🔍 Manual Page Translation Verification")
    print("=======================================")
    
    # Key pages to check manually
    key_pages = [
        "src/frontend/src/pages/LoginPage/index.tsx",
        "src/frontend/src/pages/SignUpPage/index.tsx", 
        "src/frontend/src/pages/AdminPage/index.tsx",
        "src/frontend/src/pages/ShowcasePage/index.tsx",
        "src/frontend/src/pages/ForgotPasswordPage/index.tsx",
        "src/frontend/src/pages/FlowPage/components/nodeToolbarComponent/index.tsx",
        "src/frontend/src/pages/MainPage/components/header/index.tsx",
        "src/frontend/src/pages/MainPage/pages/emptyPage/index.tsx",
        "src/frontend/src/pages/MainPage/pages/emptyFolder/index.tsx",
        "src/frontend/src/components/common/LanguageSwitcher.tsx"
    ]
    
    print(f"📋 Checking {len(key_pages)} key pages...")
    
    total_issues = 0
    pages_with_issues = 0
    
    for page_path in key_pages:
        page_file = Path(page_path)
        print(f"\n📄 Checking: {page_file.name}")
        
        if not page_file.exists():
            print(f"   ❌ File not found: {page_path}")
            continue
            
        issues = check_page_translation_usage(page_file)
        
        if issues:
            pages_with_issues += 1
            total_issues += len(issues)
            print(f"   ⚠️  Found {len(issues)} potential issues:")
            for issue in issues:
                print(f"      - Line {issue['line']}: {issue['text']}")
        else:
            print(f"   ✅ Page properly translated")
    
    print(f"\n📊 Manual Verification Summary:")
    print(f"   Pages checked: {len(key_pages)}")
    print(f"   Pages with issues: {pages_with_issues}")
    print(f"   Total potential issues: {total_issues}")
    
    if total_issues == 0:
        print(f"\n🎉 Excellent! All key pages properly use translation keys!")
        return 0
    else:
        print(f"\n⚠️  Manual review recommended for {pages_with_issues} pages")
        return 1

def check_page_translation_usage(page_file):
    """Check a specific page for translation usage patterns."""
    issues = []
    
    try:
        with open(page_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        lines = content.split('\n')
        
        # Check if page uses translation
        uses_translation = 'useTranslation' in content or 'import.*useTranslation' in content
        has_t_function = re.search(r'const\s+{\s*t\s*}', content)
        
        if not uses_translation and not has_t_function:
            issues.append({
                'line': 1,
                'text': 'Page does not import or use translation functionality'
            })
            return issues
        
        # Look for potentially hardcoded strings
        suspicious_patterns = [
            r'"([A-Z][a-zA-Z\s]{4,})"',  # Quoted strings starting with capital
            r"'([A-Z][a-zA-Z\s]{4,})'",  # Single quoted strings
            r'placeholder="([^"]*)"',     # Placeholder attributes
            r'title="([^"]*)"',          # Title attributes
            r'alt="([^"]*)"',            # Alt text
            r'aria-label="([^"]*)"',     # ARIA labels
        ]
        
        for line_num, line in enumerate(lines, 1):
            # Skip comments, imports, and test-related lines
            if any(skip in line for skip in ['///', 'import ', 'data-testid', 'test-', 'className']):
                continue
            
            # Skip lines that already use translation
            if 't(' in line or 'useTranslation' in line:
                continue
                
            for pattern in suspicious_patterns:
                matches = re.finditer(pattern, line)
                for match in matches:
                    text = match.group(1) if len(match.groups()) > 0 else match.group(0)
                    if is_potentially_translatable(text):
                        issues.append({
                            'line': line_num,
                            'text': f'Potentially hardcoded: "{text}"'
                        })
        
    except Exception as e:
        issues.append({
            'line': 1,
            'text': f'Error reading file: {e}'
        })
    
    return issues

def is_potentially_translatable(text):
    """Check if text might need translation."""
    # Skip technical strings
    skip_patterns = [
        r'^[a-z]+$',              # All lowercase
        r'^\d+$',                 # Only numbers  
        r'^[A-Z_]+$',             # Constants
        r'^#[a-fA-F0-9]+$',       # Color codes
        r'^\w+\.\w+$',            # Property access
        r'^https?://',            # URLs
        r'^\w+://',               # Protocols
        r'^[a-z-]+$',             # CSS classes
        r'^\$\{',                 # Template literals
        r'^Axie Studio$',         # Brand name
        r'^logo',                 # Logo references
        r'^[A-Z]{2,}$',           # Abbreviations
    ]
    
    if len(text) < 4:
        return False
    
    for pattern in skip_patterns:
        if re.match(pattern, text, re.IGNORECASE):
            return False
    
    return True

if __name__ == "__main__":
    sys.exit(main())
