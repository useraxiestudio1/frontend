#!/usr/bin/env python3
"""
DevOps Constants Translator - Professional Grade
Systematically converts hardcoded strings in constants.ts to translation keys
"""

import re
import json
from pathlib import Path

class DevOpsConstantsTranslator:
    def __init__(self):
        self.constants_file = Path("src/frontend/src/constants/constants.ts")
        self.en_file = Path("src/frontend/src/locales/en/translation.json")
        self.sv_file = Path("src/frontend/src/locales/sv/translation.json")
        
        # Translation mappings for constants
        self.translations = {
            # CSV/Output related
            "CSV output": {"en": "CSV output", "sv": "CSV-utdata"},
            "No data available": {"en": "No data available", "sv": "Ingen data tillgänglig"},
            "Error loading CSV": {"en": "Error loading CSV", "sv": "Fel vid laddning av CSV"},
            "PDF Output": {"en": "PDF Output", "sv": "PDF-utdata"},
            "Image output": {"en": "Image output", "sv": "Bildutdata"},
            
            # Chat related
            "Chat Cannot Open": {"en": "Chat Cannot Open", "sv": "Chatten kan inte öppnas"},
            "This is not a chat flow.": {"en": "This is not a chat flow.", "sv": "Detta är inte ett chattflöde."},
            "Flow not built": {"en": "Flow not built", "sv": "Flöde inte byggt"},
            "Please build the flow before chatting.": {"en": "Please build the flow before chatting.", "sv": "Vänligen bygg flödet innan du chattar."},
            
            # UI Text
            "Edit text content": {"en": "Edit text content", "sv": "Redigera textinnehåll"},
            "No compatible components found.": {"en": "No compatible components found.", "sv": "Inga kompatibla komponenter hittades."},
            "My Collection": {"en": "My Collection", "sv": "Min samling"},
            "Starter Project": {"en": "Starter Project", "sv": "Startprojekt"},
            "Admin Page": {"en": "Admin Page", "sv": "Admin-sida"},
            
            # Tooltips and UI
            "Expand hidden outputs": {"en": "Expand hidden outputs", "sv": "Expandera dolda utdata"},
            "Collapse hidden outputs": {"en": "Collapse hidden outputs", "sv": "Kollapsa dolda utdata"},
            "No new notifications": {"en": "No new notifications", "sv": "Inga nya notifieringar"},
            "Built successfully ✨": {"en": "Built successfully ✨", "sv": "Byggt framgångsrikt ✨"},
            
            # Form related
            "Save with my API keys": {"en": "Save with my API keys", "sv": "Spara med mina API-nycklar"},
            "Edit Text": {"en": "Edit Text", "sv": "Redigera text"},
            "Type message here.": {"en": "Type message here.", "sv": "Skriv meddelande här."},
            "Send a message...": {"en": "Send a message...", "sv": "Skicka ett meddelande..."},
            "Edit Code": {"en": "Edit Code", "sv": "Redigera kod"},
            
            # Status messages
            "Execution blocked": {"en": "Execution blocked", "sv": "Exekvering blockerad"},
            "Building...": {"en": "Building...", "sv": "Bygger..."},
            "Last saved: ": {"en": "Last saved: ", "sv": "Senast sparad: "},
            "Last Run: ": {"en": "Last Run: ", "sv": "Senast körning: "},
            
            # Placeholders
            "Type something...": {"en": "Type something...", "sv": "Skriv något..."},
            "Used as a tool": {"en": "Used as a tool", "sv": "Används som verktyg"},
            "Select an option": {"en": "Select an option", "sv": "Välj ett alternativ"},
            "Receiving input": {"en": "Receiving input", "sv": "Tar emot indata"},
            
            # Table/Data
            "No Data Available": {"en": "No Data Available", "sv": "Ingen data tillgänglig"},
            "No Column Definitions": {"en": "No Column Definitions", "sv": "Inga kolumndefinitioner"},
            "There are no column definitions available for this table.": {"en": "There are no column definitions available for this table.", "sv": "Det finns inga kolumndefinitioner tillgängliga för denna tabell."},
            
            # Actions
            "Controls": {"en": "Controls", "sv": "Kontroller"},
            "Copy": {"en": "Copy", "sv": "Kopiera"},
            "Paste": {"en": "Paste", "sv": "Klistra in"},
            "Download": {"en": "Download", "sv": "Ladda ner"},
            "Update": {"en": "Update", "sv": "Uppdatera"},
            "Delete": {"en": "Delete", "sv": "Radera"},
            
            # Search tabs
            "All": {"en": "All", "sv": "Alla"},
            "Flows": {"en": "Flows", "sv": "Flöden"},
            "Components": {"en": "Components", "sv": "Komponenter"},
        }
        
    def generate_translation_keys(self):
        """Generate organized translation keys from the mappings."""
        en_keys = {}
        sv_keys = {}
        
        # Organize by categories
        categories = {
            "csvOutput": ["CSV output", "No data available", "Error loading CSV"],
            "pdfOutput": ["PDF Output"],
            "imageOutput": ["Image output"],
            "chat": ["Chat Cannot Open", "This is not a chat flow.", "Flow not built", "Please build the flow before chatting."],
            "ui": ["Edit text content", "No compatible components found.", "My Collection", "Starter Project", "Admin Page"],
            "tooltips": ["Expand hidden outputs", "Collapse hidden outputs", "No new notifications", "Built successfully ✨"],
            "forms": ["Save with my API keys", "Edit Text", "Type message here.", "Send a message...", "Edit Code"],
            "status": ["Execution blocked", "Building...", "Last saved: ", "Last Run: "],
            "placeholders": ["Type something...", "Used as a tool", "Select an option", "Receiving input"],
            "table": ["No Data Available", "No Column Definitions", "There are no column definitions available for this table."],
            "actions": ["Controls", "Copy", "Paste", "Download", "Update", "Delete"],
            "search": ["All", "Flows", "Components"]
        }
        
        for category, strings in categories.items():
            en_keys[category] = {}
            sv_keys[category] = {}
            
            for string in strings:
                if string in self.translations:
                    # Convert to camelCase key
                    key = self.to_camel_case(string)
                    en_keys[category][key] = self.translations[string]["en"]
                    sv_keys[category][key] = self.translations[string]["sv"]
        
        return en_keys, sv_keys
    
    def to_camel_case(self, text):
        """Convert text to camelCase key."""
        # Remove special characters and split into words
        words = re.sub(r'[^\w\s]', '', text).split()
        if not words:
            return "unknown"
        
        # First word lowercase, rest capitalized
        key = words[0].lower()
        for word in words[1:]:
            key += word.capitalize()
        
        return key
    
    def create_constant_mapping(self):
        """Create mapping of old constants to new translation keys."""
        mapping = {}
        
        # Map each constant to its translation key
        for category, strings in {
            "csvOutput": ["CSV output", "No data available", "Error loading CSV"],
            "ui": ["My Collection", "Admin Page"],
            "tooltips": ["Expand hidden outputs", "Collapse hidden outputs", "No new notifications"],
            "status": ["Execution blocked", "Building..."],
            "placeholders": ["Type something...", "Select an option"],
            "actions": ["Controls", "Copy", "Paste", "Download", "Update", "Delete"],
            "search": ["All", "Flows", "Components"]
        }.items():
            for string in strings:
                if string in self.translations:
                    key = self.to_camel_case(string)
                    mapping[string] = f"t('{category}.{key}')"
        
        return mapping
    
    def generate_report(self):
        """Generate comprehensive report of what needs to be translated."""
        print("🚀 DevOps Constants Translation Analysis")
        print("=" * 60)
        
        en_keys, sv_keys = self.generate_translation_keys()
        
        print(f"📊 TRANSLATION KEYS TO ADD:")
        print(f"Categories: {len(en_keys)}")
        total_keys = sum(len(category) for category in en_keys.values())
        print(f"Total keys: {total_keys}")
        
        print(f"\n📋 CATEGORIES:")
        for category, keys in en_keys.items():
            print(f"  {category}: {len(keys)} keys")
            for key, value in list(keys.items())[:3]:  # Show first 3
                print(f"    {key}: '{value}' → '{sv_keys[category][key]}'")
            if len(keys) > 3:
                print(f"    ... and {len(keys) - 3} more")
        
        print(f"\n🎯 CONSTANTS TO UPDATE:")
        mapping = self.create_constant_mapping()
        for old_const, new_call in list(mapping.items())[:10]:
            print(f"  '{old_const}' → {new_call}")
        
        print(f"\n✅ READY FOR IMPLEMENTATION!")
        return en_keys, sv_keys, mapping

if __name__ == "__main__":
    translator = DevOpsConstantsTranslator()
    en_keys, sv_keys, mapping = translator.generate_report()
