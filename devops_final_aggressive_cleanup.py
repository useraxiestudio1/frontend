#!/usr/bin/env python3
"""
DevOps Final Aggressive Cleanup - ELIMINATE ALL REMAINING HARDCODED STRINGS
Final push to 100% production readiness
"""

import re
import json
import os
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import time

class DevOpsFinalAggressiveCleanup:
    def __init__(self):
        self.frontend_src = Path("axiestudio/src/frontend/src")
        self.en_file = Path("axiestudio/src/frontend/src/locales/en/translation.json")
        self.sv_file = Path("axiestudio/src/frontend/src/locales/sv/translation.json")
        
        # Load existing translations
        self.load_existing_translations()
        
        # Priority files that need immediate attention
        self.priority_files = [
            "components/core/GlobalVariableModal/GlobalVariableModal.tsx",
            "components/SubscriptionManagement/index.tsx",
            "constants/alerts_constants.tsx",
            "constants/constants.ts",
            "constants/enums.ts",
            "controllers/API/api.tsx"
        ]
        
        # Comprehensive translation mappings for common strings
        self.comprehensive_translations = {
            # Error messages
            "Error": {"category": "status", "key": "error", "sv": "Fel"},
            "Success": {"category": "status", "key": "success", "sv": "Lyckades"},
            "Warning": {"category": "status", "key": "warning", "sv": "Varning"},
            "Info": {"category": "status", "key": "info", "sv": "Information"},
            "Loading": {"category": "status", "key": "loading", "sv": "Laddar"},
            "Failed": {"category": "status", "key": "failed", "sv": "Misslyckades"},
            "Completed": {"category": "status", "key": "completed", "sv": "Slutförd"},
            
            # Actions
            "Save": {"category": "actions", "key": "save", "sv": "Spara"},
            "Cancel": {"category": "actions", "key": "cancel", "sv": "Avbryt"},
            "Delete": {"category": "actions", "key": "delete", "sv": "Ta bort"},
            "Edit": {"category": "actions", "key": "edit", "sv": "Redigera"},
            "Create": {"category": "actions", "key": "create", "sv": "Skapa"},
            "Update": {"category": "actions", "key": "update", "sv": "Uppdatera"},
            "Submit": {"category": "actions", "key": "submit", "sv": "Skicka"},
            "Confirm": {"category": "actions", "key": "confirm", "sv": "Bekräfta"},
            "Close": {"category": "actions", "key": "close", "sv": "Stäng"},
            "Open": {"category": "actions", "key": "open", "sv": "Öppna"},
            
            # Common UI
            "Name": {"category": "forms", "key": "name", "sv": "Namn"},
            "Description": {"category": "forms", "key": "description", "sv": "Beskrivning"},
            "Value": {"category": "forms", "key": "value", "sv": "Värde"},
            "Type": {"category": "forms", "key": "type", "sv": "Typ"},
            "Required": {"category": "forms", "key": "required", "sv": "Obligatorisk"},
            "Optional": {"category": "forms", "key": "optional", "sv": "Valfri"},
            
            # Validation
            "This field is required": {"category": "validation", "key": "fieldRequired", "sv": "Detta fält är obligatoriskt"},
            "Invalid format": {"category": "validation", "key": "invalidFormat", "sv": "Ogiltigt format"},
            "Please enter a valid value": {"category": "validation", "key": "enterValidValue", "sv": "Ange ett giltigt värde"},
            
            # API messages
            "Request failed": {"category": "api", "key": "requestFailed", "sv": "Begäran misslyckades"},
            "Network error": {"category": "api", "key": "networkError", "sv": "Nätverksfel"},
            "Server error": {"category": "api", "key": "serverError", "sv": "Serverfel"},
            "Unauthorized": {"category": "api", "key": "unauthorized", "sv": "Obehörig"},
            "Forbidden": {"category": "api", "key": "forbidden", "sv": "Förbjuden"},
            "Not found": {"category": "api", "key": "notFound", "sv": "Hittades inte"},
            
            # Subscription related
            "Subscription": {"category": "subscription", "key": "subscription", "sv": "Prenumeration"},
            "Plan": {"category": "subscription", "key": "plan", "sv": "Plan"},
            "Upgrade": {"category": "subscription", "key": "upgrade", "sv": "Uppgradera"},
            "Downgrade": {"category": "subscription", "key": "downgrade", "sv": "Nedgradera"},
            "Billing": {"category": "subscription", "key": "billing", "sv": "Fakturering"},
            "Payment": {"category": "subscription", "key": "payment", "sv": "Betalning"},
            
            # Global variables
            "Global Variable": {"category": "variables", "key": "globalVariable", "sv": "Global variabel"},
            "Variable Name": {"category": "variables", "key": "variableName", "sv": "Variabelnamn"},
            "Variable Value": {"category": "variables", "key": "variableValue", "sv": "Variabelvärde"},
            "Add Variable": {"category": "variables", "key": "addVariable", "sv": "Lägg till variabel"},
            "Remove Variable": {"category": "variables", "key": "removeVariable", "sv": "Ta bort variabel"},
        }
        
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
    
    def find_all_hardcoded_strings(self, content):
        """Find all hardcoded user-facing strings in content."""
        patterns = [
            r'"([A-Z][a-zA-Z\s]{4,})"',
            r'placeholder="([^"]{4,})"',
            r'title="([^"]{4,})"',
            r'aria-label="([^"]{4,})"',
            r'alt="([^"]{4,})"',
            r'`([A-Z][a-zA-Z\s]{4,})`'
        ]
        
        all_strings = []
        for pattern in patterns:
            matches = re.findall(pattern, content, re.MULTILINE)
            all_strings.extend(matches)
        
        # Filter for user-facing strings
        user_facing = []
        for string in all_strings:
            if self.is_user_facing_string(string):
                user_facing.append(string)
        
        return list(set(user_facing))  # Remove duplicates
    
    def is_user_facing_string(self, string):
        """Check if string is user-facing."""
        if not string or len(string) < 3:
            return False
        
        # Skip technical indicators
        technical_indicators = [
            'className', 'onClick', 'onChange', 'useState', 'useEffect',
            'import', 'export', 'function', 'const', 'component',
            'http', 'https', 'api', 'json', 'css', 'svg', 'px', 'rem',
            'typeof', 'instanceof', 'Promise', 'Array', 'Object'
        ]
        
        string_lower = string.lower()
        if any(indicator in string_lower for indicator in technical_indicators):
            return False
        
        # Skip file paths and URLs
        if '/' in string or '\\' in string or '.' in string and len(string.split('.')) > 2:
            return False
        
        # Must start with uppercase and contain letters
        return re.match(r'^[A-Z].*[a-zA-Z]', string) is not None
    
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
        
        if any(word in string_lower for word in ['save', 'delete', 'edit', 'create', 'update', 'submit', 'confirm']):
            return "actions"
        elif any(word in string_lower for word in ['error', 'success', 'warning', 'loading', 'failed', 'completed']):
            return "status"
        elif any(word in string_lower for word in ['name', 'description', 'value', 'type', 'required', 'optional']):
            return "forms"
        elif any(word in string_lower for word in ['invalid', 'required', 'format', 'valid', 'enter']):
            return "validation"
        elif any(word in string_lower for word in ['request', 'network', 'server', 'unauthorized', 'forbidden']):
            return "api"
        elif any(word in string_lower for word in ['subscription', 'plan', 'upgrade', 'billing', 'payment']):
            return "subscription"
        elif any(word in string_lower for word in ['variable', 'global', 'add', 'remove']):
            return "variables"
        else:
            return "general"
    
    def auto_translate_to_swedish(self, english_text):
        """Auto-translate to Swedish."""
        # Check comprehensive translations first
        if english_text in self.comprehensive_translations:
            return self.comprehensive_translations[english_text]["sv"]
        
        # Basic word translations
        word_translations = {
            "save": "spara", "delete": "ta bort", "edit": "redigera", "create": "skapa",
            "update": "uppdatera", "submit": "skicka", "confirm": "bekräfta",
            "error": "fel", "success": "lyckades", "warning": "varning", "loading": "laddar",
            "name": "namn", "description": "beskrivning", "value": "värde", "type": "typ",
            "required": "obligatorisk", "optional": "valfri", "invalid": "ogiltig",
            "format": "format", "valid": "giltig", "enter": "ange"
        }
        
        words = english_text.split()
        translated_words = []
        
        for word in words:
            clean_word = re.sub(r'[^\w]', '', word.lower())
            if clean_word in word_translations:
                translated_words.append(word_translations[clean_word])
            else:
                translated_words.append(word)
        
        result = ' '.join(translated_words)
        return result.capitalize() if result else english_text
    
    def aggressive_cleanup_file(self, file_path):
        """Aggressively clean up a single file."""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            original_content = content
            changes_made = 0
            
            # Add translation infrastructure if missing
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
                
                # Add hook (only for component files)
                if file_path.suffix in ['.tsx', '.jsx']:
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
            
            # Find and replace hardcoded strings
            hardcoded_strings = self.find_all_hardcoded_strings(content)
            
            for string in hardcoded_strings:
                # Skip if already translated
                if f't("{string}")' in content or f"t('{string}')" in content:
                    continue
                
                # Get or create translation
                if string in self.comprehensive_translations:
                    translation_info = self.comprehensive_translations[string]
                    category = translation_info["category"]
                    key = translation_info["key"]
                    sv_text = translation_info["sv"]
                else:
                    category = self.determine_category(string)
                    key = self.create_translation_key(string)
                    sv_text = self.auto_translate_to_swedish(string)
                
                # Ensure category exists
                if category not in self.en_data:
                    self.en_data[category] = {}
                if category not in self.sv_data:
                    self.sv_data[category] = {}
                
                # Add translation
                self.en_data[category][key] = string
                self.sv_data[category][key] = sv_text
                
                # Replace in content
                translation_call = f't("{category}.{key}")'
                
                # Handle different string formats
                if f'"{string}"' in content:
                    content = content.replace(f'"{string}"', translation_call)
                    changes_made += 1
                elif f'`{string}`' in content:
                    content = content.replace(f'`{string}`', translation_call)
                    changes_made += 1
            
            # Save file if changes made
            if content != original_content:
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(content)
            
            return {
                'success': True,
                'changes': changes_made,
                'hardcoded_before': len(hardcoded_strings),
                'hardcoded_after': len(self.find_all_hardcoded_strings(content))
            }
            
        except Exception as e:
            return {
                'success': False,
                'error': str(e),
                'changes': 0
            }
    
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
    
    def run_final_aggressive_cleanup(self):
        """Run final aggressive cleanup of all remaining hardcoded strings."""
        print("🚀 DevOps Final Aggressive Cleanup - ELIMINATE ALL REMAINING")
        print("=" * 60)
        
        start_time = time.time()
        
        # Get all files with hardcoded strings
        all_files = []
        for root, dirs, files in os.walk(self.frontend_src):
            dirs[:] = [d for d in dirs if d not in ['node_modules', 'build', 'dist']]
            
            for file in files:
                if file.endswith(('.tsx', '.ts', '.jsx', '.js')):
                    file_path = Path(root) / file
                    if not any(skip in str(file_path) for skip in ['.test.', '.spec.', '.d.ts']):
                        all_files.append(file_path)
        
        print(f"🔍 Processing {len(all_files)} files for final cleanup...")
        
        # Process files in parallel
        results = []
        with ThreadPoolExecutor(max_workers=8) as executor:
            results = list(executor.map(self.aggressive_cleanup_file, all_files))
        
        # Save translations
        if self.save_translations():
            print("✅ Translation files updated")
        
        # Analyze results
        successful = [r for r in results if r['success']]
        total_changes = sum(r['changes'] for r in successful)
        files_with_changes = len([r for r in successful if r['changes'] > 0])
        
        total_time = time.time() - start_time
        
        print(f"\n📊 FINAL AGGRESSIVE CLEANUP RESULTS:")
        print(f"⚡ Processing time: {total_time:.2f} seconds")
        print(f"📁 Files processed: {len(all_files)}")
        print(f"✅ Files successfully processed: {len(successful)}")
        print(f"🔄 Files with changes: {files_with_changes}")
        print(f"🔧 Total changes applied: {total_changes}")
        
        # Translation stats
        en_keys = self.count_translation_keys(self.en_data)
        sv_keys = self.count_translation_keys(self.sv_data)
        print(f"📚 English translation keys: {en_keys}")
        print(f"🇸🇪 Swedish translation keys: {sv_keys}")
        
        print(f"\n✅ Final aggressive cleanup completed!")
        return len(successful), total_changes
    
    def count_translation_keys(self, data):
        """Count total translation keys."""
        def count_keys(obj):
            if isinstance(obj, dict):
                return sum(count_keys(v) for v in obj.values()) + len(obj)
            return 0
        return count_keys(data)

if __name__ == "__main__":
    cleanup = DevOpsFinalAggressiveCleanup()
    files_processed, changes_made = cleanup.run_final_aggressive_cleanup()
