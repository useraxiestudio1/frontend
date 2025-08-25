#!/usr/bin/env python3
"""
DevOps Translation Scanner - Professional Grade
Systematically scans and identifies all user-facing strings in src/pages
that need translation keys.
"""

import os
import re
import json
from pathlib import Path
from typing import List, Dict, Tuple, Set

class DevOpsTranslationScanner:
    def __init__(self):
        self.pages_dir = Path("src/frontend/src/pages")
        self.translation_files = {
            'en': Path("src/frontend/src/locales/en/translation.json"),
            'sv': Path("src/frontend/src/locales/sv/translation.json")
        }
        self.hardcoded_strings = []
        self.files_scanned = 0
        
    def scan_all_pages(self) -> Dict:
        """Main scanning function - DevOps grade systematic scan."""
        print("🚀 DevOps Translation Scanner - Starting Comprehensive Scan")
        print("=" * 60)
        
        if not self.pages_dir.exists():
            print(f"❌ Pages directory not found: {self.pages_dir}")
            return {}
            
        # Get all React/TypeScript files
        files = list(self.pages_dir.rglob("*.tsx")) + list(self.pages_dir.rglob("*.ts"))
        print(f"📁 Found {len(files)} files to scan")
        
        results = {}
        
        for file_path in files:
            file_results = self.scan_file(file_path)
            if file_results['hardcoded_strings']:
                rel_path = str(file_path.relative_to(Path.cwd()))
                results[rel_path] = file_results
                self.files_scanned += 1
                
        self.generate_report(results)
        return results
    
    def scan_file(self, file_path: Path) -> Dict:
        """Scan individual file for hardcoded strings."""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
        except Exception as e:
            return {'error': str(e), 'hardcoded_strings': []}
            
        # Check if file already uses translation
        uses_translation = 'useTranslation' in content and 't(' in content
        
        hardcoded_strings = []
        lines = content.split('\n')
        
        # Comprehensive patterns for user-facing strings
        patterns = [
            # JSX content patterns
            (r'>\s*([A-Z][a-zA-Z\s]{3,})\s*<', 'jsx_content'),
            (r'>\s*"([A-Z][a-zA-Z\s]{3,})"\s*<', 'jsx_quoted'),
            
            # Attribute patterns
            (r'placeholder="([^"]*)"', 'placeholder'),
            (r'title="([^"]*)"', 'title'),
            (r'aria-label="([^"]*)"', 'aria_label'),
            (r'alt="([^"]*)"', 'alt_text'),
            
            # String literal patterns
            (r'"([A-Z][a-zA-Z\s]{4,})"', 'string_literal'),
            (r"'([A-Z][a-zA-Z\s]{4,})'", 'string_literal_single'),
            
            # Button and form patterns
            (r'<[Bb]utton[^>]*>([A-Z][^<]+)</[Bb]utton>', 'button_text'),
            (r'<[Ll]abel[^>]*>([A-Z][^<]+)</[Ll]abel>', 'label_text'),
            
            # Error and message patterns
            (r'message:\s*"([^"]*)"', 'message'),
            (r'error:\s*"([^"]*)"', 'error_message'),
            (r'success:\s*"([^"]*)"', 'success_message'),
        ]
        
        for line_num, line in enumerate(lines, 1):
            # Skip technical lines
            if self.should_skip_line(line):
                continue
                
            # Skip if already translated
            if uses_translation and 't(' in line:
                continue
                
            for pattern, category in patterns:
                matches = re.finditer(pattern, line, re.IGNORECASE)
                for match in matches:
                    text = match.group(1).strip()
                    if self.is_user_facing_text(text):
                        hardcoded_strings.append({
                            'line': line_num,
                            'text': text,
                            'category': category,
                            'context': line.strip()[:100],
                            'suggested_key': self.suggest_translation_key(text, category)
                        })
        
        return {
            'uses_translation': uses_translation,
            'hardcoded_strings': hardcoded_strings,
            'total_lines': len(lines)
        }
    
    def should_skip_line(self, line: str) -> bool:
        """Check if line should be skipped."""
        skip_patterns = [
            r'^\s*//',  # Comments
            r'^\s*import\s',  # Imports
            r'^\s*export\s',  # Exports
            r'^\s*const\s',  # Constants (unless user-facing)
            r'data-testid',  # Test IDs
            r'className',  # CSS classes
            r'console\.',  # Console logs
            r'href=',  # URLs
            r'src=',  # Image sources
        ]
        
        return any(re.search(pattern, line) for pattern in skip_patterns)
    
    def is_user_facing_text(self, text: str) -> bool:
        """Determine if text is user-facing and needs translation."""
        # Skip very short text
        if len(text) < 3:
            return False
            
        # Skip technical terms
        technical_terms = {
            'API', 'URL', 'HTTP', 'JSON', 'XML', 'CSS', 'HTML', 'JS', 'TS',
            'React', 'Node', 'npm', 'yarn', 'git', 'GitHub', 'localhost',
            'undefined', 'null', 'true', 'false', 'console', 'window',
            'document', 'process', 'Buffer', 'Promise', 'Array', 'Object'
        }
        
        if text in technical_terms:
            return False
            
        # Skip file paths and technical strings
        if any(char in text for char in ['/', '\\', '.', '_', '-']) and len(text.split()) == 1:
            return False
            
        # Skip single words that are likely technical
        if len(text.split()) == 1 and text.lower() in ['error', 'success', 'info', 'warning']:
            return False
            
        # Must start with capital letter and contain meaningful content
        return text[0].isupper() and len(text) >= 3
    
    def suggest_translation_key(self, text: str, category: str) -> str:
        """Suggest a translation key for the text."""
        # Convert text to camelCase key
        words = re.sub(r'[^\w\s]', '', text).split()
        if not words:
            return f"{category}.unknown"
            
        key_parts = [words[0].lower()]
        for word in words[1:]:
            key_parts.append(word.capitalize())
            
        key = ''.join(key_parts)
        
        # Add category prefix for organization
        category_prefixes = {
            'button_text': 'buttons',
            'label_text': 'labels', 
            'placeholder': 'placeholders',
            'error_message': 'errors',
            'success_message': 'success',
            'message': 'messages',
            'jsx_content': 'content',
            'title': 'titles',
            'aria_label': 'accessibility'
        }
        
        prefix = category_prefixes.get(category, 'general')
        return f"{prefix}.{key}"
    
    def generate_report(self, results: Dict):
        """Generate comprehensive DevOps report."""
        print("\n" + "=" * 60)
        print("📊 DEVOPS TRANSLATION SCAN REPORT")
        print("=" * 60)
        
        total_strings = sum(len(data['hardcoded_strings']) for data in results.values())
        files_with_issues = len(results)
        
        print(f"📁 Files scanned: {self.files_scanned}")
        print(f"⚠️  Files with hardcoded strings: {files_with_issues}")
        print(f"🔍 Total hardcoded strings found: {total_strings}")
        
        if total_strings == 0:
            print("\n✅ PERFECT! All pages properly use translation keys!")
            return
            
        print(f"\n📋 DETAILED FINDINGS:")
        print("-" * 40)
        
        for file_path, data in results.items():
            strings = data['hardcoded_strings']
            if strings:
                print(f"\n📄 {file_path}")
                print(f"   Uses translation: {'✅' if data['uses_translation'] else '❌'}")
                print(f"   Hardcoded strings: {len(strings)}")
                
                for item in strings[:5]:  # Show first 5
                    print(f"   Line {item['line']}: '{item['text']}'")
                    print(f"      Suggested key: {item['suggested_key']}")
                    
                if len(strings) > 5:
                    print(f"   ... and {len(strings) - 5} more")
        
        print(f"\n🎯 NEXT ACTIONS:")
        print(f"1. Add translation keys to translation.json files")
        print(f"2. Import useTranslation hook in files missing it")
        print(f"3. Replace hardcoded strings with t('key') calls")
        print(f"4. Test language switching functionality")

if __name__ == "__main__":
    scanner = DevOpsTranslationScanner()
    results = scanner.scan_all_pages()
