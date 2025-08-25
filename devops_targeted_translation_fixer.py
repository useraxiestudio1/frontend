#!/usr/bin/env python3
"""
DevOps Targeted Translation Fixer - FIX SPECIFIC FILES
Fixes the 24 specific files with hardcoded strings found by the scanner
"""

import re
import json
from pathlib import Path
import time

class DevOpsTargetedTranslationFixer:
    def __init__(self):
        self.frontend_src = Path("axiestudio/src/frontend/src")
        self.en_file = Path("axiestudio/src/frontend/src/locales/en/translation.json")
        self.sv_file = Path("axiestudio/src/frontend/src/locales/sv/translation.json")
        
        # Load existing translations
        self.load_existing_translations()
        
        # Specific files that need fixing (from scan results)
        self.target_files = [
            "alerts/alertDropDown/index.tsx",
            "alerts/notice/index.tsx", 
            "components/Showcase.tsx",
            "CustomNodes/GenericNode/components/ListSelectionComponent/ListItem.tsx",
            "modals/baseModal/index.tsx",
            "modals/deleteConfirmationModal/index.tsx",
            "modals/editNodeModal/index.tsx",
            "modals/flowSettingsModal/index.tsx",
            "modals/IOModal/components/chatView/chatInput/components/button-send-wrapper.tsx",
            "modals/IOModal/components/chatView/chatInput/components/no-input.tsx",
            "modals/IOModal/components/chatView/chatMessage/components/edit-message-field.tsx",
            "modals/IOModal/components/IOFieldView/components/csv-selected.tsx",
            "pages/ChangePasswordPage/index.tsx",
            "pages/FlowPage/components/SelectionMenuComponent/index.tsx",
            "pages/PricingPage/index.tsx",
            "pages/SettingsPage/pages/GeneralPage/components/ProfilePictureForm/index.tsx",
            "pages/SubscriptionSuccessPage/index.tsx"
        ]
        
        # Specific translation mappings for found strings
        self.specific_translations = {
            "Notifications": {"category": "ui", "key": "notifications", "sv": "Notifieringar"},
            "View details": {"category": "actions", "key": "viewDetails", "sv": "Visa detaljer"},
            "Retry": {"category": "actions", "key": "retry", "sv": "Försök igen"},
            "No showcase data available": {"category": "status", "key": "noShowcaseDataAvailable", "sv": "Ingen showcase-data tillgänglig"},
            "Lines of Code": {"category": "general", "key": "linesOfCode", "sv": "Kodrader"},
            "Select": {"category": "actions", "key": "select", "sv": "Välj"},
            "Cancel": {"category": "actions", "key": "cancel", "sv": "Avbryt"},
            "Close": {"category": "actions", "key": "close", "sv": "Stäng"},
            "Flow Details": {"category": "ui", "key": "flowDetails", "sv": "Flödesdetaljer"},
            "Stop": {"category": "actions", "key": "stop", "sv": "Stoppa"},
            "Send": {"category": "actions", "key": "send", "sv": "Skicka"},
            "Run Flow": {"category": "actions", "key": "runFlow", "sv": "Kör flöde"},
            "Chat Input": {"category": "ui", "key": "chatInput", "sv": "Chattinmatning"},
            "Save": {"category": "actions", "key": "save", "sv": "Spara"},
            "Expand the output to see the CSV": {"category": "ui", "key": "expandOutputToSeeCSV", "sv": "Expandera utmatningen för att se CSV"},
            "CSV separator": {"category": "ui", "key": "csvSeparator", "sv": "CSV-separator"},
            "Current Password": {"category": "forms", "key": "currentPassword", "sv": "Nuvarande lösenord"},
            "New Password": {"category": "forms", "key": "newPassword", "sv": "Nytt lösenord"},
            "Confirm New Password": {"category": "forms", "key": "confirmNewPassword", "sv": "Bekräfta nytt lösenord"},
            "Back to Dashboard": {"category": "navigation", "key": "backToDashboard", "sv": "Tillbaka till instrumentpanel"},
            "Group": {"category": "ui", "key": "group", "sv": "Grupp"},
            "Choose Your Plan": {"category": "ui", "key": "chooseYourPlan", "sv": "Välj din plan"},
            "Free Trial": {"category": "ui", "key": "freeTrial", "sv": "Gratis provperiod"},
            "Perfect for getting started": {"category": "ui", "key": "perfectForGettingStarted", "sv": "Perfekt för att komma igång"},
            "Continue to App": {"category": "actions", "key": "continueToApp", "sv": "Fortsätt till appen"},
            "Start Free Trial": {"category": "actions", "key": "startFreeTrial", "sv": "Starta gratis provperiod"},
            "Profile Picture": {"category": "ui", "key": "profilePicture", "sv": "Profilbild"},
            "Your subscription has been successfully activated": {"category": "status", "key": "subscriptionActivated", "sv": "Din prenumeration har aktiverats"},
            "Pro Subscription Active": {"category": "status", "key": "proSubscriptionActive", "sv": "Pro-prenumeration aktiv"},
            "Unlimited AI workflow automation": {"category": "ui", "key": "unlimitedAIWorkflow", "sv": "Obegränsad AI-arbetsflödesautomation"},
            "Priority customer support": {"category": "ui", "key": "priorityCustomerSupport", "sv": "Prioriterad kundsupport"},
            "Advanced integrations": {"category": "ui", "key": "advancedIntegrations", "sv": "Avancerade integrationer"}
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
    
    def add_translation_infrastructure(self, content):
        """Add translation import and hook to a file."""
        changes_made = 0
        
        # Check if already has translation infrastructure
        if 'useTranslation' in content:
            return content, changes_made
        
        # Add import after React imports
        if 'import' in content and 'react' in content.lower():
            # Find the last React-related import
            import_lines = content.split('\n')
            insert_index = -1
            
            for i, line in enumerate(import_lines):
                if 'import' in line and ('react' in line.lower() or '@' in line):
                    insert_index = i
            
            if insert_index >= 0:
                import_lines.insert(insert_index + 1, 'import { useTranslation } from "react-i18next";')
                content = '\n'.join(import_lines)
                changes_made += 1
        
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
                changes_made += 1
                break
        
        return content, changes_made
    
    def fix_hardcoded_strings(self, content, file_path):
        """Fix hardcoded strings in content."""
        changes_made = 0
        
        # Process specific translations for this file
        for english_text, translation_info in self.specific_translations.items():
            category = translation_info["category"]
            key = translation_info["key"]
            sv_text = translation_info["sv"]
            
            # Ensure category exists in translation data
            if category not in self.en_data:
                self.en_data[category] = {}
            if category not in self.sv_data:
                self.sv_data[category] = {}
            
            # Add to translation data if not exists
            if key not in self.en_data[category]:
                self.en_data[category][key] = english_text
                self.sv_data[category][key] = sv_text
            
            # Replace in content - handle various formats
            translation_call = f't("{category}.{key}")'
            
            # Direct string replacement
            if f'"{english_text}"' in content:
                content = content.replace(f'"{english_text}"', translation_call)
                changes_made += 1
            
            # JSX text content (between tags)
            jsx_pattern = f'>\s*{re.escape(english_text)}\s*<'
            if re.search(jsx_pattern, content):
                content = re.sub(jsx_pattern, f'>{{{translation_call}}}<', content)
                changes_made += 1
            
            # Multiline strings with whitespace
            multiline_pattern = f'"{re.escape(english_text)}\\s*"'
            if re.search(multiline_pattern, content, re.MULTILINE | re.DOTALL):
                content = re.sub(multiline_pattern, translation_call, content, flags=re.MULTILINE | re.DOTALL)
                changes_made += 1
        
        return content, changes_made
    
    def fix_single_file(self, relative_path):
        """Fix a single file with hardcoded strings."""
        file_path = self.frontend_src / relative_path
        
        if not file_path.exists():
            return {
                'success': False,
                'error': 'File not found',
                'changes': 0
            }
        
        try:
            # Read file
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            original_content = content
            total_changes = 0
            
            # Add translation infrastructure
            content, infra_changes = self.add_translation_infrastructure(content)
            total_changes += infra_changes
            
            # Fix hardcoded strings
            content, string_changes = self.fix_hardcoded_strings(content, file_path)
            total_changes += string_changes
            
            # Write back if changes made
            if content != original_content:
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(content)
            
            return {
                'success': True,
                'changes': total_changes,
                'infra_added': infra_changes > 0,
                'strings_fixed': string_changes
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
    
    def run_targeted_fix(self):
        """Run targeted fix for specific files with hardcoded strings."""
        print("🎯 DevOps Targeted Translation Fixer - FIX SPECIFIC FILES")
        print("=" * 60)
        
        start_time = time.time()
        
        print(f"🔧 Fixing {len(self.target_files)} files with hardcoded strings...")
        
        # Process each target file
        results = []
        for relative_path in self.target_files:
            result = self.fix_single_file(relative_path)
            result['file'] = relative_path
            results.append(result)
            
            status = "✅" if result['success'] else "❌"
            changes = result.get('changes', 0)
            print(f"  {status} {relative_path}: {changes} changes")
            
            if not result['success']:
                print(f"    Error: {result.get('error', 'Unknown error')}")
        
        # Save updated translations
        if self.save_translations():
            print("✅ Translation files updated")
        
        # Summary
        successful = [r for r in results if r['success']]
        total_changes = sum(r.get('changes', 0) for r in successful)
        files_with_infra_added = len([r for r in successful if r.get('infra_added', False)])
        
        total_time = time.time() - start_time
        
        print(f"\n📊 TARGETED FIX RESULTS:")
        print(f"⚡ Processing time: {total_time:.2f} seconds")
        print(f"✅ Files fixed successfully: {len(successful)}/{len(self.target_files)}")
        print(f"🔄 Total changes applied: {total_changes}")
        print(f"🌐 Files with translation infrastructure added: {files_with_infra_added}")
        
        # Translation stats
        en_keys = self.count_translation_keys(self.en_data)
        sv_keys = self.count_translation_keys(self.sv_data)
        print(f"📚 English translation keys: {en_keys}")
        print(f"🇸🇪 Swedish translation keys: {sv_keys}")
        
        print(f"\n✅ Targeted translation fix completed!")
        return len(successful), total_changes
    
    def count_translation_keys(self, data):
        """Count total translation keys."""
        def count_keys(obj):
            if isinstance(obj, dict):
                return sum(count_keys(v) for v in obj.values()) + len(obj)
            return 0
        return count_keys(data)

if __name__ == "__main__":
    fixer = DevOpsTargetedTranslationFixer()
    files_fixed, changes_made = fixer.run_targeted_fix()
