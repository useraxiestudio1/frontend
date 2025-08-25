#!/usr/bin/env python3
"""
Translation Automation Script for Axie Studio
==============================================

This script automates translation key management for the Axie Studio application.
Features:
- Scan for hardcoded strings in React/TypeScript components
- Extract missing translation keys
- Generate translation files for multiple languages
- Validate translation completeness
- Use embedded Python and Node.js for comprehensive processing

Requirements:
- Embedded Python: C:\Users\mist24lk\Downloads\python-3.13.7-embed-amd64
- Standalone Node.js: C:\Users\mist24lk\Downloads\node-v22.18.0-win-x64
"""

import json
import os
import re
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Set, Tuple

# Configuration
EMBEDDED_PYTHON_PATH = r"C:\Users\mist24lk\Downloads\python-3.13.7-embed-amd64\python.exe"
NODE_JS_PATH = r"C:\Users\mist24lk\Downloads\node-v22.18.0-win-x64\node.exe"
PROJECT_ROOT = Path(__file__).parent
FRONTEND_SRC = PROJECT_ROOT / "src" / "frontend" / "src"
LOCALES_DIR = FRONTEND_SRC / "locales"
ENGLISH_TRANSLATIONS = LOCALES_DIR / "en" / "translation.json"
SWEDISH_TRANSLATIONS = LOCALES_DIR / "sv" / "translation.json"

class TranslationAutomator:
    def __init__(self):
        self.supported_languages = ["en", "sv"]
        self.translations = {}
        self.missing_keys = set()
        self.hardcoded_strings = []
        
    def load_translations(self) -> None:
        """Load existing translations from JSON files."""
        print("📂 Loading existing translations...")
        
        for lang in self.supported_languages:
            translation_file = LOCALES_DIR / lang / "translation.json"
            if translation_file.exists():
                with open(translation_file, 'r', encoding='utf-8') as f:
                    self.translations[lang] = json.load(f)
                print(f"   ✅ Loaded {lang} translations: {self._count_keys(self.translations[lang])} keys")
            else:
                print(f"   ❌ Missing {lang} translation file: {translation_file}")
                self.translations[lang] = {}
    
    def _count_keys(self, obj: dict, prefix: str = "") -> int:
        """Recursively count translation keys."""
        count = 0
        for key, value in obj.items():
            if isinstance(value, dict):
                count += self._count_keys(value, f"{prefix}.{key}" if prefix else key)
            else:
                count += 1
        return count
    
    def scan_hardcoded_strings(self) -> List[Tuple[str, str, int]]:
        """Scan for hardcoded English strings in React/TypeScript files."""
        print("🔍 Scanning for hardcoded strings...")
        
        # Patterns to match hardcoded strings
        patterns = [
            r'"([A-Z][a-zA-Z\s]{3,})"',  # Quoted strings starting with capital
            r"'([A-Z][a-zA-Z\s]{3,})'",  # Single quoted strings
            r'placeholder="([^"]*)"',     # Placeholder attributes
            r'title="([^"]*)"',          # Title attributes
            r'content="([^"]*)"',        # Content attributes
        ]
        
        hardcoded = []
        
        # File extensions to scan
        extensions = ['.tsx', '.ts', '.jsx', '.js']
        
        for ext in extensions:
            for file_path in FRONTEND_SRC.rglob(f'*{ext}'):
                # Skip test files and node_modules
                if 'test' in str(file_path) or 'node_modules' in str(file_path):
                    continue
                    
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                        
                    # Skip files that already use translation (t() function)
                    if 't(' in content and 'useTranslation' in content:
                        continue
                        
                    lines = content.split('\n')
                    for line_num, line in enumerate(lines, 1):
                        for pattern in patterns:
                            matches = re.finditer(pattern, line)
                            for match in matches:
                                text = match.group(1)
                                # Filter out common non-translatable strings
                                if self._is_translatable(text):
                                    hardcoded.append((str(file_path), text, line_num))
                                    
                except (UnicodeDecodeError, PermissionError):
                    continue
        
        self.hardcoded_strings = hardcoded
        print(f"   🎯 Found {len(hardcoded)} potentially hardcoded strings")
        return hardcoded
    
    def _is_translatable(self, text: str) -> bool:
        """Determine if a string should be translated."""
        # Skip common non-translatable patterns
        skip_patterns = [
            r'^[a-z]+$',           # All lowercase (likely CSS classes)
            r'^\d+$',              # Only numbers
            r'^[A-Z_]+$',          # Constants (ALL_CAPS)
            r'^#[a-fA-F0-9]+$',    # Color codes
            r'^\w+\.\w+$',         # Property access (obj.prop)
            r'^https?://',         # URLs
            r'^\w+://',            # Protocols
            r'^[a-z-]+$',          # CSS property names
        ]
        
        # Too short strings
        if len(text) < 3:
            return False
            
        # Check skip patterns
        for pattern in skip_patterns:
            if re.match(pattern, text):
                return False
                
        return True
    
    def find_missing_keys(self) -> Set[str]:
        """Find translation keys that exist in some languages but not others."""
        print("🔍 Finding missing translation keys...")
        
        missing = set()
        
        if len(self.translations) < 2:
            print("   ⚠️  Need at least 2 languages to compare")
            return missing
        
        # Get all keys from all languages
        all_keys = {}
        for lang, translations in self.translations.items():
            all_keys[lang] = set(self._flatten_keys(translations))
        
        # Find keys missing in each language
        for lang in self.supported_languages:
            if lang not in all_keys:
                continue
                
            for other_lang in self.supported_languages:
                if other_lang != lang and other_lang in all_keys:
                    missing_in_lang = all_keys[other_lang] - all_keys[lang]
                    for key in missing_in_lang:
                        missing.add(f"{key} (missing in {lang})")
        
        self.missing_keys = missing
        print(f"   🎯 Found {len(missing)} missing keys")
        return missing
    
    def _flatten_keys(self, obj: dict, prefix: str = "") -> List[str]:
        """Flatten nested translation keys."""
        keys = []
        for key, value in obj.items():
            full_key = f"{prefix}.{key}" if prefix else key
            if isinstance(value, dict):
                keys.extend(self._flatten_keys(value, full_key))
            else:
                keys.append(full_key)
        return keys
    
    def generate_key_suggestions(self, text: str) -> str:
        """Generate a translation key suggestion for a given text."""
        # Convert to camelCase key
        key = re.sub(r'[^\w\s]', '', text)  # Remove punctuation
        key = re.sub(r'\s+', ' ', key)      # Normalize spaces
        words = key.strip().split()
        
        if not words:
            return "unknownKey"
            
        # First word lowercase, rest title case
        key = words[0].lower() + ''.join(word.capitalize() for word in words[1:])
        return key
    
    def validate_translations(self) -> Dict[str, List[str]]:
        """Validate translation files for common issues."""
        print("✅ Validating translations...")
        
        issues = {
            "syntax_errors": [],
            "missing_interpolation": [],
            "extra_interpolation": [],
            "empty_values": []
        }
        
        for lang, translations in self.translations.items():
            # Check for empty values
            empty_keys = self._find_empty_values(translations)
            for key in empty_keys:
                issues["empty_values"].append(f"{lang}: {key}")
        
        # Compare interpolation variables between languages
        if "en" in self.translations and "sv" in self.translations:
            self._check_interpolation_consistency(issues)
        
        # Report issues
        total_issues = sum(len(issues[category]) for category in issues)
        if total_issues > 0:
            print(f"   ⚠️  Found {total_issues} validation issues")
            for category, issue_list in issues.items():
                if issue_list:
                    print(f"      {category.replace('_', ' ').title()}: {len(issue_list)}")
        else:
            print("   ✅ No validation issues found")
        
        return issues
    
    def _find_empty_values(self, obj: dict, prefix: str = "") -> List[str]:
        """Find keys with empty string values."""
        empty = []
        for key, value in obj.items():
            full_key = f"{prefix}.{key}" if prefix else key
            if isinstance(value, dict):
                empty.extend(self._find_empty_values(value, full_key))
            elif isinstance(value, str) and not value.strip():
                empty.append(full_key)
        return empty
    
    def _check_interpolation_consistency(self, issues: Dict[str, List[str]]) -> None:
        """Check that interpolation variables are consistent between languages."""
        en_keys = self._flatten_keys(self.translations["en"])
        sv_keys = self._flatten_keys(self.translations["sv"])
        
        common_keys = set(en_keys) & set(sv_keys)
        
        for key in common_keys:
            en_value = self._get_nested_value(self.translations["en"], key)
            sv_value = self._get_nested_value(self.translations["sv"], key)
            
            if isinstance(en_value, str) and isinstance(sv_value, str):
                en_vars = set(re.findall(r'{{(\w+)}}', en_value))
                sv_vars = set(re.findall(r'{{(\w+)}}', sv_value))
                
                if en_vars != sv_vars:
                    missing_in_sv = en_vars - sv_vars
                    extra_in_sv = sv_vars - en_vars
                    
                    if missing_in_sv:
                        issues["missing_interpolation"].append(f"sv.{key}: missing {missing_in_sv}")
                    if extra_in_sv:
                        issues["extra_interpolation"].append(f"sv.{key}: extra {extra_in_sv}")
    
    def _get_nested_value(self, obj: dict, key: str):
        """Get a value from nested dict using dot notation."""
        keys = key.split('.')
        value = obj
        for k in keys:
            if isinstance(value, dict) and k in value:
                value = value[k]
            else:
                return None
        return value
    
    def run_node_analysis(self) -> Dict:
        """Run Node.js analysis on the codebase."""
        print("🟢 Running Node.js analysis...")
        
        # Create a temporary Node.js script
        node_script = """
const fs = require('fs');
const path = require('path');

function analyzeProject() {
    const results = {
        totalFiles: 0,
        reactFiles: 0,
        translationUsage: 0,
        components: []
    };
    
    function scanDirectory(dir) {
        try {
            const files = fs.readdirSync(dir);
            
            for (const file of files) {
                const filePath = path.join(dir, file);
                const stat = fs.statSync(filePath);
                
                if (stat.isDirectory() && !file.includes('node_modules')) {
                    scanDirectory(filePath);
                } else if (file.match(/\\.(tsx?|jsx?)$/)) {
                    results.totalFiles++;
                    
                    if (file.match(/\\.(tsx|jsx)$/)) {
                        results.reactFiles++;
                    }
                    
                    try {
                        const content = fs.readFileSync(filePath, 'utf8');
                        
                        if (content.includes('useTranslation') || content.includes('t(')) {
                            results.translationUsage++;
                        }
                        
                        // Extract component info
                        const componentMatch = content.match(/(?:export\\s+(?:default\\s+)?function|const)\\s+(\\w+)/);
                        if (componentMatch) {
                            results.components.push({
                                name: componentMatch[1],
                                file: filePath,
                                hasTranslation: content.includes('useTranslation')
                            });
                        }
                    } catch (err) {
                        // Skip files that can't be read
                    }
                }
            }
        } catch (err) {
            // Skip directories that can't be accessed
        }
    }
    
    const srcPath = process.argv[2] || './src/frontend/src';
    scanDirectory(srcPath);
    
    console.log(JSON.stringify(results, null, 2));
}

analyzeProject();
"""
        
        # Write temporary script
        temp_script = PROJECT_ROOT / "temp_node_analysis.js"
        try:
            with open(temp_script, 'w', encoding='utf-8') as f:
                f.write(node_script)
            
            # Run Node.js analysis
            result = subprocess.run(
                [NODE_JS_PATH, str(temp_script), str(FRONTEND_SRC)],
                capture_output=True,
                text=True,
                timeout=30
            )
            
            if result.returncode == 0:
                analysis = json.loads(result.stdout)
                print(f"   📊 Analyzed {analysis['totalFiles']} files")
                print(f"   ⚛️  Found {analysis['reactFiles']} React components")
                print(f"   🌐 {analysis['translationUsage']} files use translations")
                return analysis
            else:
                print(f"   ❌ Node.js analysis failed: {result.stderr}")
                return {}
                
        except (subprocess.TimeoutExpired, json.JSONDecodeError, FileNotFoundError) as e:
            print(f"   ❌ Node.js analysis error: {e}")
            return {}
        finally:
            # Clean up temporary script
            if temp_script.exists():
                temp_script.unlink()
    
    def generate_report(self) -> str:
        """Generate a comprehensive translation report."""
        print("📊 Generating translation report...")
        
        report = []
        report.append("# Axie Studio Translation Report")
        report.append("=" * 50)
        report.append("")
        
        # Translation status
        report.append("## Translation Status")
        for lang in self.supported_languages:
            count = self._count_keys(self.translations.get(lang, {}))
            report.append(f"- **{lang.upper()}**: {count} keys")
        report.append("")
        
        # Missing keys
        if self.missing_keys:
            report.append("## Missing Translation Keys")
            for key in sorted(self.missing_keys):
                report.append(f"- {key}")
            report.append("")
        
        # Hardcoded strings
        if self.hardcoded_strings:
            report.append("## Hardcoded Strings Found")
            report.append(f"Found {len(self.hardcoded_strings)} potentially hardcoded strings:")
            report.append("")
            
            for file_path, text, line_num in self.hardcoded_strings[:20]:  # Limit to first 20
                rel_path = Path(file_path).relative_to(PROJECT_ROOT)
                suggested_key = self.generate_key_suggestions(text)
                report.append(f"**{rel_path}:{line_num}**")
                report.append(f"- Text: `{text}`")
                report.append(f"- Suggested key: `{suggested_key}`")
                report.append("")
        
        # Validation issues
        issues = self.validate_translations()
        if any(issues.values()):
            report.append("## Validation Issues")
            for category, issue_list in issues.items():
                if issue_list:
                    report.append(f"### {category.replace('_', ' ').title()}")
                    for issue in issue_list:
                        report.append(f"- {issue}")
                    report.append("")
        
        # Recommendations
        report.append("## Recommendations")
        report.append("1. 🔧 Replace hardcoded strings with translation keys")
        report.append("2. 🌐 Complete missing translations")
        report.append("3. ✅ Fix validation issues")
        report.append("4. 🔄 Set up automated translation checks in CI/CD")
        report.append("")
        
        report_content = "\n".join(report)
        
        # Save report
        report_file = PROJECT_ROOT / "translation_report.md"
        with open(report_file, 'w', encoding='utf-8') as f:
            f.write(report_content)
        
        print(f"   📄 Report saved to: {report_file}")
        return report_content
    
    def auto_translate_missing_keys(self) -> None:
        """Auto-translate missing keys (placeholder implementation)."""
        print("🤖 Auto-translating missing keys...")
        print("   💡 This would integrate with Google Translate API or similar service")
        print("   💡 For now, marking missing keys for manual translation")
        
        # This is where you could integrate with translation services
        # For demonstration, we'll just create placeholder translations
        
    def run_full_analysis(self) -> None:
        """Run the complete translation analysis pipeline."""
        print("\n🚀 Starting Axie Studio Translation Analysis")
        print("=" * 60)
        
        # Load existing translations
        self.load_translations()
        
        # Run Node.js analysis
        node_analysis = self.run_node_analysis()
        
        # Scan for hardcoded strings
        self.scan_hardcoded_strings()
        
        # Find missing keys
        self.find_missing_keys()
        
        # Validate translations
        self.validate_translations()
        
        # Generate report
        self.generate_report()
        
        # Summary
        print("\n📋 Analysis Summary")
        print("-" * 30)
        print(f"Languages: {len(self.translations)}")
        print(f"Total keys: {sum(self._count_keys(t) for t in self.translations.values())}")
        print(f"Hardcoded strings: {len(self.hardcoded_strings)}")
        print(f"Missing keys: {len(self.missing_keys)}")
        
        if node_analysis:
            print(f"React components: {node_analysis.get('reactFiles', 0)}")
            print(f"Files with translations: {node_analysis.get('translationUsage', 0)}")
        
        print("\n✅ Translation analysis complete!")
        print("📄 Check translation_report.md for detailed results")

def main():
    """Main entry point."""
    print("🔧 Axie Studio Translation Automation Tool")
    print(f"🐍 Using Python: {EMBEDDED_PYTHON_PATH}")
    print(f"🟢 Using Node.js: {NODE_JS_PATH}")
    print(f"📁 Project root: {PROJECT_ROOT}")
    
    # Verify dependencies
    if not Path(EMBEDDED_PYTHON_PATH).exists():
        print(f"❌ Embedded Python not found: {EMBEDDED_PYTHON_PATH}")
        return 1
    
    if not Path(NODE_JS_PATH).exists():
        print(f"❌ Node.js not found: {NODE_JS_PATH}")
        return 1
    
    if not FRONTEND_SRC.exists():
        print(f"❌ Frontend source not found: {FRONTEND_SRC}")
        return 1
    
    # Run analysis
    automator = TranslationAutomator()
    automator.run_full_analysis()
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
