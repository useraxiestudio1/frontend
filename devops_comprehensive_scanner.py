#!/usr/bin/env python3
"""
DevOps Comprehensive Translation Scanner - Professional Grade
Systematically scans ENTIRE codebase for user-facing strings
Frontend: /src/frontend/src (excluding pages - already done)
Backend: /src/backend/base
"""

import os
import re
import json
from pathlib import Path
from typing import List, Dict, Tuple, Set

class DevOpsComprehensiveScanner:
    def __init__(self):
        self.frontend_dir = Path("src/frontend/src")
        self.backend_dir = Path("src/backend/base")
        self.exclude_dirs = {
            'node_modules', '.git', '__pycache__', 'dist', 'build',
            'pages'  # Already translated
        }
        self.results = {
            'frontend': {},
            'backend': {},
            'summary': {}
        }
        
    def scan_comprehensive(self) -> Dict:
        """Main scanning function - DevOps grade comprehensive scan."""
        print("🚀 DevOps Comprehensive Translation Scanner")
        print("=" * 60)
        print("🎯 MISSION: Find ALL user-facing strings in codebase")
        print("📁 Frontend: /src/frontend/src (excluding pages)")
        print("📁 Backend: /src/backend/base")
        print("=" * 60)
        
        # Scan Frontend
        if self.frontend_dir.exists():
            print(f"\n🔍 SCANNING FRONTEND: {self.frontend_dir}")
            self.results['frontend'] = self.scan_directory(self.frontend_dir, 'frontend')
        else:
            print(f"❌ Frontend directory not found: {self.frontend_dir}")
            
        # Scan Backend
        if self.backend_dir.exists():
            print(f"\n🔍 SCANNING BACKEND: {self.backend_dir}")
            self.results['backend'] = self.scan_directory(self.backend_dir, 'backend')
        else:
            print(f"❌ Backend directory not found: {self.backend_dir}")
            
        self.generate_comprehensive_report()
        return self.results
    
    def scan_directory(self, directory: Path, scan_type: str) -> Dict:
        """Scan directory for user-facing strings."""
        results = {}
        
        # Get appropriate file extensions
        if scan_type == 'frontend':
            extensions = ['*.tsx', '*.ts', '*.jsx', '*.js']
        else:  # backend
            extensions = ['*.py']
            
        files = []
        for ext in extensions:
            files.extend(directory.rglob(ext))
            
        # Filter out excluded directories
        files = [f for f in files if not any(excl in str(f) for excl in self.exclude_dirs)]
        
        print(f"📄 Found {len(files)} files to scan")
        
        for file_path in files:
            file_results = self.scan_file(file_path, scan_type)
            if file_results['hardcoded_strings']:
                rel_path = str(file_path.relative_to(Path.cwd()))
                results[rel_path] = file_results
                
        return results
    
    def scan_file(self, file_path: Path, scan_type: str) -> Dict:
        """Scan individual file for hardcoded strings."""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
        except Exception as e:
            return {'error': str(e), 'hardcoded_strings': []}
            
        # Check if file already uses translation
        if scan_type == 'frontend':
            uses_translation = 'useTranslation' in content and 't(' in content
        else:  # backend
            uses_translation = '_(' in content or 'gettext' in content
        
        hardcoded_strings = []
        lines = content.split('\n')
        
        # Get appropriate patterns for file type
        patterns = self.get_patterns(scan_type)
        
        for line_num, line in enumerate(lines, 1):
            # Skip technical lines
            if self.should_skip_line(line, scan_type):
                continue
                
            # Skip if already translated
            if uses_translation and ('t(' in line or '_(' in line):
                continue
                
            for pattern, category in patterns:
                matches = re.finditer(pattern, line, re.IGNORECASE)
                for match in matches:
                    text = match.group(1).strip()
                    if self.is_user_facing_text(text, scan_type):
                        hardcoded_strings.append({
                            'line': line_num,
                            'text': text,
                            'category': category,
                            'context': line.strip()[:100],
                            'suggested_key': self.suggest_translation_key(text, category),
                            'file_type': scan_type
                        })
        
        return {
            'uses_translation': uses_translation,
            'hardcoded_strings': hardcoded_strings,
            'total_lines': len(lines),
            'file_type': scan_type
        }
    
    def get_patterns(self, scan_type: str) -> List[Tuple[str, str]]:
        """Get regex patterns based on file type."""
        if scan_type == 'frontend':
            return [
                # React/JSX patterns
                (r'>\s*([A-Z][a-zA-Z\s]{3,})\s*<', 'jsx_content'),
                (r'placeholder="([^"]*)"', 'placeholder'),
                (r'title="([^"]*)"', 'title'),
                (r'aria-label="([^"]*)"', 'aria_label'),
                (r'alt="([^"]*)"', 'alt_text'),
                (r'"([A-Z][a-zA-Z\s]{4,})"', 'string_literal'),
                (r"'([A-Z][a-zA-Z\s]{4,})'", 'string_literal_single'),
                (r'message:\s*"([^"]*)"', 'message'),
                (r'error:\s*"([^"]*)"', 'error_message'),
                (r'success:\s*"([^"]*)"', 'success_message'),
                (r'label:\s*"([^"]*)"', 'label'),
                (r'text:\s*"([^"]*)"', 'text_prop'),
            ]
        else:  # backend
            return [
                # Python patterns
                (r'"([A-Z][a-zA-Z\s]{4,})"', 'string_literal'),
                (r"'([A-Z][a-zA-Z\s]{4,})'", 'string_literal_single'),
                (r'message=\s*"([^"]*)"', 'message'),
                (r'detail=\s*"([^"]*)"', 'detail'),
                (r'description=\s*"([^"]*)"', 'description'),
                (r'title=\s*"([^"]*)"', 'title'),
                (r'raise\s+\w+\(\s*"([^"]*)"', 'exception_message'),
                (r'return\s+.*"([A-Z][^"]*)"', 'return_message'),
                (r'HTTPException\([^)]*detail=\s*"([^"]*)"', 'http_exception'),
            ]
    
    def should_skip_line(self, line: str, scan_type: str) -> bool:
        """Check if line should be skipped."""
        common_skip = [
            r'^\s*//',  # Comments
            r'^\s*#',   # Python comments
            r'^\s*import\s',  # Imports
            r'^\s*from\s',    # Python imports
            r'^\s*export\s',  # Exports
            r'data-testid',   # Test IDs
            r'className',     # CSS classes
            r'console\.',     # Console logs
            r'href=',         # URLs
            r'src=',          # Image sources
            r'\.log\(',       # Logging
        ]
        
        if scan_type == 'backend':
            common_skip.extend([
                r'logger\.',      # Logger calls
                r'print\(',       # Print statements
                r'^\s*"""',       # Docstrings
                r'^\s*\'\'\'',    # Docstrings
            ])
        
        return any(re.search(pattern, line) for pattern in common_skip)
    
    def is_user_facing_text(self, text: str, scan_type: str) -> bool:
        """Determine if text is user-facing and needs translation."""
        # Skip very short text
        if len(text) < 3:
            return False
            
        # Skip technical terms
        technical_terms = {
            'API', 'URL', 'HTTP', 'JSON', 'XML', 'CSS', 'HTML', 'JS', 'TS',
            'React', 'Node', 'npm', 'yarn', 'git', 'GitHub', 'localhost',
            'undefined', 'null', 'true', 'false', 'console', 'window',
            'document', 'process', 'Buffer', 'Promise', 'Array', 'Object',
            'GET', 'POST', 'PUT', 'DELETE', 'PATCH', 'HEAD', 'OPTIONS'
        }
        
        if text in technical_terms:
            return False
            
        # Skip file paths and technical strings
        if any(char in text for char in ['/', '\\', '.', '_']) and len(text.split()) == 1:
            return False
            
        # Skip single technical words
        if len(text.split()) == 1 and text.lower() in [
            'error', 'success', 'info', 'warning', 'debug', 'trace',
            'status', 'code', 'data', 'response', 'request'
        ]:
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
            'jsx_content': 'content',
            'placeholder': 'placeholders',
            'error_message': 'errors',
            'success_message': 'success',
            'message': 'messages',
            'title': 'titles',
            'label': 'labels',
            'string_literal': 'general',
            'exception_message': 'errors',
            'http_exception': 'errors',
            'detail': 'details',
            'description': 'descriptions'
        }
        
        prefix = category_prefixes.get(category, 'general')
        return f"{prefix}.{key}"
    
    def generate_comprehensive_report(self):
        """Generate comprehensive DevOps report."""
        print("\n" + "=" * 60)
        print("📊 DEVOPS COMPREHENSIVE TRANSLATION REPORT")
        print("=" * 60)
        
        frontend_total = sum(len(data['hardcoded_strings']) for data in self.results['frontend'].values())
        backend_total = sum(len(data['hardcoded_strings']) for data in self.results['backend'].values())
        total_strings = frontend_total + backend_total
        
        print(f"🎯 FRONTEND STRINGS: {frontend_total}")
        print(f"🎯 BACKEND STRINGS: {backend_total}")
        print(f"🎯 TOTAL STRINGS: {total_strings}")
        
        if total_strings == 0:
            print("\n✅ PERFECT! All code properly uses translation keys!")
            return
            
        print(f"\n📋 PRIORITY FIXES NEEDED:")
        print("-" * 40)
        
        # Show top priority files
        all_files = {}
        all_files.update(self.results['frontend'])
        all_files.update(self.results['backend'])
        
        # Sort by number of hardcoded strings
        sorted_files = sorted(all_files.items(), 
                            key=lambda x: len(x[1]['hardcoded_strings']), 
                            reverse=True)
        
        for file_path, data in sorted_files[:10]:  # Top 10
            strings = data['hardcoded_strings']
            file_type = data['file_type']
            print(f"\n📄 {file_path} ({file_type.upper()})")
            print(f"   Hardcoded strings: {len(strings)}")
            print(f"   Uses translation: {'✅' if data['uses_translation'] else '❌'}")
            
            for item in strings[:3]:  # Show first 3
                print(f"   Line {item['line']}: '{item['text']}'")
                print(f"      Key: {item['suggested_key']}")
                
        print(f"\n🎯 DEVOPS ACTION PLAN:")
        print(f"1. Add translation infrastructure to files missing it")
        print(f"2. Add {total_strings} translation keys to translation files")
        print(f"3. Replace hardcoded strings with translation calls")
        print(f"4. Test both frontend and backend translations")

if __name__ == "__main__":
    scanner = DevOpsComprehensiveScanner()
    results = scanner.scan_comprehensive()
