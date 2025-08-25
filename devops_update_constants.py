#!/usr/bin/env python3
"""
DevOps Constants Updater - Professional Grade
Updates constants.ts to use translation keys instead of hardcoded strings
"""

import re
from pathlib import Path

class DevOpsConstantsUpdater:
    def __init__(self):
        self.constants_file = Path("axiestudio/src/frontend/src/constants/constants.ts")
        
        # Mapping of hardcoded strings to translation keys
        self.replacements = {
            # CSV/Output
            '"CSV output"': 't("csvOutput.csvOutput")',
            '"No data available"': 't("csvOutput.noDataAvailable")',
            '"Error loading CSV"': 't("csvOutput.errorLoadingCsv")',
            '"PDF Output"': 't("pdfOutput.pdfOutput")',
            '"Image output"': 't("imageOutput.imageOutput")',
            
            # Chat
            '"Chat Cannot Open"': 't("chat.chatCannotOpen")',
            '"This is not a chat flow."': 't("chat.thisIsNotAChatFlow")',
            '"Flow not built"': 't("chat.flowNotBuilt")',
            '"Please build the flow before chatting."': 't("chat.pleaseBuildTheFlowBeforeChatting")',
            
            # UI
            '"Edit text content"': 't("ui.editTextContent")',
            '"No compatible components found."': 't("ui.noCompatibleComponentsFound")',
            '"My Collection"': 't("ui.myCollection")',
            '"Starter Project"': 't("ui.starterProject")',
            '"Admin Page"': 't("ui.adminPage")',
            
            # Tooltips
            '"Expand hidden outputs"': 't("tooltips.expandHiddenOutputs")',
            '"Collapse hidden outputs"': 't("tooltips.collapseHiddenOutputs")',
            '"No new notifications"': 't("tooltips.noNewNotifications")',
            '"Built successfully ✨"': 't("tooltips.builtSuccessfully")',
            
            # Forms
            '"Save with my API keys"': 't("forms.saveWithMyApiKeys")',
            '"Edit Text"': 't("forms.editText")',
            '"Type message here."': 't("forms.typeMessageHere")',
            '"Send a message..."': 't("forms.sendAMessage")',
            '"Edit Code"': 't("forms.editCode")',
            
            # Status
            '"Execution blocked"': 't("status.executionBlocked")',
            '"Building..."': 't("status.building")',
            '"Last saved: "': 't("status.lastSaved")',
            '"Last Run: "': 't("status.lastRun")',
            
            # Placeholders
            '"Type something..."': 't("placeholders.typeSomething")',
            '"Used as a tool"': 't("placeholders.usedAsATool")',
            '"Select an option"': 't("placeholders.selectAnOption")',
            '"Receiving input"': 't("placeholders.receivingInput")',
            
            # Table
            '"No Data Available"': 't("table.noDataAvailable")',
            '"No Column Definitions"': 't("table.noColumnDefinitions")',
            '"There are no column definitions available for this table."': 't("table.thereAreNoColumnDefinitionsAvailableForThisTable")',
            
            # Actions (already exist in actions section, but for constants)
            '"Controls"': 't("actions.controls")',
            '"Copy"': 't("actions.copy")',
            '"Paste"': 't("actions.paste")',
            '"Download"': 't("actions.download")',
            '"Update"': 't("actions.update")',
            '"Delete"': 't("actions.delete")',
            
            # Search
            '"All"': 't("search.all")',
            '"Flows"': 't("search.flows")',
            '"Components"': 't("search.components")',
        }
    
    def add_translation_import(self, content):
        """Add translation import if not present."""
        if 'useTranslation' in content:
            return content
        
        # Find the first import statement and add our import after it
        import_pattern = r'(import.*?from.*?;)'
        match = re.search(import_pattern, content)
        
        if match:
            first_import = match.group(1)
            translation_import = '\nimport { useTranslation } from "react-i18next";'
            content = content.replace(first_import, first_import + translation_import)
        
        return content
    
    def update_constants_file(self):
        """Update the constants file with translation keys."""
        if not self.constants_file.exists():
            print(f"❌ Constants file not found: {self.constants_file}")
            return False
        
        print(f"🔄 Reading constants file: {self.constants_file}")
        content = self.constants_file.read_text(encoding='utf-8')
        
        # Track changes
        changes_made = 0
        
        # Apply replacements
        for old_string, new_call in self.replacements.items():
            if old_string in content:
                content = content.replace(old_string, new_call)
                changes_made += 1
                print(f"  ✅ {old_string} → {new_call}")
        
        if changes_made > 0:
            # Add translation import
            content = self.add_translation_import(content)
            
            # Write back to file
            self.constants_file.write_text(content, encoding='utf-8')
            print(f"🎯 Updated {changes_made} constants with translation keys")
            print(f"💾 Saved to: {self.constants_file}")
            return True
        else:
            print("ℹ️  No changes needed - all strings already translated")
            return False
    
    def generate_usage_report(self):
        """Generate a report of how to use these translations in components."""
        print("\n📋 USAGE GUIDE FOR COMPONENTS:")
        print("=" * 60)
        print("1. Add translation import:")
        print('   import { useTranslation } from "react-i18next";')
        print("\n2. Use translation hook:")
        print('   const { t } = useTranslation();')
        print("\n3. Replace hardcoded strings:")
        
        examples = [
            ('csvOutput.noDataAvailable', 'CSV components'),
            ('ui.myCollection', 'UI labels'),
            ('tooltips.expandHiddenOutputs', 'Tooltip text'),
            ('forms.editText', 'Form labels'),
            ('status.building', 'Status messages'),
            ('actions.copy', 'Action buttons'),
        ]
        
        for key, usage in examples:
            print(f'   "{key.split(".")[1]}" → t("{key}")  // {usage}')
        
        print(f"\n🚀 NEXT STEPS:")
        print("1. Update components to use these translation keys")
        print("2. Test language switching functionality")
        print("3. Verify all user-facing strings are translated")

if __name__ == "__main__":
    print("🚀 DevOps Constants Translation Updater")
    print("=" * 60)
    
    updater = DevOpsConstantsUpdater()
    success = updater.update_constants_file()
    
    if success:
        updater.generate_usage_report()
    
    print("\n✅ Constants translation update completed!")
