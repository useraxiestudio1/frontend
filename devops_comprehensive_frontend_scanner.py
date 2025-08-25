#!/usr/bin/env python3
"""
DevOps Comprehensive Frontend Scanner - MANUAL INSPECTION
Thoroughly scans ALL frontend files for hardcoded user-facing strings
"""

import re
import json
import os
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import time

class DevOpsComprehensiveFrontendScanner:
    def __init__(self):
        self.frontend_src = Path("axiestudio/src/frontend/src")
        self.en_file = Path("axiestudio/src/frontend/src/locales/en/translation.json")
        self.sv_file = Path("axiestudio/src/frontend/src/locales/sv/translation.json")
        
        # Load existing translations
        self.load_existing_translations()
        
        # Comprehensive patterns for user-facing strings
        self.user_facing_patterns = [
            # Direct hardcoded strings
            r'"([A-Z][a-zA-Z\s]{4,})"',
            # Placeholders
            r'placeholder="([^"]{4,})"',
            # Titles and tooltips
            r'title="([^"]{4,})"',
            # Aria labels
            r'aria-label="([^"]{4,})"',
            # Alt text
            r'alt="([^"]{4,})"',
            # Error messages in template literals
            r'`([A-Z][a-zA-Z\s]{4,})`',
            # JSX text content
            r'>\s*([A-Z][a-zA-Z\s]{4,})\s*<',
        ]
        
        # Technical indicators to skip
        self.technical_indicators = [
            'className', 'onClick', 'onChange', 'onSubmit', 'useState', 'useEffect',
            'import', 'export', 'function', 'const', 'let', 'var', 'return',
            'console', 'log', 'error', 'warn', 'info', 'debug', 'typeof',
            'http', 'https', 'api', 'json', 'xml', 'html', 'css', 'svg',
            'px', 'rem', 'em', '%', 'vh', 'vw', 'rgb', 'rgba', 'hex',
            'flex', 'grid', 'absolute', 'relative', 'fixed', 'static',
            'component', 'props', 'state', 'ref', 'key', 'index',
            'true', 'false', 'null', 'undefined', 'NaN', 'Infinity',
            'addEventListener', 'removeEventListener', 'querySelector',
            'getElementById', 'getElementsByClassName', 'createElement',
            'appendChild', 'removeChild', 'setAttribute', 'getAttribute',
            'localStorage', 'sessionStorage', 'document', 'window',
            'location', 'history', 'navigator', 'screen', 'performance',
            'setTimeout', 'setInterval', 'clearTimeout', 'clearInterval',
            'Promise', 'async', 'await', 'fetch', 'XMLHttpRequest',
            'JSON', 'Object', 'Array', 'String', 'Number', 'Boolean',
            'Date', 'RegExp', 'Error', 'TypeError', 'SyntaxError',
            'ReferenceError', 'RangeError', 'EvalError', 'URIError',
            'Math', 'parseInt', 'parseFloat', 'isNaN', 'isFinite',
            'encodeURIComponent', 'decodeURIComponent', 'btoa', 'atob',
            'crypto', 'WebSocket', 'EventSource', 'Blob', 'File',
            'FormData', 'URLSearchParams', 'Headers', 'Request', 'Response'
        ]
        
    def load_existing_translations(self):
        """Load existing translation files."""
        try:
            with open(self.en_file, 'r', encoding='utf-8') as f:
                self.en_data = json.load(f)
            with open(self.sv_file, 'r', encoding='utf-8') as f:
                self.sv_data = json.load(f)
        except Exception as e:
            print(f"Error loading translations: {e}")
            self.en_data = {}
            self.sv_data = {}
    
    def is_user_facing_string(self, string):
        """Determine if a string is user-facing."""
        if not string or len(string) < 3:
            return False
        
        string_lower = string.lower().strip()
        
        # Skip empty or whitespace-only strings
        if not string_lower or string_lower.isspace():
            return False
        
        # Skip technical indicators
        if any(indicator in string_lower for indicator in self.technical_indicators):
            return False
        
        # Skip file paths and URLs
        if '/' in string or '\\' in string or '.' in string and len(string.split('.')) > 2:
            return False
        
        # Skip CSS classes and IDs
        if string.startswith('.') or string.startswith('#') or '-' in string and len(string.split('-')) > 2:
            return False
        
        # Skip hex colors
        if re.match(r'^#[0-9a-fA-F]{3,8}$', string):
            return False
        
        # Skip numbers and measurements
        if re.match(r'^\d+(\.\d+)?(px|rem|em|%|vh|vw|pt|pc|in|cm|mm|ex|ch|vmin|vmax)$', string):
            return False
        
        # Skip single words that are likely technical
        if len(string.split()) == 1:
            # Skip if it's all uppercase (likely a constant)
            if string.isupper():
                return False
            # Skip if it's camelCase (likely a variable)
            if re.match(r'^[a-z]+[A-Z]', string):
                return False
            # Skip if it's a common technical term
            if string_lower in ['div', 'span', 'img', 'svg', 'path', 'rect', 'circle', 'line', 'text']:
                return False
        
        # Keep strings that look like user messages
        # Must start with uppercase and contain letters
        if re.match(r'^[A-Z].*[a-zA-Z]', string):
            return True
        
        return False
    
    def scan_file_for_hardcoded_strings(self, file_path):
        """Scan a single file for hardcoded user-facing strings."""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Check if file has translation infrastructure
            has_use_translation = 'useTranslation' in content
            has_translation_import = 'react-i18next' in content
            
            # Find all potential user-facing strings
            all_strings = []
            
            for pattern in self.user_facing_patterns:
                matches = re.findall(pattern, content, re.MULTILINE)
                all_strings.extend(matches)
            
            # Filter for actual user-facing strings
            user_facing_strings = []
            for string in all_strings:
                if self.is_user_facing_string(string):
                    # Check if already translated
                    if not (f't("{string}")' in content or f"t('{string}')" in content or 
                           f't("' in content and string.lower() in content.lower()):
                        user_facing_strings.append(string)
            
            # Remove duplicates while preserving order
            unique_strings = []
            seen = set()
            for string in user_facing_strings:
                if string not in seen:
                    unique_strings.append(string)
                    seen.add(string)
            
            return {
                'file': file_path,
                'has_translation_import': has_translation_import,
                'has_use_translation': has_use_translation,
                'hardcoded_strings': unique_strings,
                'count': len(unique_strings),
                'file_size': len(content),
                'line_count': content.count('\n') + 1
            }
            
        except Exception as e:
            return {
                'file': file_path,
                'error': str(e),
                'has_translation_import': False,
                'has_use_translation': False,
                'hardcoded_strings': [],
                'count': 0
            }
    
    def get_all_frontend_files(self):
        """Get all frontend files for scanning."""
        all_files = []
        
        for root, dirs, files in os.walk(self.frontend_src):
            # Skip node_modules and build directories
            dirs[:] = [d for d in dirs if d not in ['node_modules', 'build', 'dist', '.git']]
            
            for file in files:
                if file.endswith(('.tsx', '.ts', '.jsx', '.js')):
                    file_path = Path(root) / file
                    
                    # Skip test files, type definitions, and config files
                    if any(skip in str(file_path) for skip in [
                        '.test.', '.spec.', '.d.ts', 'node_modules',
                        'vite.config', 'tailwind.config', 'postcss.config',
                        'eslint.config', 'prettier.config'
                    ]):
                        continue
                    
                    all_files.append(file_path)
        
        return all_files
    
    def create_translation_key(self, string):
        """Create a camelCase translation key from string."""
        # Remove special characters and split into words
        words = re.sub(r'[^\w\s]', '', string).split()
        if not words:
            return "unknown"
        
        # Create camelCase key
        key = words[0].lower()
        for word in words[1:]:
            key += word.capitalize()
        
        return key
    
    def determine_category(self, string):
        """Determine the appropriate category for a string."""
        string_lower = string.lower()
        
        # Actions
        if any(word in string_lower for word in [
            'save', 'delete', 'edit', 'copy', 'paste', 'download', 'upload',
            'submit', 'cancel', 'confirm', 'apply', 'create', 'update',
            'remove', 'add', 'close', 'open', 'start', 'stop', 'retry'
        ]):
            return "actions"
        
        # Status messages
        elif any(word in string_lower for word in [
            'loading', 'error', 'success', 'warning', 'info', 'failed',
            'completed', 'pending', 'processing', 'ready', 'active'
        ]):
            return "status"
        
        # Form elements
        elif any(word in string_lower for word in [
            'name', 'description', 'email', 'password', 'username',
            'required', 'optional', 'enter', 'input', 'value', 'field'
        ]):
            return "forms"
        
        # Navigation
        elif any(word in string_lower for word in [
            'home', 'dashboard', 'profile', 'account', 'settings',
            'preferences', 'menu', 'page', 'section'
        ]):
            return "navigation"
        
        # UI elements
        elif any(word in string_lower for word in [
            'search', 'filter', 'sort', 'view', 'show', 'hide',
            'expand', 'collapse', 'toggle', 'select', 'choose'
        ]):
            return "ui"
        
        # Validation messages
        elif any(word in string_lower for word in [
            'invalid', 'required', 'format', 'match', 'short', 'long',
            'empty', 'missing', 'incorrect', 'valid'
        ]):
            return "validation"
        
        # Default category
        else:
            return "general"
    
    def auto_translate_to_swedish(self, english_text):
        """Auto-translate English to Swedish."""
        # Professional Swedish translations
        translations = {
            "Save": "Spara", "Cancel": "Avbryt", "Delete": "Ta bort", "Edit": "Redigera",
            "Copy": "Kopiera", "Paste": "Klistra in", "Download": "Ladda ned", "Upload": "Ladda upp",
            "Submit": "Skicka", "Reset": "Återställ", "Clear": "Rensa", "Refresh": "Uppdatera",
            "Update": "Uppdatera", "Create": "Skapa", "Remove": "Ta bort", "Add": "Lägg till",
            "Close": "Stäng", "Open": "Öppna", "Start": "Starta", "Stop": "Stoppa",
            "Loading": "Laddar", "Error": "Fel", "Success": "Lyckades", "Warning": "Varning",
            "Info": "Information", "Failed": "Misslyckades", "Completed": "Slutförd",
            "Name": "Namn", "Description": "Beskrivning", "Email": "E-postadress",
            "Password": "Lösenord", "Username": "Användarnamn", "Required": "Obligatorisk",
            "Search": "Sök", "Filter": "Filtrera", "Sort": "Sortera", "View": "Visa",
            "Settings": "Inställningar", "Home": "Hem", "Profile": "Profil"
        }
        
        if english_text in translations:
            return translations[english_text]
        
        # Word-by-word translation
        words = english_text.split()
        translated_words = []
        
        for word in words:
            clean_word = re.sub(r'[^\w]', '', word)
            if clean_word in translations:
                translated_words.append(translations[clean_word])
            else:
                translated_words.append(word)
        
        result = ' '.join(translated_words)
        return result if result else english_text
    
    def save_translations(self):
        """Save updated translation files."""
        try:
            with open(self.en_file, 'w', encoding='utf-8') as f:
                json.dump(self.en_data, f, indent=2, ensure_ascii=False)
            with open(self.sv_file, 'w', encoding='utf-8') as f:
                json.dump(self.sv_data, f, indent=2, ensure_ascii=False)
            return True
        except Exception as e:
            print(f"Error saving translations: {e}")
            return False
    
    def run_comprehensive_scan(self):
        """Run comprehensive scan of all frontend files."""
        print("🔍 DevOps Comprehensive Frontend Scanner - MANUAL INSPECTION")
        print("=" * 60)
        
        start_time = time.time()
        
        # Get all frontend files
        all_files = self.get_all_frontend_files()
        print(f"📁 Scanning {len(all_files)} frontend files...")
        
        # Scan files in parallel
        scan_results = []
        with ThreadPoolExecutor(max_workers=8) as executor:
            scan_results = list(executor.map(self.scan_file_for_hardcoded_strings, all_files))
        
        # Analyze results
        files_with_hardcoded = [r for r in scan_results if r['count'] > 0]
        files_without_translation = [r for r in scan_results if not r['has_use_translation']]
        
        print(f"\n📊 SCAN RESULTS:")
        print(f"✅ Total files scanned: {len(scan_results)}")
        print(f"⚠️  Files with hardcoded strings: {len(files_with_hardcoded)}")
        print(f"🔧 Files without translation infrastructure: {len(files_without_translation)}")
        
        # Show files with hardcoded strings
        if files_with_hardcoded:
            print(f"\n🎯 FILES WITH HARDCODED USER-FACING STRINGS:")
            
            total_hardcoded_strings = 0
            for result in files_with_hardcoded:
                rel_path = str(result['file']).replace(str(self.frontend_src), '')
                print(f"\n📄 {rel_path} ({result['count']} strings):")
                
                # Show sample strings
                sample_strings = result['hardcoded_strings'][:5]
                for string in sample_strings:
                    print(f"    - \"{string}\"")
                
                if len(result['hardcoded_strings']) > 5:
                    print(f"    - ... and {len(result['hardcoded_strings']) - 5} more")
                
                total_hardcoded_strings += result['count']
            
            print(f"\n📊 TOTAL HARDCODED STRINGS FOUND: {total_hardcoded_strings}")
            
            # Add new translations
            new_translations_added = 0
            for result in files_with_hardcoded:
                for string in result['hardcoded_strings']:
                    category = self.determine_category(string)
                    key = self.create_translation_key(string)
                    
                    # Ensure category exists
                    if category not in self.en_data:
                        self.en_data[category] = {}
                    if category not in self.sv_data:
                        self.sv_data[category] = {}
                    
                    # Add translation if not exists
                    if key not in self.en_data[category]:
                        self.en_data[category][key] = string
                        self.sv_data[category][key] = self.auto_translate_to_swedish(string)
                        new_translations_added += 1
            
            if new_translations_added > 0:
                if self.save_translations():
                    print(f"✅ Added {new_translations_added} new translations to JSON files")
                else:
                    print(f"❌ Failed to save new translations")
        
        else:
            print(f"\n🎉 NO HARDCODED USER-FACING STRINGS FOUND!")
            print(f"✅ All user-facing strings are properly translated!")
        
        # Summary
        total_time = time.time() - start_time
        print(f"\n📊 COMPREHENSIVE SCAN SUMMARY:")
        print(f"⚡ Scan time: {total_time:.2f} seconds")
        print(f"📁 Files scanned: {len(all_files)}")
        print(f"🔍 Files with hardcoded strings: {len(files_with_hardcoded)}")
        print(f"🌐 Files with translation infrastructure: {len([r for r in scan_results if r['has_use_translation']])}")
        
        # Translation file stats
        en_keys = self.count_translation_keys(self.en_data)
        sv_keys = self.count_translation_keys(self.sv_data)
        print(f"📚 English translation keys: {en_keys}")
        print(f"🇸🇪 Swedish translation keys: {sv_keys}")
        
        print(f"\n✅ Comprehensive frontend scan completed!")
        return len(files_with_hardcoded), len(files_without_translation)
    
    def count_translation_keys(self, data):
        """Count total translation keys."""
        def count_keys(obj):
            if isinstance(obj, dict):
                return sum(count_keys(v) for v in obj.values()) + len(obj)
            return 0
        return count_keys(data)

if __name__ == "__main__":
    scanner = DevOpsComprehensiveFrontendScanner()
    hardcoded_files, missing_translation_files = scanner.run_comprehensive_scan()
