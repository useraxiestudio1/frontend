#!/usr/bin/env python3
"""
DevOps Final Sweep - COMPLETE ALL REMAINING FILES
Final aggressive push to 100% translation coverage
"""

import re
import json
from pathlib import Path
import time
from concurrent.futures import ThreadPoolExecutor

class DevOpsFinalSweep:
    def __init__(self):
        self.frontend_src = Path("axiestudio/src/frontend/src")
        self.en_translations = Path("axiestudio/src/frontend/src/locales/en/translation.json")
        self.sv_translations = Path("axiestudio/src/frontend/src/locales/sv/translation.json")
        
        # Load existing translations
        self.load_existing_translations()
        
        # Files that still need work (from validation)
        self.remaining_targets = [
            "pages/LoginPage/index.tsx",
            "pages/SignUpPage/index.tsx", 
            "components/common/crashErrorComponent/index.tsx",
            "components/core/editFlowSettingsComponent/index.tsx"
        ]
        
        # Comprehensive translation mapping
        self.comprehensive_translations = {
            # Authentication
            "Login": {"en": "Login", "sv": "Logga in"},
            "Sign Up": {"en": "Sign Up", "sv": "Registrera"},
            "Sign In": {"en": "Sign In", "sv": "Logga in"},
            "Logout": {"en": "Logout", "sv": "Logga ut"},
            "Register": {"en": "Register", "sv": "Registrera"},
            
            # Forms
            "Enter your email": {"en": "Enter your email", "sv": "Ange din e-post"},
            "Enter your password": {"en": "Enter your password", "sv": "Ange ditt lösenord"},
            "Confirm password": {"en": "Confirm password", "sv": "Bekräfta lösenord"},
            "Forgot password": {"en": "Forgot password", "sv": "Glömt lösenord"},
            "Remember me": {"en": "Remember me", "sv": "Kom ihåg mig"},
            
            # Validation messages
            "This field is required": {"en": "This field is required", "sv": "Detta fält är obligatoriskt"},
            "Invalid email format": {"en": "Invalid email format", "sv": "Ogiltig e-postformat"},
            "Password too short": {"en": "Password too short", "sv": "Lösenord för kort"},
            "Passwords do not match": {"en": "Passwords do not match", "sv": "Lösenorden matchar inte"},
            
            # UI Elements
            "Welcome back": {"en": "Welcome back", "sv": "Välkommen tillbaka"},
            "Get started": {"en": "Get started", "sv": "Kom igång"},
            "Continue": {"en": "Continue", "sv": "Fortsätt"},
            "Back": {"en": "Back", "sv": "Tillbaka"},
            "Next": {"en": "Next", "sv": "Nästa"},
            "Finish": {"en": "Finish", "sv": "Slutför"},
            
            # Status messages
            "Please wait": {"en": "Please wait", "sv": "Vänligen vänta"},
            "Processing": {"en": "Processing", "sv": "Bearbetar"},
            "Almost done": {"en": "Almost done", "sv": "Nästan klar"},
            "Something went wrong": {"en": "Something went wrong", "sv": "Något gick fel"},
            
            # Common actions
            "Try again": {"en": "Try again", "sv": "Försök igen"},
            "Refresh": {"en": "Refresh", "sv": "Uppdatera"},
            "Reload": {"en": "Reload", "sv": "Ladda om"},
            "Reset": {"en": "Reset", "sv": "Återställ"},
            "Clear": {"en": "Clear", "sv": "Rensa"},
            
            # Navigation
            "Home": {"en": "Home", "sv": "Hem"},
            "Dashboard": {"en": "Dashboard", "sv": "Instrumentpanel"},
            "Profile": {"en": "Profile", "sv": "Profil"},
            "Account": {"en": "Account", "sv": "Konto"},
            "Preferences": {"en": "Preferences", "sv": "Inställningar"},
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
    
    def add_comprehensive_translations(self):
        """Add comprehensive translation mappings."""
        # Ensure categories exist
        for category in ["auth", "forms", "validation", "ui", "status", "actions", "navigation"]:
            if category not in self.en_data:
                self.en_data[category] = {}
            if category not in self.sv_data:
                self.sv_data[category] = {}
        
        # Add comprehensive translations
        category_mapping = {
            "auth": ["Login", "Sign Up", "Sign In", "Logout", "Register"],
            "forms": ["Enter your email", "Enter your password", "Confirm password", "Forgot password", "Remember me"],
            "validation": ["This field is required", "Invalid email format", "Password too short", "Passwords do not match"],
            "ui": ["Welcome back", "Get started", "Continue", "Back", "Next", "Finish"],
            "status": ["Please wait", "Processing", "Almost done", "Something went wrong"],
            "actions": ["Try again", "Refresh", "Reload", "Reset", "Clear"],
            "navigation": ["Home", "Dashboard", "Profile", "Account", "Preferences"]
        }
        
        for category, strings in category_mapping.items():
            for string in strings:
                if string in self.comprehensive_translations:
                    key = self.create_translation_key(string)
                    self.en_data[category][key] = self.comprehensive_translations[string]["en"]
                    self.sv_data[category][key] = self.comprehensive_translations[string]["sv"]
    
    def create_translation_key(self, string):
        """Create a camelCase translation key from string."""
        words = re.sub(r'[^\w\s]', '', string).split()
        if not words:
            return "unknown"
        
        key = words[0].lower()
        for word in words[1:]:
            key += word.capitalize()
        
        return key
    
    def final_translate_file(self, file_path):
        """Final aggressive translation of a file."""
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
            
            # Find and replace ALL hardcoded strings
            hardcoded_strings = re.findall(r'"([A-Z][a-zA-Z\s]{3,})"', content)
            
            for string in hardcoded_strings:
                # Skip if already translated
                if f't("{string}")' in content or f"t('{string}')" in content:
                    continue
                
                # Find matching translation
                translation_key = None
                category = None
                
                # Check comprehensive translations first
                if string in self.comprehensive_translations:
                    category = self.determine_category_for_string(string)
                    key = self.create_translation_key(string)
                    translation_key = f"{category}.{key}"
                    
                    # Ensure it's in our translation data
                    if category not in self.en_data:
                        self.en_data[category] = {}
                    if category not in self.sv_data:
                        self.sv_data[category] = {}
                    
                    self.en_data[category][key] = self.comprehensive_translations[string]["en"]
                    self.sv_data[category][key] = self.comprehensive_translations[string]["sv"]
                
                else:
                    # Create new translation
                    category = self.determine_category_for_string(string)
                    key = self.create_translation_key(string)
                    translation_key = f"{category}.{key}"
                    
                    if category not in self.en_data:
                        self.en_data[category] = {}
                    if category not in self.sv_data:
                        self.sv_data[category] = {}
                    
                    self.en_data[category][key] = string
                    self.sv_data[category][key] = self.auto_translate_to_swedish(string)
                
                # Replace in content
                if translation_key:
                    content = content.replace(f'"{string}"', f't("{translation_key}")')
                    changes_made += 1
            
            # Handle placeholders
            placeholder_pattern = r'placeholder="([^"]+)"'
            placeholders = re.findall(placeholder_pattern, content)
            
            for placeholder in placeholders:
                if len(placeholder) > 3:
                    key = self.create_translation_key(placeholder)
                    
                    if "placeholders" not in self.en_data:
                        self.en_data["placeholders"] = {}
                    if "placeholders" not in self.sv_data:
                        self.sv_data["placeholders"] = {}
                    
                    self.en_data["placeholders"][key] = placeholder
                    self.sv_data["placeholders"][key] = self.auto_translate_to_swedish(placeholder)
                    
                    content = content.replace(
                        f'placeholder="{placeholder}"',
                        f'placeholder={{t("placeholders.{key}")}}'
                    )
                    changes_made += 1
            
            # Save file if changes made
            if content != original_content:
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(content)
            
            return {
                'success': True,
                'changes': changes_made,
                'hardcoded_before': len(hardcoded_strings),
                'hardcoded_after': len(re.findall(r'"[A-Z][a-zA-Z\s]{3,}"', content))
            }
            
        except Exception as e:
            return {
                'success': False,
                'error': str(e),
                'changes': 0
            }
    
    def determine_category_for_string(self, string):
        """Determine the appropriate category for a string."""
        string_lower = string.lower()
        
        if any(word in string_lower for word in ['login', 'sign', 'register', 'logout', 'auth']):
            return "auth"
        elif any(word in string_lower for word in ['email', 'password', 'username', 'enter', 'confirm']):
            return "forms"
        elif any(word in string_lower for word in ['required', 'invalid', 'error', 'match', 'format']):
            return "validation"
        elif any(word in string_lower for word in ['save', 'delete', 'edit', 'copy', 'paste', 'download']):
            return "actions"
        elif any(word in string_lower for word in ['loading', 'processing', 'wait', 'done', 'wrong']):
            return "status"
        elif any(word in string_lower for word in ['home', 'dashboard', 'profile', 'account', 'settings']):
            return "navigation"
        else:
            return "ui"
    
    def auto_translate_to_swedish(self, english_text):
        """Auto-translate English to Swedish."""
        if english_text in self.comprehensive_translations:
            return self.comprehensive_translations[english_text]["sv"]
        
        # Basic word translations
        word_translations = {
            "save": "spara", "delete": "radera", "edit": "redigera", "copy": "kopiera",
            "paste": "klistra in", "download": "ladda ner", "upload": "ladda upp",
            "close": "stäng", "open": "öppna", "create": "skapa", "update": "uppdatera",
            "loading": "laddar", "error": "fel", "success": "framgång", "failed": "misslyckades",
            "name": "namn", "description": "beskrivning", "email": "e-post", "password": "lösenord",
            "search": "sök", "filter": "filtrera", "sort": "sortera", "view": "visa"
        }
        
        # Try word-by-word translation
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
    
    def run_final_sweep(self):
        """Run the final sweep to complete all translations."""
        print("🚀 DevOps Final Sweep - COMPLETE ALL REMAINING FILES")
        print("=" * 60)
        
        start_time = time.time()
        
        # Add comprehensive translations
        self.add_comprehensive_translations()
        
        # Process remaining targets
        print("🎯 Processing REMAINING targets...")
        results = []
        
        for target in self.remaining_targets:
            file_path = self.frontend_src / target
            if file_path.exists():
                result = self.final_translate_file(file_path)
                result['file'] = target
                results.append(result)
                
                status = "✅" if result['success'] else "❌"
                changes = result.get('changes', 0)
                before = result.get('hardcoded_before', 0)
                after = result.get('hardcoded_after', 0)
                print(f"  {status} {target.split('/')[-1]}: {changes} changes ({before}→{after} hardcoded)")
        
        # Save translations
        if self.save_translations():
            print("✅ Translation files updated")
        
        # Summary
        total_time = time.time() - start_time
        successful = [r for r in results if r['success']]
        total_changes = sum(r.get('changes', 0) for r in successful)
        
        print(f"\n📊 FINAL SWEEP RESULTS:")
        print(f"⚡ Processing time: {total_time:.2f} seconds")
        print(f"🎯 Files processed: {len(successful)}/{len(self.remaining_targets)}")
        print(f"🔄 Total changes applied: {total_changes}")
        
        # Translation stats
        en_keys = self.count_translation_keys(self.en_data)
        sv_keys = self.count_translation_keys(self.sv_data)
        print(f"📚 English translation keys: {en_keys}")
        print(f"🇸🇪 Swedish translation keys: {sv_keys}")
        
        print(f"\n✅ Final sweep completed!")
        return len(successful), total_changes
    
    def count_translation_keys(self, data):
        """Count total translation keys."""
        def count_keys(obj):
            if isinstance(obj, dict):
                return sum(count_keys(v) for v in obj.values()) + len(obj)
            return 0
        return count_keys(data)

if __name__ == "__main__":
    sweeper = DevOpsFinalSweep()
    files_processed, changes_made = sweeper.run_final_sweep()
