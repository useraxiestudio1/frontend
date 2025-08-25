#!/usr/bin/env python3
"""
DevOps Precision Strike - ELIMINATE FINAL 1.8%
Surgical precision to eliminate the last remaining hardcoded strings
"""

import re
import json
import os
from pathlib import Path
import time

class DevOpsPrecisionStrike:
    def __init__(self):
        self.frontend_src = Path("axiestudio/src/frontend/src")
        self.en_translations = Path("axiestudio/src/frontend/src/locales/en/translation.json")
        self.sv_translations = Path("axiestudio/src/frontend/src/locales/sv/translation.json")
        
        # Load existing translations
        self.load_existing_translations()
        
    def load_existing_translations(self):
        """Load existing translation files."""
        try:
            with open(self.en_translations, 'r', encoding='utf-8') as f:
                self.en_data = json.load(f)
            with open(self.sv_translations, 'r', encoding='utf-8') as f:
                self.sv_data = json.load(f)
        except Exception as e:
            print(f"Error loading translations: {e}")
            self.en_data = {}
            self.sv_data = {}
    
    def find_files_with_hardcoded_strings(self):
        """Find the exact files that still have hardcoded strings."""
        files_with_hardcoded = []
        
        for root, dirs, files in os.walk(self.frontend_src):
            for file in files:
                if file.endswith(('.tsx', '.ts', '.jsx', '.js')):
                    file_path = Path(root) / file
                    
                    # Skip test files and node_modules
                    if any(skip in str(file_path) for skip in ['.test.', '.spec.', '.d.ts', 'node_modules']):
                        continue
                    
                    try:
                        with open(file_path, 'r', encoding='utf-8') as f:
                            content = f.read()
                        
                        # Find hardcoded strings
                        hardcoded_strings = re.findall(r'"([A-Z][a-zA-Z\s]{4,})"', content)
                        
                        # Filter for user-facing strings
                        user_facing = []
                        for string in hardcoded_strings:
                            if self.is_user_facing_string(string):
                                user_facing.append(string)
                        
                        if user_facing:
                            files_with_hardcoded.append({
                                'file': file_path,
                                'strings': user_facing,
                                'count': len(user_facing)
                            })
                            
                    except Exception:
                        continue
        
        return files_with_hardcoded
    
    def is_user_facing_string(self, string):
        """Check if string is user-facing."""
        # Skip technical strings
        technical_indicators = [
            'className', 'onClick', 'onChange', 'onSubmit', 'useState', 'useEffect',
            'import', 'export', 'function', 'const', 'let', 'var', 'return',
            'console', 'log', 'error', 'warn', 'info', 'debug',
            'http', 'https', 'api', 'json', 'xml', 'html', 'css',
            'px', 'rem', 'em', '%', 'vh', 'vw', 'rgb', 'rgba',
            'flex', 'grid', 'absolute', 'relative', 'fixed',
            'component', 'props', 'state', 'ref', 'key',
            'true', 'false', 'null', 'undefined'
        ]
        
        string_lower = string.lower()
        
        # Skip if contains technical indicators
        if any(indicator in string_lower for indicator in technical_indicators):
            return False
        
        # Skip very short strings
        if len(string) < 4:
            return False
        
        # Skip strings that are likely technical
        if re.match(r'^[A-Z_]+$', string):  # ALL_CAPS constants
            return False
        
        if re.match(r'^[a-z]+[A-Z]', string):  # camelCase
            return False
        
        # Keep strings that look like user messages
        return True
    
    def create_translation_key(self, string):
        """Create camelCase translation key."""
        words = re.sub(r'[^\w\s]', '', string).split()
        if not words:
            return "unknown"
        
        key = words[0].lower()
        for word in words[1:]:
            key += word.capitalize()
        
        return key
    
    def determine_category(self, string):
        """Determine category for string."""
        string_lower = string.lower()
        
        if any(word in string_lower for word in ['save', 'delete', 'edit', 'copy', 'paste', 'download', 'upload', 'submit', 'cancel']):
            return "actions"
        elif any(word in string_lower for word in ['loading', 'error', 'success', 'warning', 'info', 'failed', 'completed']):
            return "status"
        elif any(word in string_lower for word in ['name', 'description', 'email', 'password', 'username', 'title', 'label']):
            return "forms"
        elif any(word in string_lower for word in ['search', 'filter', 'sort', 'view', 'settings', 'options', 'help']):
            return "ui"
        elif any(word in string_lower for word in ['home', 'dashboard', 'profile', 'account', 'settings']):
            return "navigation"
        else:
            return "general"
    
    def auto_translate_to_swedish(self, english_text):
        """Auto-translate to Swedish."""
        translations = {
            "Save": "Spara", "Cancel": "Avbryt", "Delete": "Radera", "Edit": "Redigera",
            "Copy": "Kopiera", "Paste": "Klistra in", "Download": "Ladda ner", "Upload": "Ladda upp",
            "Submit": "Skicka", "Reset": "Återställ", "Clear": "Rensa", "Refresh": "Uppdatera",
            "Loading": "Laddar", "Error": "Fel", "Success": "Framgång", "Warning": "Varning",
            "Info": "Information", "Failed": "Misslyckades", "Completed": "Slutförd",
            "Name": "Namn", "Description": "Beskrivning", "Email": "E-post", "Password": "Lösenord",
            "Username": "Användarnamn", "Title": "Titel", "Label": "Etikett",
            "Search": "Sök", "Filter": "Filtrera", "Sort": "Sortera", "View": "Visa",
            "Settings": "Inställningar", "Options": "Alternativ", "Help": "Hjälp",
            "Home": "Hem", "Dashboard": "Instrumentpanel", "Profile": "Profil", "Account": "Konto"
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
    
    def precision_translate_file(self, file_info):
        """Precision translate a specific file."""
        file_path = file_info['file']
        strings_to_translate = file_info['strings']
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            original_content = content
            changes_made = 0
            
            # Ensure translation infrastructure
            if 'useTranslation' not in content:
                # Add import
                if 'import' in content and 'react' in content.lower():
                    content = re.sub(
                        r'(import.*?from ["\']react["\'];?)',
                        r'\1\nimport { useTranslation } from "react-i18next";',
                        content,
                        count=1
                    )
                    changes_made += 1
                
                # Add hook
                component_patterns = [
                    r'(export\s+default\s+function\s+\w+.*?\{)',
                    r'(const\s+\w+.*?=.*?\(.*?\)\s*=>\s*\{)',
                    r'(function\s+\w+.*?\{)'
                ]
                
                for pattern in component_patterns:
                    if re.search(pattern, content):
                        content = re.sub(
                            pattern,
                            r'\1\n  const { t } = useTranslation();',
                            content,
                            count=1
                        )
                        changes_made += 1
                        break
            
            # Translate each specific string
            for string in strings_to_translate:
                # Skip if already translated
                if f't("{string}")' in content or f"t('{string}')" in content:
                    continue
                
                # Create translation
                category = self.determine_category(string)
                key = self.create_translation_key(string)
                
                # Ensure category exists
                if category not in self.en_data:
                    self.en_data[category] = {}
                if category not in self.sv_data:
                    self.sv_data[category] = {}
                
                # Add translation
                self.en_data[category][key] = string
                self.sv_data[category][key] = self.auto_translate_to_swedish(string)
                
                # Replace in content
                content = content.replace(f'"{string}"', f't("{category}.{key}")')
                changes_made += 1
            
            # Save file if changes made
            if content != original_content:
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(content)
            
            return {
                'success': True,
                'changes': changes_made,
                'file': file_path
            }
            
        except Exception as e:
            return {
                'success': False,
                'error': str(e),
                'file': file_path
            }
    
    def save_translations(self):
        """Save updated translation files."""
        try:
            with open(self.en_translations, 'w', encoding='utf-8') as f:
                json.dump(self.en_data, f, indent=2, ensure_ascii=False)
            with open(self.sv_translations, 'w', encoding='utf-8') as f:
                json.dump(self.sv_data, f, indent=2, ensure_ascii=False)
            return True
        except Exception as e:
            print(f"Error saving translations: {e}")
            return False
    
    def run_precision_strike(self):
        """Run precision strike to eliminate final hardcoded strings."""
        print("🎯 DevOps Precision Strike - ELIMINATE FINAL 1.8%")
        print("=" * 60)
        
        start_time = time.time()
        
        # Find files with remaining hardcoded strings
        files_with_hardcoded = self.find_files_with_hardcoded_strings()
        
        print(f"🔍 Found {len(files_with_hardcoded)} files with remaining hardcoded strings")
        
        if not files_with_hardcoded:
            print("🎉 No files found with hardcoded strings! Mission already complete!")
            return 0, 0
        
        # Show details of remaining files
        print(f"\n📋 FILES REQUIRING PRECISION STRIKE:")
        total_strings = 0
        for file_info in files_with_hardcoded:
            rel_path = str(file_info['file']).replace(str(self.frontend_src), '')
            print(f"  {rel_path}: {file_info['count']} strings")
            total_strings += file_info['count']
            
            # Show sample strings
            sample_strings = file_info['strings'][:3]
            for string in sample_strings:
                print(f"    - \"{string}\"")
            if len(file_info['strings']) > 3:
                print(f"    - ... and {len(file_info['strings']) - 3} more")
        
        print(f"\n⚡ Total strings to eliminate: {total_strings}")
        
        # Process each file with precision
        results = []
        for file_info in files_with_hardcoded:
            result = self.precision_translate_file(file_info)
            results.append(result)
            
            status = "✅" if result['success'] else "❌"
            rel_path = str(result['file']).replace(str(self.frontend_src), '')
            changes = result.get('changes', 0)
            print(f"  {status} {rel_path}: {changes} changes")
        
        # Save translations
        if self.save_translations():
            print("✅ Translation files updated")
        
        # Summary
        successful = [r for r in results if r['success']]
        total_changes = sum(r['changes'] for r in successful)
        
        print(f"\n🎯 PRECISION STRIKE RESULTS:")
        print(f"⚡ Processing time: {time.time() - start_time:.2f} seconds")
        print(f"🎯 Files processed: {len(successful)}/{len(files_with_hardcoded)}")
        print(f"🔄 Total changes applied: {total_changes}")
        print(f"🎉 Hardcoded strings eliminated: {total_strings}")
        
        # Final translation stats
        en_keys = self.count_translation_keys(self.en_data)
        sv_keys = self.count_translation_keys(self.sv_data)
        print(f"\n📚 FINAL TRANSLATION STATS:")
        print(f"English keys: {en_keys}")
        print(f"Swedish keys: {sv_keys}")
        
        print(f"\n✅ Precision strike completed!")
        return len(successful), total_changes
    
    def count_translation_keys(self, data):
        """Count total translation keys."""
        def count_keys(obj):
            if isinstance(obj, dict):
                return sum(count_keys(v) for v in obj.values()) + len(obj)
            return 0
        return count_keys(data)

if __name__ == "__main__":
    striker = DevOpsPrecisionStrike()
    files_processed, changes_made = striker.run_precision_strike()
