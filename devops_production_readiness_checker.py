#!/usr/bin/env python3
"""
DevOps Production Readiness Checker - COMPREHENSIVE VERIFICATION
Ensures 100% production readiness for Swedish/English translation system
"""

import re
import json
import os
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import time

class DevOpsProductionReadinessChecker:
    def __init__(self):
        self.frontend_src = Path("axiestudio/src/frontend/src")
        self.en_file = Path("axiestudio/src/frontend/src/locales/en/translation.json")
        self.sv_file = Path("axiestudio/src/frontend/src/locales/sv/translation.json")
        
        # Critical production components that MUST be 100% translated
        self.critical_production_components = [
            "pages/LoginPage/index.tsx",
            "pages/SignUpPage/index.tsx",
            "pages/MainPage/index.tsx",
            "pages/StorePage/index.tsx",
            "pages/SettingsPage/index.tsx",
            "pages/PricingPage/index.tsx",
            "components/core/appHeaderComponent/index.tsx",
            "components/common/crashErrorComponent/index.tsx",
            "modals/shareModal/index.tsx",
            "modals/fileManagerModal/index.tsx",
            "modals/templatesModal/index.tsx",
            "components/ui/sidebar.tsx",
            "components/core/editFlowSettingsComponent/index.tsx"
        ]
        
        # Load existing translations
        self.load_existing_translations()
        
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
    
    def validate_translation_files(self):
        """Validate translation file integrity."""
        print("🔍 VALIDATING TRANSLATION FILES")
        print("-" * 40)
        
        issues = []
        
        # Check file existence
        if not self.en_file.exists():
            issues.append("❌ English translation file missing")
        if not self.sv_file.exists():
            issues.append("❌ Swedish translation file missing")
        
        if issues:
            return issues
        
        # Check JSON validity
        try:
            with open(self.en_file, 'r', encoding='utf-8') as f:
                en_data = json.load(f)
            print("✅ English JSON is valid")
        except Exception as e:
            issues.append(f"❌ English JSON invalid: {e}")
        
        try:
            with open(self.sv_file, 'r', encoding='utf-8') as f:
                sv_data = json.load(f)
            print("✅ Swedish JSON is valid")
        except Exception as e:
            issues.append(f"❌ Swedish JSON invalid: {e}")
        
        # Check key alignment
        en_keys = self.get_all_keys_recursive(self.en_data)
        sv_keys = self.get_all_keys_recursive(self.sv_data)
        
        en_key_set = {key for key, value in en_keys}
        sv_key_set = {key for key, value in sv_keys}
        
        missing_in_swedish = en_key_set - sv_key_set
        missing_in_english = sv_key_set - en_key_set
        
        if missing_in_swedish:
            issues.append(f"❌ {len(missing_in_swedish)} keys missing in Swedish")
        if missing_in_english:
            issues.append(f"❌ {len(missing_in_english)} keys missing in English")
        
        if not missing_in_swedish and not missing_in_english:
            print(f"✅ Perfect key alignment: {len(en_keys)} keys")
        
        # Check for empty translations
        empty_en = [key for key, value in en_keys if not value or (isinstance(value, str) and not value.strip())]
        empty_sv = [key for key, value in sv_keys if not value or (isinstance(value, str) and not value.strip())]
        
        if empty_en:
            issues.append(f"❌ {len(empty_en)} empty English translations")
        if empty_sv:
            issues.append(f"❌ {len(empty_sv)} empty Swedish translations")
        
        print(f"📊 English keys: {len(en_keys)}")
        print(f"📊 Swedish keys: {len(sv_keys)}")
        
        return issues
    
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
    
    def check_critical_component(self, component_path):
        """Check if a critical component is production ready."""
        file_path = self.frontend_src / component_path
        
        if not file_path.exists():
            return {
                'component': component_path,
                'exists': False,
                'has_translation': False,
                'hardcoded_count': 0,
                'status': '❌ FILE NOT FOUND'
            }
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Check translation infrastructure
            has_translation_import = 'react-i18next' in content
            has_use_translation = 'useTranslation' in content
            has_t_function = re.search(r'\bt\s*\(', content)
            
            # Count hardcoded user-facing strings
            hardcoded_patterns = [
                r'"([A-Z][a-zA-Z\s]{4,})"',
                r'placeholder="([^"]{4,})"',
                r'title="([^"]{4,})"',
                r'aria-label="([^"]{4,})"'
            ]
            
            hardcoded_strings = []
            for pattern in hardcoded_patterns:
                matches = re.findall(pattern, content)
                for match in matches:
                    if self.is_user_facing_string(match):
                        hardcoded_strings.append(match)
            
            # Determine status
            if has_translation_import and has_use_translation and len(hardcoded_strings) == 0:
                status = '✅ PRODUCTION READY'
            elif has_translation_import and has_use_translation and len(hardcoded_strings) <= 2:
                status = '🟡 MOSTLY READY'
            elif has_translation_import and has_use_translation:
                status = '🟠 NEEDS WORK'
            else:
                status = '❌ NO TRANSLATION'
            
            return {
                'component': component_path,
                'exists': True,
                'has_translation': has_translation_import and has_use_translation,
                'has_t_function': bool(has_t_function),
                'hardcoded_count': len(hardcoded_strings),
                'hardcoded_samples': hardcoded_strings[:3],
                'status': status
            }
            
        except Exception as e:
            return {
                'component': component_path,
                'exists': True,
                'has_translation': False,
                'hardcoded_count': 0,
                'status': f'❌ ERROR: {e}'
            }
    
    def is_user_facing_string(self, string):
        """Check if string is user-facing."""
        if not string or len(string) < 3:
            return False
        
        # Skip technical indicators
        technical_indicators = [
            'className', 'onClick', 'onChange', 'useState', 'useEffect',
            'import', 'export', 'function', 'const', 'component',
            'http', 'https', 'api', 'json', 'css', 'svg'
        ]
        
        string_lower = string.lower()
        if any(indicator in string_lower for indicator in technical_indicators):
            return False
        
        # Must start with uppercase and contain letters
        return re.match(r'^[A-Z].*[a-zA-Z]', string) is not None
    
    def scan_for_remaining_hardcoded(self):
        """Scan for any remaining hardcoded strings in the entire frontend."""
        print("\n🔍 SCANNING FOR REMAINING HARDCODED STRINGS")
        print("-" * 40)
        
        all_files = []
        for root, dirs, files in os.walk(self.frontend_src):
            dirs[:] = [d for d in dirs if d not in ['node_modules', 'build', 'dist']]
            
            for file in files:
                if file.endswith(('.tsx', '.ts', '.jsx', '.js')):
                    file_path = Path(root) / file
                    if not any(skip in str(file_path) for skip in ['.test.', '.spec.', '.d.ts']):
                        all_files.append(file_path)
        
        files_with_hardcoded = []
        total_hardcoded = 0
        
        for file_path in all_files:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                # Find hardcoded strings
                hardcoded_strings = []
                patterns = [
                    r'"([A-Z][a-zA-Z\s]{4,})"',
                    r'placeholder="([^"]{4,})"',
                    r'title="([^"]{4,})"'
                ]
                
                for pattern in patterns:
                    matches = re.findall(pattern, content)
                    for match in matches:
                        if self.is_user_facing_string(match):
                            hardcoded_strings.append(match)
                
                if hardcoded_strings:
                    rel_path = str(file_path).replace(str(self.frontend_src), '')
                    files_with_hardcoded.append({
                        'file': rel_path,
                        'count': len(hardcoded_strings),
                        'strings': hardcoded_strings[:3]
                    })
                    total_hardcoded += len(hardcoded_strings)
                    
            except Exception:
                continue
        
        print(f"📁 Files scanned: {len(all_files)}")
        print(f"⚠️  Files with hardcoded strings: {len(files_with_hardcoded)}")
        print(f"📊 Total hardcoded strings: {total_hardcoded}")
        
        return files_with_hardcoded, total_hardcoded
    
    def check_i18n_setup(self):
        """Check i18n configuration and setup."""
        print("\n🌐 CHECKING I18N SETUP")
        print("-" * 40)
        
        issues = []
        
        # Check for i18n configuration files
        i18n_config_files = [
            "i18n.ts", "i18n.js", "i18next.config.ts", "i18next.config.js"
        ]
        
        config_found = False
        for config_file in i18n_config_files:
            config_path = self.frontend_src / config_file
            if config_path.exists():
                print(f"✅ Found i18n config: {config_file}")
                config_found = True
                break
        
        if not config_found:
            issues.append("❌ No i18n configuration file found")
        
        # Check for language switching component
        language_switch_patterns = [
            "LanguageSwitch", "LanguageSelector", "LocaleSwitch"
        ]
        
        switch_found = False
        for root, dirs, files in os.walk(self.frontend_src):
            for file in files:
                if any(pattern.lower() in file.lower() for pattern in language_switch_patterns):
                    print(f"✅ Found language switch component: {file}")
                    switch_found = True
                    break
            if switch_found:
                break
        
        if not switch_found:
            issues.append("⚠️  No language switch component found")
        
        return issues
    
    def run_production_readiness_check(self):
        """Run comprehensive production readiness check."""
        print("🚀 DevOps Production Readiness Checker - COMPREHENSIVE VERIFICATION")
        print("=" * 60)
        
        start_time = time.time()
        all_issues = []
        
        # 1. Validate translation files
        translation_issues = self.validate_translation_files()
        all_issues.extend(translation_issues)
        
        # 2. Check critical components
        print("\n🎯 CHECKING CRITICAL PRODUCTION COMPONENTS")
        print("-" * 40)
        
        critical_results = []
        for component in self.critical_production_components:
            result = self.check_critical_component(component)
            critical_results.append(result)
            
            component_name = component.split('/')[-1]
            print(f"  {result['status']} {component_name}")
            
            if result['hardcoded_count'] > 0:
                print(f"    Hardcoded: {result['hardcoded_count']} strings")
                for sample in result.get('hardcoded_samples', []):
                    print(f"      - \"{sample}\"")
        
        # 3. Scan for remaining hardcoded strings
        files_with_hardcoded, total_hardcoded = self.scan_for_remaining_hardcoded()
        
        # 4. Check i18n setup
        i18n_issues = self.check_i18n_setup()
        all_issues.extend(i18n_issues)
        
        # Calculate production readiness score
        critical_ready = len([r for r in critical_results if '✅' in r['status']])
        critical_total = len(critical_results)
        critical_score = (critical_ready / critical_total * 100) if critical_total > 0 else 0
        
        translation_score = 100 if not translation_issues else 50
        hardcoded_score = max(0, 100 - (total_hardcoded * 2))
        i18n_score = 100 if not i18n_issues else 75
        
        overall_score = (critical_score * 0.4 + translation_score * 0.3 + hardcoded_score * 0.2 + i18n_score * 0.1)
        
        # Final report
        total_time = time.time() - start_time
        
        print(f"\n📋 PRODUCTION READINESS REPORT")
        print("=" * 60)
        print(f"🎯 Critical Components: {critical_score:.1f}% ({critical_ready}/{critical_total} ready)")
        print(f"📚 Translation Files: {translation_score:.1f}% ({'✅' if not translation_issues else '⚠️'})")
        print(f"🔍 Hardcoded Strings: {hardcoded_score:.1f}% ({total_hardcoded} remaining)")
        print(f"🌐 i18n Setup: {i18n_score:.1f}% ({'✅' if not i18n_issues else '⚠️'})")
        
        print(f"\n🎖️  OVERALL PRODUCTION SCORE: {overall_score:.1f}%")
        
        # Production status
        if overall_score >= 95:
            status = "🟢 PRODUCTION READY"
            recommendation = "✅ Ready for immediate deployment!"
        elif overall_score >= 85:
            status = "🟡 NEAR PRODUCTION READY"
            recommendation = "⚠️  Minor fixes needed before deployment"
        elif overall_score >= 70:
            status = "🟠 DEVELOPMENT READY"
            recommendation = "🔧 Significant work needed for production"
        else:
            status = "🔴 NOT READY"
            recommendation = "❌ Major issues must be resolved"
        
        print(f"\n🚦 STATUS: {status}")
        print(f"💡 RECOMMENDATION: {recommendation}")
        
        # Show issues if any
        if all_issues:
            print(f"\n⚠️  ISSUES TO RESOLVE:")
            for issue in all_issues:
                print(f"  {issue}")
        
        # Show remaining hardcoded files
        if files_with_hardcoded:
            print(f"\n📄 FILES WITH REMAINING HARDCODED STRINGS:")
            for file_info in files_with_hardcoded[:10]:
                print(f"  {file_info['file']}: {file_info['count']} strings")
        
        print(f"\n⚡ Check completed in {total_time:.2f} seconds")
        
        return overall_score, status, all_issues

if __name__ == "__main__":
    checker = DevOpsProductionReadinessChecker()
    score, status, issues = checker.run_production_readiness_check()
