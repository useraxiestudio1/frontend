#!/usr/bin/env python3
"""
DevOps Frontend Translation Scanner - Professional Grade
Scans frontend components for hardcoded user-facing strings
"""

import re
import os
from pathlib import Path

class DevOpsFrontendScanner:
    def __init__(self):
        self.frontend_src = Path("axiestudio/src/frontend/src")
        self.hardcoded_patterns = [
            r'"[A-Z][a-zA-Z\s]{4,}"',  # Quoted strings starting with capital
            r"'[A-Z][a-zA-Z\s]{4,}'",  # Single quoted strings
            r'placeholder="[^"]*"',     # Placeholder attributes
            r'title="[^"]*"',          # Title attributes
            r'aria-label="[^"]*"',     # Aria labels
            r'alt="[^"]*"',            # Alt text
        ]
        
        # Exclude technical/code files
        self.exclude_patterns = [
            r'\.test\.',
            r'\.spec\.',
            r'\.d\.ts$',
            r'constants\.ts$',  # Already handled
            r'types\.ts$',
            r'utils\.ts$',
            r'index\.ts$',
        ]
        
        # Priority components to scan first
        self.priority_dirs = [
            "components/common",
            "components/core", 
            "pages",
            "modals",
        ]
        
    def should_exclude_file(self, file_path):
        """Check if file should be excluded from scanning."""
        file_str = str(file_path)
        for pattern in self.exclude_patterns:
            if re.search(pattern, file_str):
                return True
        return False
    
    def extract_hardcoded_strings(self, content):
        """Extract hardcoded strings from file content."""
        found_strings = []
        
        for pattern in self.hardcoded_patterns:
            matches = re.findall(pattern, content)
            for match in matches:
                # Clean up the match
                clean_match = match.strip('"\'').strip()
                if len(clean_match) > 3 and not self.is_technical_string(clean_match):
                    found_strings.append({
                        'string': clean_match,
                        'pattern': pattern,
                        'full_match': match
                    })
        
        return found_strings
    
    def is_technical_string(self, string):
        """Check if string is technical/code-related and should not be translated."""
        technical_indicators = [
            'className', 'onClick', 'onChange', 'onSubmit', 'useState',
            'useEffect', 'import', 'export', 'function', 'const', 'let',
            'var', 'return', 'if', 'else', 'for', 'while', 'switch',
            'case', 'break', 'continue', 'try', 'catch', 'finally',
            'async', 'await', 'Promise', 'Array', 'Object', 'String',
            'Number', 'Boolean', 'null', 'undefined', 'true', 'false',
            'console', 'log', 'error', 'warn', 'info', 'debug',
            'http', 'https', 'api', 'json', 'xml', 'html', 'css',
            'javascript', 'typescript', 'react', 'node', 'npm',
            'px', 'rem', 'em', '%', 'vh', 'vw', 'rgb', 'rgba',
            'flex', 'grid', 'absolute', 'relative', 'fixed',
            'hidden', 'visible', 'block', 'inline', 'none',
        ]
        
        string_lower = string.lower()
        return any(indicator in string_lower for indicator in technical_indicators)
    
    def scan_file(self, file_path):
        """Scan a single file for hardcoded strings."""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Check if file already has translation import
            has_translation = 'useTranslation' in content or 'import.*i18n' in content
            
            hardcoded_strings = self.extract_hardcoded_strings(content)
            
            if hardcoded_strings:
                return {
                    'file': file_path,
                    'has_translation': has_translation,
                    'strings': hardcoded_strings,
                    'count': len(hardcoded_strings)
                }
        except Exception as e:
            print(f"Error scanning {file_path}: {e}")
        
        return None
    
    def scan_directory(self, directory):
        """Scan all files in a directory."""
        results = []
        
        for root, dirs, files in os.walk(directory):
            for file in files:
                if file.endswith(('.tsx', '.ts', '.jsx', '.js')):
                    file_path = Path(root) / file
                    
                    if not self.should_exclude_file(file_path):
                        result = self.scan_file(file_path)
                        if result:
                            results.append(result)
        
        return results
    
    def generate_comprehensive_report(self):
        """Generate comprehensive scan report."""
        print("🚀 DevOps Frontend Translation Scanner")
        print("=" * 60)
        
        all_results = []
        
        # Scan priority directories first
        for priority_dir in self.priority_dirs:
            dir_path = self.frontend_src / priority_dir
            if dir_path.exists():
                print(f"\n📂 Scanning: {priority_dir}")
                results = self.scan_directory(dir_path)
                all_results.extend(results)
                
                if results:
                    print(f"  Found {len(results)} files with hardcoded strings")
                    for result in results[:3]:  # Show first 3
                        rel_path = str(result['file']).replace(str(self.frontend_src), '')
                        print(f"    {rel_path}: {result['count']} strings")
                else:
                    print(f"  ✅ No hardcoded strings found")
        
        # Summary
        print(f"\n📊 SCAN SUMMARY:")
        print(f"Total files with hardcoded strings: {len(all_results)}")
        total_strings = sum(r['count'] for r in all_results)
        print(f"Total hardcoded strings found: {total_strings}")
        
        # Files needing translation import
        needs_import = [r for r in all_results if not r['has_translation']]
        print(f"Files needing translation import: {len(needs_import)}")
        
        # Top offenders
        print(f"\n🎯 TOP FILES TO FIX:")
        sorted_results = sorted(all_results, key=lambda x: x['count'], reverse=True)
        for result in sorted_results[:5]:
            rel_path = str(result['file']).replace(str(self.frontend_src), '')
            status = "✅ Has i18n" if result['has_translation'] else "❌ Needs i18n"
            print(f"  {rel_path}: {result['count']} strings ({status})")
            
            # Show sample strings
            for string_info in result['strings'][:2]:
                print(f"    - '{string_info['string']}'")
        
        print(f"\n🚀 NEXT ACTIONS:")
        print("1. Add translation imports to files without them")
        print("2. Create translation keys for hardcoded strings")
        print("3. Replace hardcoded strings with t() calls")
        print("4. Test language switching functionality")
        
        return all_results

if __name__ == "__main__":
    scanner = DevOpsFrontendScanner()
    results = scanner.generate_comprehensive_report()
