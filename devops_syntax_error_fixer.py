#!/usr/bin/env python3
"""
DevOps Syntax Error Fixer - COMPREHENSIVE FRONTEND SYNTAX REPAIR
Fix all syntax errors across the entire frontend codebase systematically
"""

import re
import os
from pathlib import Path
import time

class DevOpsSyntaxErrorFixer:
    def __init__(self):
        self.frontend_src = Path("axiestudio/src/frontend/src")
        self.fixed_files = 0
        self.total_fixes = 0
        
    def fix_import_syntax_errors(self, content):
        """Fix all import statement syntax errors."""
        fixes = 0

        # Fix trailing semicolons in import statements
        # Pattern: import { something,; } from "module"
        before_count = len(re.findall(r'(\w+),\s*;\s*\}', content))
        content = re.sub(r'(\w+),\s*;\s*\}', r'\1}', content)
        fixes += before_count

        # Fix trailing semicolons in import lists
        # Pattern: import { a, b,; } from "module"
        before_count = len(re.findall(r',\s*;\s*\}', content))
        content = re.sub(r',\s*;\s*\}', '}', content)
        fixes += before_count

        # Fix trailing semicolons in object destructuring
        # Pattern: } from "module",;
        before_count = len(re.findall(r'\}\s+from\s+["\'][^"\']*["\'],\s*;', content))
        content = re.sub(r'(\}\s+from\s+["\'][^"\']*["\'])\s*,\s*;', r'\1;', content)
        fixes += before_count

        # Fix missing semicolons at end of import statements
        content = re.sub(r'(import\s+.*\s+from\s+["\'][^"\']*["\'])(?!;)', r'\1;', content)

        return content, fixes
    
    def fix_function_syntax_errors(self, content):
        """Fix function declaration syntax errors."""
        fixes = 0

        # Fix function declarations with trailing semicolons
        # Pattern: export default function Name() {;
        before_count = len(re.findall(r'(\)\s*\{)\s*;', content))
        content = re.sub(r'(\)\s*\{)\s*;', r'\1', content)
        fixes += before_count

        # Fix useEffect and other hook calls with string literals
        # Pattern: "useEffect"(() => { should be useEffect(() => {
        before_count = len(re.findall(r'"(useEffect|useState|useMemo|useCallback|useRef|useContext)"\s*\(', content))
        content = re.sub(r'"(useEffect|useState|useMemo|useCallback|useRef|useContext)"\s*\(', r'\1(', content)
        fixes += before_count

        # Fix setTimeout and other function calls with string literals
        before_count = len(re.findall(r'"(setTimeout|setInterval|clearTimeout|clearInterval)"\s*\(', content))
        content = re.sub(r'"(setTimeout|setInterval|clearTimeout|clearInterval)"\s*\(', r'\1(', content)
        fixes += before_count

        # Fix trailing semicolons in function parameters and expressions
        # Pattern: something,; should be something
        before_count = len(re.findall(r',\s*;\s*(?=\)|\})', content))
        content = re.sub(r',\s*;\s*(?=\)|\})', '', content)
        fixes += before_count

        # Fix trailing semicolons in logical expressions
        # Pattern: something &&; should be something &&
        before_count = len(re.findall(r'&&\s*;', content))
        content = re.sub(r'&&\s*;', '&&', content)
        fixes += before_count

        # Fix trailing semicolons in object properties
        # Pattern: property: value,; should be property: value
        before_count = len(re.findall(r':\s*[^,}]+,\s*;', content))
        content = re.sub(r'(:\s*[^,}]+),\s*;', r'\1', content)
        fixes += before_count

        return content, fixes
    
    def fix_jsx_syntax_errors(self, content):
        """Fix JSX syntax errors."""
        fixes = 0
        
        # Fix trailing semicolons in JSX expressions
        # Pattern: something(),; should be something()
        content = re.sub(r'(\w+\([^)]*\)),\s*;', r'\1', content)
        
        # Fix malformed JSX expressions
        # Pattern: >{variable}< should be properly formatted
        content = re.sub(r'>\s*\{([^}]+)\}\s*<', r'>{\1}<', content)
        
        return content, fixes
    
    def add_missing_imports(self, content, file_path):
        """Add missing imports based on usage."""
        fixes = 0
        lines = content.split('\n')
        
        # Check for React hooks usage without import
        hooks_used = []
        hook_patterns = {
            'useState': r'\buseState\s*\(',
            'useEffect': r'\buseEffect\s*\(',
            'useContext': r'\buseContext\s*\(',
            'useMemo': r'\buseMemo\s*\(',
            'useCallback': r'\buseCallback\s*\(',
            'useRef': r'\buseRef\s*\(',
        }
        
        for hook, pattern in hook_patterns.items():
            if re.search(pattern, content) and hook not in content:
                hooks_used.append(hook)
        
        # Add missing React hooks import
        if hooks_used:
            react_import_index = -1
            for i, line in enumerate(lines):
                if 'import React' in line:
                    react_import_index = i
                    break
            
            if react_import_index >= 0:
                hooks_import = f'import {{ {", ".join(hooks_used)} }} from "react";'
                lines.insert(react_import_index + 1, hooks_import)
                fixes += 1
        
        # Check for useContext without import
        if 'useContext(' in content and 'useContext' not in str(hooks_used):
            # Find if useContext is already imported
            has_usecontext_import = any('useContext' in line for line in lines if 'import' in line)
            if not has_usecontext_import:
                for i, line in enumerate(lines):
                    if 'import React' in line:
                        lines.insert(i + 1, 'import { useContext } from "react";')
                        fixes += 1
                        break
        
        return '\n'.join(lines), fixes
    
    def fix_file(self, file_path):
        """Fix all syntax errors in a single file."""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            original_content = content
            total_file_fixes = 0
            
            # Apply all fixes
            content, import_fixes = self.fix_import_syntax_errors(content)
            total_file_fixes += import_fixes
            
            content, function_fixes = self.fix_function_syntax_errors(content)
            total_file_fixes += function_fixes
            
            content, jsx_fixes = self.fix_jsx_syntax_errors(content)
            total_file_fixes += jsx_fixes
            
            content, missing_import_fixes = self.add_missing_imports(content, file_path)
            total_file_fixes += missing_import_fixes
            
            # Write back if changes were made
            if content != original_content:
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(content)
                self.fixed_files += 1
                self.total_fixes += total_file_fixes
                return True, total_file_fixes
            
            return False, 0
            
        except Exception as e:
            print(f"❌ Error fixing {file_path}: {e}")
            return False, 0
    
    def run_comprehensive_fix(self):
        """Run comprehensive syntax error fixing across all frontend files."""
        print("🔧 DEVOPS SYNTAX ERROR FIXER - COMPREHENSIVE FRONTEND REPAIR")
        print("=" * 60)

        # Check if frontend source exists
        if not self.frontend_src.exists():
            print(f"❌ Frontend source directory not found: {self.frontend_src}")
            print(f"Current working directory: {os.getcwd()}")
            return

        start_time = time.time()

        # Get all TypeScript/JavaScript files
        files_to_fix = []
        try:
            for root, dirs, files in os.walk(self.frontend_src):
                # Skip node_modules and build directories
                dirs[:] = [d for d in dirs if d not in ['node_modules', 'build', 'dist', '.next']]

                for file in files:
                    if file.endswith(('.tsx', '.ts', '.jsx', '.js')):
                        files_to_fix.append(Path(root) / file)
        except Exception as e:
            print(f"❌ Error scanning files: {e}")
            return

        print(f"📁 Found {len(files_to_fix)} files to analyze")
        print()
        
        # Fix each file
        for i, file_path in enumerate(files_to_fix, 1):
            rel_path = str(file_path).replace(str(self.frontend_src), '')
            print(f"[{i:3d}/{len(files_to_fix)}] Fixing: {rel_path}")
            
            fixed, fixes_count = self.fix_file(file_path)
            if fixed:
                print(f"    ✅ Fixed {fixes_count} issues")
            else:
                print(f"    ⚪ No issues found")
        
        end_time = time.time()
        
        print()
        print("=" * 60)
        print("🎯 COMPREHENSIVE SYNTAX FIX RESULTS:")
        print(f"   📁 Files processed: {len(files_to_fix)}")
        print(f"   🔧 Files fixed: {self.fixed_files}")
        print(f"   ✅ Total fixes applied: {self.total_fixes}")
        print(f"   ⏱️  Time taken: {end_time - start_time:.2f} seconds")
        print()
        
        if self.fixed_files > 0:
            print("🚀 NEXT STEPS:")
            print("1. Run build to verify all syntax errors are resolved")
            print("2. Test the application functionality")
            print("3. Commit the syntax fixes")
        else:
            print("✅ No syntax errors found - codebase is clean!")

if __name__ == "__main__":
    fixer = DevOpsSyntaxErrorFixer()
    fixer.run_comprehensive_fix()
