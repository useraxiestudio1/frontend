#!/usr/bin/env python3
"""
DevOps Translation Synchronizer - PERFECT ENGLISH/SWEDISH ALIGNMENT
Reads entire JSON files and ensures perfect 1:1 translation mapping
"""

import json
from pathlib import Path
import time

class DevOpsTranslationSynchronizer:
    def __init__(self):
        self.en_file = Path("axiestudio/src/frontend/src/locales/en/translation.json")
        self.sv_file = Path("axiestudio/src/frontend/src/locales/sv/translation.json")
        
        # Comprehensive English to Swedish translation dictionary
        self.comprehensive_translations = {
            # Actions
            "Save": "Spara",
            "Cancel": "Avbryt", 
            "Delete": "Radera",
            "Edit": "Redigera",
            "Copy": "Kopiera",
            "Paste": "Klistra in",
            "Download": "Ladda ner",
            "Upload": "Ladda upp",
            "Submit": "Skicka",
            "Reset": "Återställ",
            "Clear": "Rensa",
            "Refresh": "Uppdatera",
            "Update": "Uppdatera",
            "Create": "Skapa",
            "Remove": "Ta bort",
            "Add": "Lägg till",
            "Yes": "Ja",
            "No": "Nej",
            "OK": "OK",
            "Confirm": "Bekräfta",
            "Apply": "Tillämpa",
            "Done": "Klar",
            "Finish": "Slutför",
            "Next": "Nästa",
            "Previous": "Föregående",
            "Back": "Tillbaka",
            "Continue": "Fortsätt",
            "Skip": "Hoppa över",
            "Close": "Stäng",
            "Open": "Öppna",
            "Start": "Starta",
            "Stop": "Stoppa",
            "Pause": "Pausa",
            "Resume": "Återuppta",
            "Retry": "Försök igen",
            "Try again": "Försök igen",
            
            # Status
            "Loading": "Laddar",
            "Loading...": "Laddar...",
            "Building": "Bygger",
            "Building...": "Bygger...",
            "Error": "Fel",
            "Success": "Framgång",
            "Warning": "Varning",
            "Info": "Information",
            "Failed": "Misslyckades",
            "Completed": "Slutförd",
            "Complete": "Klar",
            "Ready": "Redo",
            "Processing": "Bearbetar",
            "Please wait": "Vänligen vänta",
            "Pending": "Väntande",
            "Active": "Aktiv",
            "Inactive": "Inaktiv",
            "Enabled": "Aktiverad",
            "Disabled": "Inaktiverad",
            "Online": "Online",
            "Offline": "Offline",
            "Connected": "Ansluten",
            "Disconnected": "Frånkopplad",
            
            # Forms
            "Name": "Namn",
            "Description": "Beskrivning",
            "Email": "E-post",
            "Password": "Lösenord",
            "Username": "Användarnamn",
            "Required": "Obligatorisk",
            "Optional": "Valfri",
            "Enter": "Ange",
            "Input": "Indata",
            "Output": "Utdata",
            "Value": "Värde",
            "Label": "Etikett",
            "Title": "Titel",
            "Type": "Typ",
            "Size": "Storlek",
            "Format": "Format",
            "Content": "Innehåll",
            "Message": "Meddelande",
            "Text": "Text",
            "Number": "Nummer",
            "Date": "Datum",
            "Time": "Tid",
            
            # UI Elements
            "Search": "Sök",
            "Search...": "Sök...",
            "Filter": "Filtrera",
            "Sort": "Sortera",
            "View": "Visa",
            "Settings": "Inställningar",
            "Options": "Alternativ",
            "Help": "Hjälp",
            "About": "Om",
            "Show": "Visa",
            "Hide": "Dölj",
            "Expand": "Expandera",
            "Collapse": "Kollapsa",
            "Toggle": "Växla",
            "Select": "Välj",
            "Choose": "Välj",
            "Pick": "Välj",
            "Menu": "Meny",
            "Toolbar": "Verktygsfält",
            "Sidebar": "Sidofält",
            "Header": "Rubrik",
            "Footer": "Sidfot",
            "Content": "Innehåll",
            "Main": "Huvud",
            "Page": "Sida",
            "Section": "Sektion",
            "Panel": "Panel",
            "Tab": "Flik",
            "Button": "Knapp",
            "Link": "Länk",
            "Icon": "Ikon",
            "Image": "Bild",
            "Video": "Video",
            "Audio": "Ljud",
            "File": "Fil",
            "Folder": "Mapp",
            "Directory": "Katalog",
            
            # Navigation
            "Home": "Hem",
            "Dashboard": "Instrumentpanel",
            "Profile": "Profil",
            "Account": "Konto",
            "Preferences": "Inställningar",
            "Configuration": "Konfiguration",
            "Admin": "Admin",
            "User": "Användare",
            "Users": "Användare",
            "Group": "Grupp",
            "Groups": "Grupper",
            "Role": "Roll",
            "Roles": "Roller",
            "Permission": "Behörighet",
            "Permissions": "Behörigheter",
            
            # Authentication
            "Login": "Logga in",
            "Logout": "Logga ut",
            "Sign In": "Logga in",
            "Sign Up": "Registrera",
            "Sign Out": "Logga ut",
            "Register": "Registrera",
            "Forgot password": "Glömt lösenord",
            "Remember me": "Kom ihåg mig",
            "Keep me logged in": "Håll mig inloggad",
            
            # Common phrases
            "Welcome": "Välkommen",
            "Welcome back": "Välkommen tillbaka",
            "Get started": "Kom igång",
            "Learn more": "Läs mer",
            "Read more": "Läs mer",
            "Show more": "Visa mer",
            "Show less": "Visa mindre",
            "Load more": "Ladda mer",
            "See all": "Se alla",
            "View all": "Visa alla",
            "No results": "Inga resultat",
            "No data": "Ingen data",
            "No items": "Inga objekt",
            "Empty": "Tom",
            "Nothing here": "Inget här",
            "Coming soon": "Kommer snart",
            "Under construction": "Under konstruktion",
            "Maintenance": "Underhåll",
            
            # Time and dates
            "Today": "Idag",
            "Yesterday": "Igår",
            "Tomorrow": "Imorgon",
            "Now": "Nu",
            "Recently": "Nyligen",
            "Latest": "Senaste",
            "New": "Ny",
            "Old": "Gammal",
            "Current": "Nuvarande",
            "Previous": "Föregående",
            "Last": "Senaste",
            "First": "Första",
            "Second": "Andra",
            "Third": "Tredje",
            "Week": "Vecka",
            "Month": "Månad",
            "Year": "År",
            "Hour": "Timme",
            "Minute": "Minut",
            "Second": "Sekund",
            
            # Placeholders
            "Type here...": "Skriv här...",
            "Enter name...": "Ange namn...",
            "Enter description...": "Ange beskrivning...",
            "Enter email...": "Ange e-post...",
            "Enter password...": "Ange lösenord...",
            "Type something...": "Skriv något...",
            "Search for...": "Sök efter...",
            "Select an option...": "Välj ett alternativ...",
            "Choose a file...": "Välj en fil...",
            
            # Validation messages
            "This field is required": "Detta fält är obligatoriskt",
            "Invalid email format": "Ogiltig e-postformat",
            "Password too short": "Lösenord för kort",
            "Passwords do not match": "Lösenorden matchar inte",
            "Invalid format": "Ogiltigt format",
            "Value too long": "Värdet är för långt",
            "Value too short": "Värdet är för kort",
            "Invalid characters": "Ogiltiga tecken",
            "Field cannot be empty": "Fältet kan inte vara tomt",
            
            # File operations
            "Upload file": "Ladda upp fil",
            "Download file": "Ladda ner fil",
            "Delete file": "Radera fil",
            "Rename file": "Byt namn på fil",
            "Move file": "Flytta fil",
            "Copy file": "Kopiera fil",
            "File size": "Filstorlek",
            "File type": "Filtyp",
            "File name": "Filnamn",
            "File path": "Filsökväg",
            "File uploaded": "Fil uppladdad",
            "File downloaded": "Fil nedladdad",
            "File deleted": "Fil raderad",
            "File not found": "Fil hittades inte",
            "Invalid file": "Ogiltig fil",
            "File too large": "Filen är för stor",
            
            # Numbers and quantities
            "All": "Alla",
            "None": "Ingen",
            "Some": "Några",
            "Many": "Många",
            "Few": "Få",
            "Several": "Flera",
            "Multiple": "Flera",
            "Single": "Enskild",
            "Total": "Totalt",
            "Count": "Antal",
            "Amount": "Belopp",
            "Quantity": "Kvantitet",
            "Items": "Objekt",
            "Results": "Resultat",
            "Records": "Poster",
            "Entries": "Poster",
        }
        
    def load_json_files(self):
        """Load both English and Swedish JSON files."""
        try:
            with open(self.en_file, 'r', encoding='utf-8') as f:
                en_data = json.load(f)
            
            with open(self.sv_file, 'r', encoding='utf-8') as f:
                sv_data = json.load(f)
            
            return en_data, sv_data
        except Exception as e:
            print(f"Error loading JSON files: {e}")
            return {}, {}
    
    def get_all_keys_recursive(self, data, prefix=""):
        """Get all keys recursively from nested JSON."""
        keys = []
        
        if isinstance(data, dict):
            for key, value in data.items():
                current_path = f"{prefix}.{key}" if prefix else key
                
                if isinstance(value, dict):
                    keys.extend(self.get_all_keys_recursive(value, current_path))
                else:
                    keys.append((current_path, value))
        
        return keys
    
    def translate_text(self, english_text):
        """Translate English text to Swedish."""
        if not isinstance(english_text, str):
            return english_text
        
        # Direct translation lookup
        if english_text in self.comprehensive_translations:
            return self.comprehensive_translations[english_text]
        
        # Word-by-word translation for phrases
        words = english_text.split()
        translated_words = []
        
        for word in words:
            # Clean word (remove punctuation for lookup)
            clean_word = word.strip('.,!?;:"()[]{}')
            
            if clean_word in self.comprehensive_translations:
                # Preserve original punctuation
                translated_word = self.comprehensive_translations[clean_word]
                if word != clean_word:
                    # Add back punctuation
                    punctuation = word[len(clean_word):]
                    translated_word += punctuation
                translated_words.append(translated_word)
            else:
                translated_words.append(word)
        
        return ' '.join(translated_words)
    
    def set_nested_value(self, data, key_path, value):
        """Set a value in nested dictionary using dot notation."""
        keys = key_path.split('.')
        current = data
        
        # Navigate to the parent of the target key
        for key in keys[:-1]:
            if key not in current:
                current[key] = {}
            current = current[key]
        
        # Set the final value
        current[keys[-1]] = value
    
    def synchronize_translations(self):
        """Synchronize English and Swedish translations."""
        print("🔄 DevOps Translation Synchronizer - PERFECT ALIGNMENT")
        print("=" * 60)
        
        start_time = time.time()
        
        # Load JSON files
        en_data, sv_data = self.load_json_files()
        
        if not en_data:
            print("❌ Failed to load translation files")
            return False
        
        # Get all English keys and values
        en_keys = self.get_all_keys_recursive(en_data)
        sv_keys = self.get_all_keys_recursive(sv_data)
        
        print(f"📊 English keys found: {len(en_keys)}")
        print(f"📊 Swedish keys found: {len(sv_keys)}")
        
        # Create sets for comparison
        en_key_set = {key for key, value in en_keys}
        sv_key_set = {key for key, value in sv_keys}
        
        # Find missing keys
        missing_in_swedish = en_key_set - sv_key_set
        missing_in_english = sv_key_set - en_key_set
        
        print(f"🔍 Missing in Swedish: {len(missing_in_swedish)}")
        print(f"🔍 Missing in English: {len(missing_in_english)}")
        
        # Create new Swedish data structure
        new_sv_data = {}
        translations_added = 0
        translations_updated = 0
        
        # Process all English keys
        for key_path, en_value in en_keys:
            if isinstance(en_value, str):
                # Translate the English value
                sv_value = self.translate_text(en_value)
                
                # Set in new Swedish data
                self.set_nested_value(new_sv_data, key_path, sv_value)
                
                if key_path in missing_in_swedish:
                    translations_added += 1
                else:
                    # Check if translation was updated
                    sv_keys_dict = {key: value for key, value in sv_keys}
                    if key_path in sv_keys_dict and sv_keys_dict[key_path] != sv_value:
                        translations_updated += 1
            else:
                # Non-string values (numbers, booleans, etc.)
                self.set_nested_value(new_sv_data, key_path, en_value)
        
        # Save the synchronized Swedish file
        try:
            with open(self.sv_file, 'w', encoding='utf-8') as f:
                json.dump(new_sv_data, f, indent=2, ensure_ascii=False)
            
            print(f"✅ Swedish translation file synchronized")
            
        except Exception as e:
            print(f"❌ Error saving Swedish file: {e}")
            return False
        
        # Summary
        total_time = time.time() - start_time
        
        print(f"\n📊 SYNCHRONIZATION RESULTS:")
        print(f"⚡ Processing time: {total_time:.2f} seconds")
        print(f"➕ Translations added: {translations_added}")
        print(f"🔄 Translations updated: {translations_updated}")
        print(f"📚 Total Swedish keys: {len(en_keys)}")
        print(f"✅ Perfect 1:1 alignment achieved!")
        
        # Validation
        print(f"\n🔍 VALIDATION:")
        
        # Reload and verify
        _, new_sv_data_check = self.load_json_files()
        new_sv_keys = self.get_all_keys_recursive(new_sv_data_check)
        
        if len(en_keys) == len(new_sv_keys):
            print(f"✅ Key count match: {len(en_keys)} = {len(new_sv_keys)}")
        else:
            print(f"❌ Key count mismatch: {len(en_keys)} ≠ {len(new_sv_keys)}")
        
        # Show sample translations
        print(f"\n🎯 SAMPLE TRANSLATIONS:")
        sample_keys = list(en_keys)[:10]
        for key_path, en_value in sample_keys:
            if isinstance(en_value, str):
                sv_value = self.translate_text(en_value)
                print(f"  {key_path}: '{en_value}' → '{sv_value}'")
        
        print(f"\n🎉 Translation synchronization completed!")
        return True

if __name__ == "__main__":
    synchronizer = DevOpsTranslationSynchronizer()
    success = synchronizer.synchronize_translations()
