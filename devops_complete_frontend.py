#!/usr/bin/env python3
"""
DevOps Complete Frontend Translator - MAXIMUM EFFICIENCY
Processes ALL remaining frontend files with intelligent REDO vs MODIFY decisions
"""

import re
import json
import os
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import time

class DevOpsCompleteFrontend:
    def __init__(self):
        self.frontend_src = Path("axiestudio/src/frontend/src")
        self.en_translations = Path("axiestudio/src/frontend/src/locales/en/translation.json")
        self.sv_translations = Path("axiestudio/src/frontend/src/locales/sv/translation.json")
        
        # Load existing translations
        self.load_existing_translations()
        
        # High-impact directories to prioritize
        self.priority_dirs = [
            "pages",
            "components/common",
            "components/core", 
            "modals",
            "components/ui"
        ]
        
        # ULTRA-FAST translation patterns
        self.ultra_fast_patterns = {
            # Common UI strings
            r'"Loading\.\.\."': 't("status.loading")',
            r'"Error"(?!\w)': 't("status.error")',
            r'"Success"(?!\w)': 't("status.success")',
            r'"Warning"(?!\w)': 't("status.warning")',
            r'"Info"(?!\w)': 't("status.info")',
            
            # Actions
            r'"Save"(?!\w)': 't("actions.save")',
            r'"Cancel"(?!\w)': 't("actions.cancel")',
            r'"Delete"(?!\w)': 't("actions.delete")',
            r'"Edit"(?!\w)': 't("actions.edit")',
            r'"Copy"(?!\w)': 't("actions.copy")',
            r'"Paste"(?!\w)': 't("actions.paste")',
            r'"Download"(?!\w)': 't("actions.download")',
            r'"Upload"(?!\w)': 't("actions.upload")',
            r'"Submit"(?!\w)': 't("actions.submit")',
            r'"Reset"(?!\w)': 't("actions.reset")',
            r'"Clear"(?!\w)': 't("actions.clear")',
            r'"Refresh"(?!\w)': 't("actions.refresh")',
            r'"Update"(?!\w)': 't("actions.update")',
            r'"Create"(?!\w)': 't("actions.create")',
            r'"Remove"(?!\w)': 't("actions.remove")',
            r'"Add"(?!\w)': 't("actions.add")',
            
            # Forms
            r'"Name"(?!\w)': 't("forms.name")',
            r'"Description"(?!\w)': 't("forms.description")',
            r'"Email"(?!\w)': 't("forms.email")',
            r'"Password"(?!\w)': 't("forms.password")',
            r'"Username"(?!\w)': 't("forms.username")',
            r'"Required"(?!\w)': 't("forms.required")',
            r'"Optional"(?!\w)': 't("forms.optional")',
            
            # Common placeholders
            r'placeholder="Search\.\.\."': 'placeholder={t("placeholders.search")}',
            r'placeholder="Type here\.\.\."': 'placeholder={t("placeholders.typeHere")}',
            r'placeholder="Enter name\.\.\."': 'placeholder={t("placeholders.enterName")}',
            r'placeholder="Enter description\.\.\."': 'placeholder={t("placeholders.enterDescription")}',
            r'placeholder="Type something\.\.\."': 'placeholder={t("placeholders.typeSomething")}',
            
            # Common titles and labels
            r'title="([^"]{4,})"': r'title={t("tooltips.\1")}',
            r'aria-label="([^"]{4,})"': r'aria-label={t("accessibility.\1")}',
        }
        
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
    
    def analyze_file_for_strategy(self, file_path):
        """Analyze file to determine REDO vs MODIFY strategy."""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Count hardcoded strings
            hardcoded_strings = re.findall(r'"[A-Z][a-zA-Z\s]{4,}"', content)
            hardcoded_count = len(hardcoded_strings)
            
            # Count placeholders and attributes
            placeholders = len(re.findall(r'placeholder="[^"]{4,}"', content))
            titles = len(re.findall(r'title="[^"]{4,}"', content))
            aria_labels = len(re.findall(r'aria-label="[^"]{4,}"', content))
            
            total_user_strings = hardcoded_count + placeholders + titles + aria_labels
            file_size = len(content)
            
            # Check if already has translation
            has_translation = 'useTranslation' in content
            
            # Decision matrix
            if total_user_strings > 20 or file_size > 15000:
                return "REDO", total_user_strings
            elif total_user_strings > 10:
                return "HEAVY_MODIFY", total_user_strings
            elif total_user_strings > 3:
                return "LIGHT_MODIFY", total_user_strings
            elif total_user_strings > 0:
                return "MINIMAL_MODIFY", total_user_strings
            else:
                return "SKIP", 0
                
        except Exception:
            return "ERROR", 0
    
    def add_translation_infrastructure(self, content):
        """Add translation import and hook efficiently."""
        if 'useTranslation' in content:
            return content, False
        
        changes_made = False
        
        # Add import after React imports
        if 'import' in content and 'react' in content.lower():
            content = re.sub(
                r'(import.*?from ["\']react["\'];?)',
                r'\1\nimport { useTranslation } from "react-i18next";',
                content,
                count=1
            )
            changes_made = True
        
        # Add hook to component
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
                changes_made = True
                break
        
        return content, changes_made
    
    def apply_ultra_fast_translations(self, content):
        """Apply ultra-fast translation patterns."""
        changes = 0
        for pattern, replacement in self.ultra_fast_patterns.items():
            if re.search(pattern, content):
                content = re.sub(pattern, replacement, content)
                changes += 1
        return content, changes
    
    def process_remaining_hardcoded_strings(self, content):
        """Process any remaining hardcoded strings."""
        changes = 0
        
        # Find remaining hardcoded strings
        hardcoded_strings = re.findall(r'"([A-Z][a-zA-Z\s]{4,})"', content)
        
        for string in hardcoded_strings:
            # Skip if already translated
            if f't("{string}")' in content or f"t('{string}')" in content:
                continue
            
            # Create translation key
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
            changes += 1
        
        return content, changes
    
    def determine_category(self, string):
        """Determine category for a string."""
        string_lower = string.lower()
        
        if any(word in string_lower for word in ['save', 'delete', 'edit', 'copy', 'paste', 'download']):
            return "actions"
        elif any(word in string_lower for word in ['loading', 'error', 'success', 'warning', 'info']):
            return "status"
        elif any(word in string_lower for word in ['name', 'description', 'email', 'password', 'username']):
            return "forms"
        elif any(word in string_lower for word in ['search', 'filter', 'sort', 'view', 'settings']):
            return "ui"
        else:
            return "general"
    
    def create_translation_key(self, string):
        """Create camelCase translation key."""
        words = re.sub(r'[^\w\s]', '', string).split()
        if not words:
            return "unknown"
        
        key = words[0].lower()
        for word in words[1:]:
            key += word.capitalize()
        
        return key
    
    def auto_translate_to_swedish(self, english_text):
        """Auto-translate to Swedish."""
        translations = {
            "Save": "Spara", "Cancel": "Avbryt", "Delete": "Radera", "Edit": "Redigera",
            "Copy": "Kopiera", "Paste": "Klistra in", "Download": "Ladda ner", "Upload": "Ladda upp",
            "Submit": "Skicka", "Reset": "Återställ", "Clear": "Rensa", "Refresh": "Uppdatera",
            "Update": "Uppdatera", "Create": "Skapa", "Remove": "Ta bort", "Add": "Lägg till",
            "Loading": "Laddar", "Error": "Fel", "Success": "Framgång", "Warning": "Varning",
            "Info": "Information", "Name": "Namn", "Description": "Beskrivning", "Email": "E-post",
            "Password": "Lösenord", "Username": "Användarnamn", "Required": "Obligatorisk",
            "Optional": "Valfri", "Search": "Sök", "Filter": "Filtrera", "Sort": "Sortera",
            "View": "Visa", "Settings": "Inställningar"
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
    
    def process_file_ultra_efficient(self, file_path):
        """Process a single file with maximum efficiency."""
        try:
            start_time = time.time()
            
            # Analyze strategy
            strategy, user_strings_count = self.analyze_file_for_strategy(file_path)
            
            if strategy == "SKIP":
                return {
                    'file': file_path,
                    'strategy': strategy,
                    'success': True,
                    'changes': 0,
                    'time': time.time() - start_time
                }
            
            # Read file
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            original_content = content
            total_changes = 0
            
            # Add translation infrastructure
            content, infra_added = self.add_translation_infrastructure(content)
            if infra_added:
                total_changes += 1
            
            # Apply ultra-fast patterns
            content, fast_changes = self.apply_ultra_fast_translations(content)
            total_changes += fast_changes
            
            # Process remaining strings
            content, remaining_changes = self.process_remaining_hardcoded_strings(content)
            total_changes += remaining_changes
            
            # Write back if changes made
            if content != original_content:
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(content)
            
            return {
                'file': file_path,
                'strategy': strategy,
                'success': True,
                'changes': total_changes,
                'user_strings': user_strings_count,
                'time': time.time() - start_time
            }
            
        except Exception as e:
            return {
                'file': file_path,
                'strategy': 'ERROR',
                'success': False,
                'changes': 0,
                'time': time.time() - start_time,
                'error': str(e)
            }
    
    def get_all_frontend_files(self):
        """Get all frontend files prioritized by impact."""
        all_files = []
        
        # Get files from priority directories first
        for priority_dir in self.priority_dirs:
            dir_path = self.frontend_src / priority_dir
            if dir_path.exists():
                for root, dirs, files in os.walk(dir_path):
                    for file in files:
                        if file.endswith(('.tsx', '.ts', '.jsx', '.js')):
                            file_path = Path(root) / file
                            
                            # Skip test files and type definitions
                            if any(skip in str(file_path) for skip in ['.test.', '.spec.', '.d.ts', 'node_modules']):
                                continue
                            
                            all_files.append(file_path)
        
        return all_files
    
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
    
    def run_complete_frontend_translation(self):
        """Run complete frontend translation with maximum efficiency."""
        print("🚀 DevOps Complete Frontend Translator - MAXIMUM EFFICIENCY")
        print("=" * 60)
        
        start_time = time.time()
        
        # Get all files
        all_files = self.get_all_frontend_files()
        print(f"📁 Total files to process: {len(all_files)}")
        
        # Process files in parallel batches
        results = []
        batch_size = 20
        
        for i in range(0, len(all_files), batch_size):
            batch = all_files[i:i+batch_size]
            
            with ThreadPoolExecutor(max_workers=6) as executor:
                batch_results = list(executor.map(self.process_file_ultra_efficient, batch))
                results.extend(batch_results)
            
            # Progress update
            processed = min(i + batch_size, len(all_files))
            print(f"⚡ Processed {processed}/{len(all_files)} files...")
        
        # Save translations
        if self.save_translations():
            print("✅ Translation files updated")
        
        # Analyze results
        successful = [r for r in results if r['success']]
        failed = [r for r in results if not r['success']]
        total_changes = sum(r['changes'] for r in successful)
        
        # Summary
        total_time = time.time() - start_time
        print(f"\n📊 COMPLETE FRONTEND RESULTS:")
        print(f"⚡ Total time: {total_time:.2f} seconds")
        print(f"✅ Files processed successfully: {len(successful)}")
        print(f"❌ Files with errors: {len(failed)}")
        print(f"🔄 Total changes applied: {total_changes}")
        print(f"🚀 Processing speed: {len(all_files)/total_time:.1f} files/second")
        
        # Strategy breakdown
        strategies = {}
        for result in successful:
            strategy = result['strategy']
            strategies[strategy] = strategies.get(strategy, 0) + 1
        
        print(f"\n🎯 STRATEGY BREAKDOWN:")
        for strategy, count in strategies.items():
            print(f"  {strategy}: {count} files")
        
        # Top impact files
        print(f"\n🏆 TOP IMPACT FILES:")
        top_files = sorted(successful, key=lambda x: x['changes'], reverse=True)[:10]
        for result in top_files:
            rel_path = str(result['file']).replace(str(self.frontend_src), '')
            print(f"  {rel_path}: {result['changes']} changes ({result['strategy']})")
        
        # Translation stats
        en_keys = self.count_translation_keys(self.en_data)
        sv_keys = self.count_translation_keys(self.sv_data)
        print(f"\n📚 TRANSLATION STATS:")
        print(f"English keys: {en_keys}")
        print(f"Swedish keys: {sv_keys}")
        
        print(f"\n✅ Complete frontend translation finished!")
        return len(successful), total_changes
    
    def count_translation_keys(self, data):
        """Count total translation keys."""
        def count_keys(obj):
            if isinstance(obj, dict):
                return sum(count_keys(v) for v in obj.values()) + len(obj)
            return 0
        return count_keys(data)

if __name__ == "__main__":
    translator = DevOpsCompleteFrontend()
    files_processed, changes_made = translator.run_complete_frontend_translation()
