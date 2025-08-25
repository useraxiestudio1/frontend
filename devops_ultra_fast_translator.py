#!/usr/bin/env python3
"""
DevOps Ultra-Fast Translation Engine - MAXIMUM EFFICIENCY
Processes multiple files simultaneously with intelligent REDO vs MODIFY decisions
"""

import re
import os
import json
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import time

class DevOpsUltraFastTranslator:
    def __init__(self):
        self.frontend_src = Path("axiestudio/src/frontend/src")
        
        # CRITICAL: Files with most user impact (process first)
        self.critical_files = [
            "pages/StorePage/index.tsx",
            "pages/MainPage/pages/homePage/components/McpServerTab.tsx", 
            "pages/FlowPage/components/flowSidebarComponent/components/sidebarFilterComponent/index.tsx",
            "pages/SettingsPage/pages/GeneralPage/components/PasswordForm/index.tsx",
            "components/common/crashErrorComponent/index.tsx",
            "components/core/editFlowSettingsComponent/index.tsx",
            "components/core/csvOutputComponent/index.tsx"
        ]
        
        # Translation patterns for INSTANT replacement
        self.instant_replacements = {
            # Common UI patterns
            r'"Save"': 't("actions.save")',
            r'"Cancel"': 't("actions.cancel")',
            r'"Delete"': 't("actions.delete")',
            r'"Edit"': 't("actions.edit")',
            r'"Copy"': 't("actions.copy")',
            r'"Paste"': 't("actions.paste")',
            r'"Download"': 't("actions.download")',
            r'"Upload"': 't("actions.upload")',
            r'"Close"': 't("actions.close")',
            r'"Open"': 't("actions.open")',
            
            # Status messages
            r'"Loading\.\.\."': 't("status.loading")',
            r'"Building\.\.\."': 't("status.building")',
            r'"Error"': 't("status.error")',
            r'"Success"': 't("status.success")',
            
            # Forms
            r'"Required"': 't("forms.required")',
            r'"Optional"': 't("forms.optional")',
            r'"Submit"': 't("forms.submit")',
            r'"Reset"': 't("forms.reset")',
            
            # Common placeholders
            r'placeholder="Type something\.\.\."': 'placeholder={t("placeholders.typeSomething")}',
            r'placeholder="Search\.\.\."': 'placeholder={t("placeholders.search")}',
            r'placeholder="Enter name\.\.\."': 'placeholder={t("placeholders.enterName")}',
        }
        
    def analyze_file_complexity(self, file_path):
        """Analyze if file should be REDONE or MODIFIED."""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Count hardcoded strings
            hardcoded_count = len(re.findall(r'"[A-Z][a-zA-Z\s]{4,}"', content))
            
            # Check file size
            file_size = len(content)
            
            # Decision matrix
            if hardcoded_count > 15 or file_size > 10000:
                return "REDO", hardcoded_count
            elif hardcoded_count > 5:
                return "HEAVY_MODIFY", hardcoded_count  
            elif hardcoded_count > 0:
                return "LIGHT_MODIFY", hardcoded_count
            else:
                return "SKIP", 0
                
        except Exception:
            return "ERROR", 0
    
    def add_translation_infrastructure(self, content):
        """Add translation import and hook FAST."""
        # Skip if already has translation
        if 'useTranslation' in content:
            return content, False
        
        # Add import after React imports
        import_pattern = r'(import.*?from ["\']react["\'];?)'
        if re.search(import_pattern, content):
            content = re.sub(
                import_pattern,
                r'\1\nimport { useTranslation } from "react-i18next";',
                content,
                count=1
            )
        else:
            # Add at top if no React import
            content = 'import { useTranslation } from "react-i18next";\n' + content
        
        # Add hook to component
        component_pattern = r'(export\s+default\s+function\s+\w+.*?\{|const\s+\w+.*?=.*?\(.*?\)\s*=>\s*\{)'
        if re.search(component_pattern, content):
            content = re.sub(
                component_pattern,
                r'\1\n  const { t } = useTranslation();',
                content,
                count=1
            )
        
        return content, True
    
    def apply_instant_replacements(self, content):
        """Apply instant string replacements."""
        changes = 0
        for pattern, replacement in self.instant_replacements.items():
            if re.search(pattern, content):
                content = re.sub(pattern, replacement, content)
                changes += 1
        return content, changes
    
    def process_file_ultra_fast(self, file_path):
        """Process a single file with maximum efficiency."""
        try:
            start_time = time.time()
            
            # Analyze complexity
            strategy, hardcoded_count = self.analyze_file_complexity(file_path)
            
            if strategy == "SKIP":
                return {
                    'file': file_path,
                    'strategy': strategy,
                    'success': True,
                    'changes': 0,
                    'time': time.time() - start_time,
                    'message': 'No changes needed'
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
            
            # Apply instant replacements
            content, instant_changes = self.apply_instant_replacements(content)
            total_changes += instant_changes
            
            # Write back if changes made
            if content != original_content:
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(content)
            
            return {
                'file': file_path,
                'strategy': strategy,
                'success': True,
                'changes': total_changes,
                'hardcoded_count': hardcoded_count,
                'time': time.time() - start_time,
                'message': f'{total_changes} changes applied'
            }
            
        except Exception as e:
            return {
                'file': file_path,
                'strategy': 'ERROR',
                'success': False,
                'changes': 0,
                'time': time.time() - start_time,
                'message': f'Error: {e}'
            }
    
    def get_all_frontend_files(self):
        """Get all frontend files for processing."""
        files = []
        
        for root, dirs, filenames in os.walk(self.frontend_src):
            for filename in filenames:
                if filename.endswith(('.tsx', '.ts', '.jsx', '.js')):
                    file_path = Path(root) / filename
                    
                    # Skip test files and node_modules
                    if any(skip in str(file_path) for skip in ['.test.', '.spec.', 'node_modules', '.d.ts']):
                        continue
                    
                    files.append(file_path)
        
        return files
    
    def prioritize_files(self, files):
        """Prioritize files by impact."""
        critical = []
        high_priority = []
        normal = []
        
        for file_path in files:
            file_str = str(file_path)
            
            # Critical files
            if any(cf in file_str for cf in self.critical_files):
                critical.append(file_path)
            # High priority (pages, modals, common components)
            elif any(hp in file_str for hp in ['pages/', 'modals/', 'components/common/']):
                high_priority.append(file_path)
            else:
                normal.append(file_path)
        
        return critical + high_priority + normal
    
    def run_ultra_fast_translation(self):
        """Run ultra-fast translation with parallel processing."""
        print("🚀 DevOps Ultra-Fast Translation Engine")
        print("=" * 60)
        
        start_time = time.time()
        
        # Get and prioritize files
        all_files = self.get_all_frontend_files()
        prioritized_files = self.prioritize_files(all_files)
        
        print(f"📁 Total files to process: {len(prioritized_files)}")
        print(f"🎯 Critical files: {len([f for f in prioritized_files if any(cf in str(f) for cf in self.critical_files)])}")
        
        # Process files in parallel (but limit to avoid overwhelming)
        results = []
        batch_size = 10  # Process 10 files at a time
        
        for i in range(0, len(prioritized_files), batch_size):
            batch = prioritized_files[i:i+batch_size]
            
            with ThreadPoolExecutor(max_workers=4) as executor:
                batch_results = list(executor.map(self.process_file_ultra_fast, batch))
                results.extend(batch_results)
            
            # Progress update
            processed = min(i + batch_size, len(prioritized_files))
            print(f"⚡ Processed {processed}/{len(prioritized_files)} files...")
        
        # Analyze results
        successful = [r for r in results if r['success']]
        failed = [r for r in results if not r['success']]
        total_changes = sum(r['changes'] for r in successful)
        
        # Summary
        total_time = time.time() - start_time
        print(f"\n📊 ULTRA-FAST PROCESSING RESULTS:")
        print(f"⚡ Total time: {total_time:.2f} seconds")
        print(f"✅ Files processed successfully: {len(successful)}")
        print(f"❌ Files with errors: {len(failed)}")
        print(f"🔄 Total changes applied: {total_changes}")
        print(f"🚀 Processing speed: {len(prioritized_files)/total_time:.1f} files/second")
        
        # Top performers
        print(f"\n🎯 TOP IMPACT FILES:")
        top_files = sorted(successful, key=lambda x: x['changes'], reverse=True)[:10]
        for result in top_files:
            rel_path = str(result['file']).replace(str(self.frontend_src), '')
            print(f"  {rel_path}: {result['changes']} changes ({result['strategy']})")
        
        print(f"\n✅ Ultra-fast translation completed!")
        return len(successful), total_changes

if __name__ == "__main__":
    translator = DevOpsUltraFastTranslator()
    files_processed, changes_made = translator.run_ultra_fast_translation()
