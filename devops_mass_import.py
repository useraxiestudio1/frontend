#!/usr/bin/env python3
"""
DevOps Mass Translation Import - Professional Grade
Systematically adds translation imports to high-priority frontend components
"""

import re
import os
from pathlib import Path

class DevOpsMassImporter:
    def __init__(self):
        self.frontend_src = Path("axiestudio/src/frontend/src")
        
        # High-priority directories for translation
        self.priority_dirs = [
            "pages",
            "components/common", 
            "components/core",
            "modals",
            "components/ui"
        ]
        
        # Files that definitely need translation (user-facing)
        self.priority_files = [
            "LoginPage",
            "SignUpPage", 
            "StorePage",
            "MainPage",
            "AdminPage",
            "SettingsPage",
            "McpServerTab",
            "FlowPage",
            "ChatPage"
        ]
        
    def has_translation_import(self, content):
        """Check if file already has translation import."""
        return 'useTranslation' in content or 'import.*i18n' in content
    
    def has_user_facing_strings(self, content):
        """Check if file has user-facing strings that need translation."""
        patterns = [
            r'"[A-Z][a-zA-Z\s]{4,}"',  # Quoted strings starting with capital
            r'placeholder="[^"]*"',     # Placeholder attributes
            r'title="[^"]*"',          # Title attributes
            r'aria-label="[^"]*"',     # Aria labels
        ]
        
        for pattern in patterns:
            if re.search(pattern, content):
                return True
        return False
    
    def add_translation_import(self, content):
        """Add translation import to file content."""
        # Check if already has import
        if self.has_translation_import(content):
            return content, False
        
        # Find the best place to add import (after React imports)
        lines = content.split('\n')
        import_line_index = -1
        
        # Look for React imports first
        for i, line in enumerate(lines):
            if 'import' in line and ('react' in line.lower() or 'React' in line):
                import_line_index = i
                break
        
        # If no React import, find any import
        if import_line_index == -1:
            for i, line in enumerate(lines):
                if line.strip().startswith('import'):
                    import_line_index = i
        
        # Add translation import
        if import_line_index >= 0:
            translation_import = 'import { useTranslation } from "react-i18next";'
            lines.insert(import_line_index + 1, translation_import)
            return '\n'.join(lines), True
        
        return content, False
    
    def add_translation_hook(self, content):
        """Add translation hook to component."""
        # Find component function/const declaration
        patterns = [
            r'(export\s+default\s+function\s+\w+.*?\{)',
            r'(const\s+\w+.*?=.*?\(.*?\)\s*=>\s*\{)',
            r'(function\s+\w+.*?\{)'
        ]
        
        for pattern in patterns:
            match = re.search(pattern, content, re.MULTILINE | re.DOTALL)
            if match:
                # Add translation hook after the opening brace
                hook_line = '  const { t } = useTranslation();'
                
                # Find the position after the opening brace
                start_pos = match.end()
                
                # Insert the hook
                new_content = content[:start_pos] + '\n' + hook_line + content[start_pos:]
                return new_content, True
        
        return content, False
    
    def process_file(self, file_path):
        """Process a single file to add translation support."""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Skip if no user-facing strings
            if not self.has_user_facing_strings(content):
                return False, "No user-facing strings"
            
            # Skip if already has translation
            if self.has_translation_import(content):
                return False, "Already has translation"
            
            # Add import
            content, import_added = self.add_translation_import(content)
            if not import_added:
                return False, "Could not add import"
            
            # Add hook (only for React components)
            if '.tsx' in str(file_path) or '.jsx' in str(file_path):
                content, hook_added = self.add_translation_hook(content)
                if not hook_added:
                    return False, "Could not add hook"
            
            # Write back to file
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
            
            return True, "Translation support added"
            
        except Exception as e:
            return False, f"Error: {e}"
    
    def scan_and_process_priority_files(self):
        """Scan and process high-priority files."""
        print("🚀 DevOps Mass Translation Import")
        print("=" * 60)
        
        processed_files = []
        
        # Process priority directories
        for priority_dir in self.priority_dirs:
            dir_path = self.frontend_src / priority_dir
            if not dir_path.exists():
                continue
                
            print(f"\n📂 Processing: {priority_dir}")
            
            for root, dirs, files in os.walk(dir_path):
                for file in files:
                    if file.endswith(('.tsx', '.ts', '.jsx', '.js')):
                        file_path = Path(root) / file
                        
                        # Check if it's a priority file
                        is_priority = any(pf in str(file_path) for pf in self.priority_files)
                        
                        if is_priority or any(pf in file for pf in self.priority_files):
                            success, message = self.process_file(file_path)
                            
                            rel_path = str(file_path).replace(str(self.frontend_src), '')
                            
                            if success:
                                print(f"  ✅ {rel_path}: {message}")
                                processed_files.append(file_path)
                            else:
                                print(f"  ⚠️  {rel_path}: {message}")
        
        # Summary
        print(f"\n📊 PROCESSING SUMMARY:")
        print(f"Files processed successfully: {len(processed_files)}")
        
        if processed_files:
            print(f"\n🎯 SUCCESSFULLY PROCESSED FILES:")
            for file_path in processed_files[:10]:  # Show first 10
                rel_path = str(file_path).replace(str(self.frontend_src), '')
                print(f"  - {rel_path}")
            
            if len(processed_files) > 10:
                print(f"  ... and {len(processed_files) - 10} more")
        
        print(f"\n✅ Mass import completed!")
        return len(processed_files)

if __name__ == "__main__":
    importer = DevOpsMassImporter()
    count = importer.scan_and_process_priority_files()
