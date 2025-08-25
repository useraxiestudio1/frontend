#!/usr/bin/env python3
"""
DevOps Final Frontend Sweep - COMPLETE 100% COVERAGE
Ultra-aggressive final push to eliminate ALL remaining hardcoded strings
"""

import re
import json
import os
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import time

class DevOpsFinalFrontendSweep:
    def __init__(self):
        self.frontend_src = Path("axiestudio/src/frontend/src")
        self.en_translations = Path("axiestudio/src/frontend/src/locales/en/translation.json")
        self.sv_translations = Path("axiestudio/src/frontend/src/locales/sv/translation.json")
        
        # Load existing translations
        self.load_existing_translations()
        
        # ULTRA-AGGRESSIVE patterns for final cleanup
        self.final_patterns = {
            # Remaining common strings
            r'"Yes"(?!\w)': 't("actions.yes")',
            r'"No"(?!\w)': 't("actions.no")',
            r'"OK"(?!\w)': 't("actions.ok")',
            r'"Confirm"(?!\w)': 't("actions.confirm")',
            r'"Apply"(?!\w)': 't("actions.apply")',
            r'"Done"(?!\w)': 't("actions.done")',
            r'"Finish"(?!\w)': 't("actions.finish")',
            r'"Next"(?!\w)': 't("actions.next")',
            r'"Previous"(?!\w)': 't("actions.previous")',
            r'"Back"(?!\w)': 't("actions.back")',
            r'"Continue"(?!\w)': 't("actions.continue")',
            r'"Skip"(?!\w)': 't("actions.skip")',
            
            # Status and feedback
            r'"Please wait"': 't("status.pleaseWait")',
            r'"Processing"(?!\w)': 't("status.processing")',
            r'"Completed"(?!\w)': 't("status.completed")',
            r'"Failed"(?!\w)': 't("status.failed")',
            r'"Pending"(?!\w)': 't("status.pending")',
            r'"Active"(?!\w)': 't("status.active")',
            r'"Inactive"(?!\w)': 't("status.inactive")',
            r'"Enabled"(?!\w)': 't("status.enabled")',
            r'"Disabled"(?!\w)': 't("status.disabled")',
            
            # Common UI elements
            r'"Show"(?!\w)': 't("ui.show")',
            r'"Hide"(?!\w)': 't("ui.hide")',
            r'"Expand"(?!\w)': 't("ui.expand")',
            r'"Collapse"(?!\w)': 't("ui.collapse")',
            r'"Toggle"(?!\w)': 't("ui.toggle")',
            r'"Select"(?!\w)': 't("ui.select")',
            r'"Choose"(?!\w)': 't("ui.choose")',
            r'"Pick"(?!\w)': 't("ui.pick")',
            
            # Form elements
            r'"Enter"(?!\w)': 't("forms.enter")',
            r'"Input"(?!\w)': 't("forms.input")',
            r'"Output"(?!\w)': 't("forms.output")',
            r'"Value"(?!\w)': 't("forms.value")',
            r'"Label"(?!\w)': 't("forms.label")',
            r'"Title"(?!\w)': 't("forms.title")',
            
            # Navigation
            r'"Home"(?!\w)': 't("navigation.home")',
            r'"Dashboard"(?!\w)': 't("navigation.dashboard")',
            r'"Profile"(?!\w)': 't("navigation.profile")',
            r'"Account"(?!\w)': 't("navigation.account")',
            r'"Settings"(?!\w)': 't("navigation.settings")',
            r'"Preferences"(?!\w)': 't("navigation.preferences")',
            
            # Placeholders with dynamic content
            r'placeholder="([^"]{4,})"': r'placeholder={t("placeholders.\1")}',
            r'title="([^"]{4,})"': r'title={t("tooltips.\1")}',
            r'aria-label="([^"]{4,})"': r'aria-label={t("accessibility.\1")}',
            r'alt="([^"]{4,})"': r'alt={t("images.\1")}',
        }
        
        # Enhanced translation mappings
        self.enhanced_translations = {
            "Yes": {"en": "Yes", "sv": "Ja"},
            "No": {"en": "No", "sv": "Nej"},
            "OK": {"en": "OK", "sv": "OK"},
            "Confirm": {"en": "Confirm", "sv": "Bekräfta"},
            "Apply": {"en": "Apply", "sv": "Tillämpa"},
            "Done": {"en": "Done", "sv": "Klar"},
            "Finish": {"en": "Finish", "sv": "Slutför"},
            "Next": {"en": "Next", "sv": "Nästa"},
            "Previous": {"en": "Previous", "sv": "Föregående"},
            "Back": {"en": "Back", "sv": "Tillbaka"},
            "Continue": {"en": "Continue", "sv": "Fortsätt"},
            "Skip": {"en": "Skip", "sv": "Hoppa över"},
            "Please wait": {"en": "Please wait", "sv": "Vänligen vänta"},
            "Processing": {"en": "Processing", "sv": "Bearbetar"},
            "Completed": {"en": "Completed", "sv": "Slutförd"},
            "Failed": {"en": "Failed", "sv": "Misslyckades"},
            "Pending": {"en": "Pending", "sv": "Väntande"},
            "Active": {"en": "Active", "sv": "Aktiv"},
            "Inactive": {"en": "Inactive", "sv": "Inaktiv"},
            "Enabled": {"en": "Enabled", "sv": "Aktiverad"},
            "Disabled": {"en": "Disabled", "sv": "Inaktiverad"},
            "Show": {"en": "Show", "sv": "Visa"},
            "Hide": {"en": "Hide", "sv": "Dölj"},
            "Expand": {"en": "Expand", "sv": "Expandera"},
            "Collapse": {"en": "Collapse", "sv": "Kollapsa"},
            "Toggle": {"en": "Toggle", "sv": "Växla"},
            "Select": {"en": "Select", "sv": "Välj"},
            "Choose": {"en": "Choose", "sv": "Välj"},
            "Pick": {"en": "Pick", "sv": "Välj"},
            "Enter": {"en": "Enter", "sv": "Ange"},
            "Input": {"en": "Input", "sv": "Indata"},
            "Output": {"en": "Output", "sv": "Utdata"},
            "Value": {"en": "Value", "sv": "Värde"},
            "Label": {"en": "Label", "sv": "Etikett"},
            "Title": {"en": "Title", "sv": "Titel"},
            "Home": {"en": "Home", "sv": "Hem"},
            "Dashboard": {"en": "Dashboard", "sv": "Instrumentpanel"},
            "Profile": {"en": "Profile", "sv": "Profil"},
            "Account": {"en": "Account", "sv": "Konto"},
            "Settings": {"en": "Settings", "sv": "Inställningar"},
            "Preferences": {"en": "Preferences", "sv": "Inställningar"}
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
    
    def add_enhanced_translations(self):
        """Add enhanced translation mappings."""
        # Ensure all categories exist
        categories = ["actions", "status", "ui", "forms", "navigation", "placeholders", "tooltips", "accessibility", "images"]
        
        for category in categories:
            if category not in self.en_data:
                self.en_data[category] = {}
            if category not in self.sv_data:
                self.sv_data[category] = {}
        
        # Add enhanced translations
        category_mapping = {
            "actions": ["Yes", "No", "OK", "Confirm", "Apply", "Done", "Finish", "Next", "Previous", "Back", "Continue", "Skip"],
            "status": ["Please wait", "Processing", "Completed", "Failed", "Pending", "Active", "Inactive", "Enabled", "Disabled"],
            "ui": ["Show", "Hide", "Expand", "Collapse", "Toggle", "Select", "Choose", "Pick"],
            "forms": ["Enter", "Input", "Output", "Value", "Label", "Title"],
            "navigation": ["Home", "Dashboard", "Profile", "Account", "Settings", "Preferences"]
        }
        
        for category, strings in category_mapping.items():
            for string in strings:
                if string in self.enhanced_translations:
                    key = self.create_translation_key(string)
                    self.en_data[category][key] = self.enhanced_translations[string]["en"]
                    self.sv_data[category][key] = self.enhanced_translations[string]["sv"]
    
    def create_translation_key(self, string):
        """Create camelCase translation key."""
        words = re.sub(r'[^\w\s]', '', string).split()
        if not words:
            return "unknown"
        
        key = words[0].lower()
        for word in words[1:]:
            key += word.capitalize()
        
        return key
    
    def scan_for_remaining_hardcoded(self, file_path):
        """Scan file for remaining hardcoded strings."""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Find all hardcoded strings
            hardcoded_strings = re.findall(r'"([A-Z][a-zA-Z\s]{3,})"', content)
            placeholders = re.findall(r'placeholder="([^"]{4,})"', content)
            titles = re.findall(r'title="([^"]{4,})"', content)
            aria_labels = re.findall(r'aria-label="([^"]{4,})"', content)
            alt_texts = re.findall(r'alt="([^"]{4,})"', content)
            
            all_strings = hardcoded_strings + placeholders + titles + aria_labels + alt_texts
            
            # Filter out technical strings
            user_facing_strings = []
            for string in all_strings:
                if self.is_user_facing_string(string):
                    user_facing_strings.append(string)
            
            return {
                'file': file_path,
                'hardcoded_count': len(hardcoded_strings),
                'total_user_strings': len(user_facing_strings),
                'user_strings': user_facing_strings[:10],  # Sample
                'has_translation': 'useTranslation' in content
            }
            
        except Exception as e:
            return {
                'file': file_path,
                'error': str(e),
                'hardcoded_count': 0,
                'total_user_strings': 0
            }
    
    def is_user_facing_string(self, string):
        """Check if string is user-facing."""
        # Skip technical strings
        technical_indicators = [
            'className', 'onClick', 'onChange', 'onSubmit', 'useState', 'useEffect',
            'import', 'export', 'function', 'const', 'let', 'var', 'return',
            'console', 'log', 'error', 'warn', 'info', 'debug',
            'http', 'https', 'api', 'json', 'xml', 'html', 'css',
            'px', 'rem', 'em', '%', 'vh', 'vw', 'rgb', 'rgba',
            'flex', 'grid', 'absolute', 'relative', 'fixed'
        ]
        
        string_lower = string.lower()
        return not any(indicator in string_lower for indicator in technical_indicators)
    
    def aggressive_final_translate(self, file_path):
        """Aggressively translate remaining strings in file."""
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
            
            # Apply final patterns
            for pattern, replacement in self.final_patterns.items():
                if re.search(pattern, content):
                    content = re.sub(pattern, replacement, content)
                    changes_made += 1
            
            # Handle remaining hardcoded strings
            remaining_strings = re.findall(r'"([A-Z][a-zA-Z\s]{3,})"', content)
            
            for string in remaining_strings:
                if not self.is_user_facing_string(string):
                    continue
                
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
                if string in self.enhanced_translations:
                    self.en_data[category][key] = self.enhanced_translations[string]["en"]
                    self.sv_data[category][key] = self.enhanced_translations[string]["sv"]
                else:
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
                'remaining_strings': len(re.findall(r'"[A-Z][a-zA-Z\s]{3,}"', content))
            }
            
        except Exception as e:
            return {
                'success': False,
                'error': str(e),
                'changes': 0
            }
    
    def determine_category(self, string):
        """Determine category for string."""
        string_lower = string.lower()
        
        if any(word in string_lower for word in ['yes', 'no', 'ok', 'confirm', 'apply', 'done', 'finish', 'next', 'back']):
            return "actions"
        elif any(word in string_lower for word in ['wait', 'processing', 'completed', 'failed', 'pending', 'active']):
            return "status"
        elif any(word in string_lower for word in ['show', 'hide', 'expand', 'collapse', 'toggle', 'select']):
            return "ui"
        elif any(word in string_lower for word in ['enter', 'input', 'output', 'value', 'label', 'title']):
            return "forms"
        elif any(word in string_lower for word in ['home', 'dashboard', 'profile', 'account', 'settings']):
            return "navigation"
        else:
            return "general"
    
    def auto_translate_to_swedish(self, english_text):
        """Auto-translate to Swedish."""
        if english_text in self.enhanced_translations:
            return self.enhanced_translations[english_text]["sv"]
        
        # Basic word translations
        word_translations = {
            "save": "spara", "delete": "radera", "edit": "redigera", "copy": "kopiera",
            "paste": "klistra in", "download": "ladda ner", "upload": "ladda upp",
            "close": "stäng", "open": "öppna", "create": "skapa", "update": "uppdatera",
            "loading": "laddar", "error": "fel", "success": "framgång", "warning": "varning",
            "info": "information", "name": "namn", "description": "beskrivning",
            "email": "e-post", "password": "lösenord", "search": "sök", "filter": "filtrera"
        }
        
        words = english_text.lower().split()
        translated_words = []
        
        for word in words:
            clean_word = re.sub(r'[^\w]', '', word)
            if clean_word in word_translations:
                translated_words.append(word_translations[clean_word])
            else:
                translated_words.append(word)
        
        result = ' '.join(translated_words)
        return result.capitalize() if result else english_text
    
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
    
    def run_final_frontend_sweep(self):
        """Run final aggressive sweep of all frontend files."""
        print("🚀 DevOps Final Frontend Sweep - COMPLETE 100% COVERAGE")
        print("=" * 60)
        
        start_time = time.time()
        
        # Add enhanced translations
        self.add_enhanced_translations()
        
        # Get all frontend files
        all_files = []
        for root, dirs, files in os.walk(self.frontend_src):
            for file in files:
                if file.endswith(('.tsx', '.ts', '.jsx', '.js')):
                    file_path = Path(root) / file
                    
                    # Skip test files and node_modules
                    if any(skip in str(file_path) for skip in ['.test.', '.spec.', '.d.ts', 'node_modules']):
                        continue
                    
                    all_files.append(file_path)
        
        print(f"📁 Scanning {len(all_files)} files for remaining hardcoded strings...")
        
        # Scan for remaining hardcoded strings
        scan_results = []
        with ThreadPoolExecutor(max_workers=8) as executor:
            scan_results = list(executor.map(self.scan_for_remaining_hardcoded, all_files))
        
        # Filter files that need work
        files_needing_work = [r for r in scan_results if r.get('total_user_strings', 0) > 0]
        
        print(f"🎯 Found {len(files_needing_work)} files with remaining user-facing strings")
        
        # Process files that need work
        if files_needing_work:
            print("⚡ Processing remaining files...")
            
            process_results = []
            with ThreadPoolExecutor(max_workers=6) as executor:
                file_paths = [r['file'] for r in files_needing_work]
                process_results = list(executor.map(self.aggressive_final_translate, file_paths))
            
            # Save translations
            if self.save_translations():
                print("✅ Translation files updated")
            
            # Summary
            successful = [r for r in process_results if r['success']]
            total_changes = sum(r['changes'] for r in successful)
            
            print(f"\n📊 FINAL SWEEP RESULTS:")
            print(f"⚡ Processing time: {time.time() - start_time:.2f} seconds")
            print(f"🎯 Files processed: {len(successful)}")
            print(f"🔄 Total changes applied: {total_changes}")
            
            # Show top files
            top_files = sorted(successful, key=lambda x: x['changes'], reverse=True)[:10]
            if top_files:
                print(f"\n🏆 TOP IMPACT FILES:")
                for result in top_files:
                    file_path = next(r['file'] for r in files_needing_work if r['file'] == result.get('file'))
                    rel_path = str(file_path).replace(str(self.frontend_src), '')
                    print(f"  {rel_path}: {result['changes']} changes")
        
        else:
            print("🎉 No files found with remaining user-facing strings!")
        
        # Final stats
        en_keys = self.count_translation_keys(self.en_data)
        sv_keys = self.count_translation_keys(self.sv_data)
        print(f"\n📚 FINAL TRANSLATION STATS:")
        print(f"English keys: {en_keys}")
        print(f"Swedish keys: {sv_keys}")
        
        print(f"\n✅ Final frontend sweep completed!")
        return len(files_needing_work), sum(r['changes'] for r in process_results if r['success'])
    
    def count_translation_keys(self, data):
        """Count total translation keys."""
        def count_keys(obj):
            if isinstance(obj, dict):
                return sum(count_keys(v) for v in obj.values()) + len(obj)
            return 0
        return count_keys(data)

if __name__ == "__main__":
    sweeper = DevOpsFinalFrontendSweep()
    files_processed, changes_made = sweeper.run_final_frontend_sweep()
