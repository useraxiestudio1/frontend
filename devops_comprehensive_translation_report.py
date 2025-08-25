#!/usr/bin/env python3
"""
DevOps Comprehensive Translation Report - DETAILED ANALYSIS
Complete analysis of ALL files in /src/frontend/src for translation status
"""

import re
import json
import os
from pathlib import Path
from collections import defaultdict
import time

class DevOpsComprehensiveTranslationReport:
    def __init__(self):
        self.frontend_src = Path("axiestudio/src/frontend/src")
        self.en_file = Path("axiestudio/src/frontend/src/locales/en/translation.json")
        self.sv_file = Path("axiestudio/src/frontend/src/locales/sv/translation.json")
        
        # Load translation files
        self.load_translation_files()
        
        # Categories for detailed analysis
        self.file_categories = {
            'pages': [],
            'components': [],
            'modals': [],
            'controllers': [],
            'stores': [],
            'types': [],
            'utils': [],
            'constants': [],
            'hooks': [],
            'other': []
        }
        
        # Translation status tracking
        self.translation_stats = {
            'total_files': 0,
            'files_with_translation': 0,
            'files_with_hardcoded': 0,
            'files_fully_translated': 0,
            'files_partially_translated': 0,
            'files_no_translation': 0,
            'total_hardcoded_strings': 0,
            'total_translation_keys': 0
        }
        
    def load_translation_files(self):
        """Load translation files and count keys."""
        try:
            with open(self.en_file, 'r', encoding='utf-8') as f:
                self.en_data = json.load(f)
            with open(self.sv_file, 'r', encoding='utf-8') as f:
                self.sv_data = json.load(f)
            
            self.en_keys = self.count_translation_keys(self.en_data)
            self.sv_keys = self.count_translation_keys(self.sv_data)
            
        except Exception as e:
            print(f"Error loading translation files: {e}")
            self.en_data = {}
            self.sv_data = {}
            self.en_keys = 0
            self.sv_keys = 0
    
    def count_translation_keys(self, data):
        """Count total translation keys recursively."""
        def count_keys(obj):
            if isinstance(obj, dict):
                count = 0
                for value in obj.values():
                    if isinstance(value, dict):
                        count += count_keys(value)
                    else:
                        count += 1
                return count
            return 0
        return count_keys(data)
    
    def categorize_file(self, file_path):
        """Categorize file based on path."""
        path_str = str(file_path).lower()
        
        if 'pages/' in path_str:
            return 'pages'
        elif 'components/' in path_str:
            return 'components'
        elif 'modals/' in path_str:
            return 'modals'
        elif 'controllers/' in path_str:
            return 'controllers'
        elif 'stores/' in path_str:
            return 'stores'
        elif 'types/' in path_str:
            return 'types'
        elif 'utils/' in path_str or 'helpers/' in path_str:
            return 'utils'
        elif 'constants/' in path_str:
            return 'constants'
        elif 'hooks/' in path_str:
            return 'hooks'
        else:
            return 'other'
    
    def is_user_facing_string(self, string):
        """Determine if a string is user-facing."""
        if not string or len(string) < 3:
            return False
        
        # Skip technical indicators
        technical_indicators = [
            'className', 'onClick', 'onChange', 'useState', 'useEffect',
            'import', 'export', 'function', 'const', 'component',
            'http', 'https', 'api', 'json', 'css', 'svg', 'px', 'rem',
            'typeof', 'instanceof', 'Promise', 'Array', 'Object', 'String',
            'Number', 'Boolean', 'Date', 'RegExp', 'Error', 'Math',
            'console', 'log', 'warn', 'error', 'debug', 'info'
        ]
        
        string_lower = string.lower()
        if any(indicator in string_lower for indicator in technical_indicators):
            return False
        
        # Skip file paths, URLs, and technical patterns
        if ('/' in string or '\\' in string or 
            '.' in string and len(string.split('.')) > 2 or
            string.startswith('#') or
            re.match(r'^[a-z]+[A-Z]', string) or  # camelCase
            string.isupper() and len(string) > 1):  # CONSTANTS
            return False
        
        # Must start with uppercase and contain letters
        return re.match(r'^[A-Z].*[a-zA-Z]', string) is not None
    
    def analyze_file(self, file_path):
        """Analyze a single file for translation status."""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Check translation infrastructure
            has_translation_import = 'react-i18next' in content
            has_use_translation = 'useTranslation' in content
            has_t_function = bool(re.search(r'\bt\s*\(', content))
            
            # Find hardcoded user-facing strings
            hardcoded_patterns = [
                r'"([A-Z][a-zA-Z\s]{4,})"',
                r'placeholder="([^"]{4,})"',
                r'title="([^"]{4,})"',
                r'aria-label="([^"]{4,})"',
                r'alt="([^"]{4,})"',
                r'`([A-Z][a-zA-Z\s]{4,})`'
            ]
            
            all_strings = []
            for pattern in hardcoded_patterns:
                matches = re.findall(pattern, content, re.MULTILINE)
                all_strings.extend(matches)
            
            # Filter for actual user-facing strings
            user_facing_strings = []
            for string in all_strings:
                if self.is_user_facing_string(string):
                    user_facing_strings.append(string)
            
            # Remove duplicates
            unique_strings = list(set(user_facing_strings))
            
            # Count translation usage
            translation_calls = len(re.findall(r'\bt\s*\(["\']', content))
            
            # Determine translation status
            if has_translation_import and has_use_translation and len(unique_strings) == 0:
                status = 'FULLY_TRANSLATED'
            elif has_translation_import and has_use_translation and len(unique_strings) <= 3:
                status = 'MOSTLY_TRANSLATED'
            elif has_translation_import and has_use_translation:
                status = 'PARTIALLY_TRANSLATED'
            elif len(unique_strings) == 0:
                status = 'NO_USER_STRINGS'
            else:
                status = 'NOT_TRANSLATED'
            
            return {
                'file': file_path,
                'relative_path': str(file_path).replace(str(self.frontend_src), ''),
                'category': self.categorize_file(file_path),
                'has_translation_import': has_translation_import,
                'has_use_translation': has_use_translation,
                'has_t_function': has_t_function,
                'hardcoded_strings': unique_strings,
                'hardcoded_count': len(unique_strings),
                'translation_calls': translation_calls,
                'status': status,
                'file_size': len(content),
                'line_count': content.count('\n') + 1
            }
            
        except Exception as e:
            return {
                'file': file_path,
                'relative_path': str(file_path).replace(str(self.frontend_src), ''),
                'category': 'error',
                'error': str(e),
                'status': 'ERROR'
            }
    
    def get_all_frontend_files(self):
        """Get all frontend files for analysis."""
        all_files = []
        
        for root, dirs, files in os.walk(self.frontend_src):
            # Skip node_modules and build directories
            dirs[:] = [d for d in dirs if d not in ['node_modules', 'build', 'dist', '.git']]
            
            for file in files:
                if file.endswith(('.tsx', '.ts', '.jsx', '.js')):
                    file_path = Path(root) / file
                    
                    # Skip test files, type definitions, and config files
                    if any(skip in str(file_path) for skip in [
                        '.test.', '.spec.', '.d.ts', 'node_modules',
                        'vite.config', 'tailwind.config', 'postcss.config',
                        'eslint.config', 'prettier.config'
                    ]):
                        continue
                    
                    all_files.append(file_path)
        
        return all_files
    
    def generate_detailed_report(self):
        """Generate comprehensive translation report."""
        print("🚀 DevOps Comprehensive Translation Report - DETAILED ANALYSIS")
        print("=" * 80)
        
        start_time = time.time()
        
        # Get all files
        all_files = self.get_all_frontend_files()
        print(f"📁 Analyzing {len(all_files)} frontend files...")
        
        # Analyze each file
        file_analyses = []
        for file_path in all_files:
            analysis = self.analyze_file(file_path)
            file_analyses.append(analysis)
            
            # Categorize file
            category = analysis['category']
            if category in self.file_categories:
                self.file_categories[category].append(analysis)
        
        # Calculate statistics
        self.calculate_statistics(file_analyses)
        
        # Generate report sections
        self.print_executive_summary()
        self.print_translation_file_status()
        self.print_category_breakdown()
        self.print_detailed_file_analysis(file_analyses)
        self.print_hardcoded_strings_report(file_analyses)
        self.print_recommendations()
        
        total_time = time.time() - start_time
        print(f"\n⚡ Report generated in {total_time:.2f} seconds")
        
        return file_analyses
    
    def calculate_statistics(self, file_analyses):
        """Calculate comprehensive statistics."""
        self.translation_stats['total_files'] = len(file_analyses)
        
        for analysis in file_analyses:
            if analysis.get('has_translation_import') and analysis.get('has_use_translation'):
                self.translation_stats['files_with_translation'] += 1
            
            if analysis.get('hardcoded_count', 0) > 0:
                self.translation_stats['files_with_hardcoded'] += 1
                self.translation_stats['total_hardcoded_strings'] += analysis.get('hardcoded_count', 0)
            
            status = analysis.get('status', '')
            if status == 'FULLY_TRANSLATED':
                self.translation_stats['files_fully_translated'] += 1
            elif status in ['MOSTLY_TRANSLATED', 'PARTIALLY_TRANSLATED']:
                self.translation_stats['files_partially_translated'] += 1
            elif status == 'NOT_TRANSLATED':
                self.translation_stats['files_no_translation'] += 1
        
        self.translation_stats['total_translation_keys'] = self.en_keys
    
    def print_executive_summary(self):
        """Print executive summary."""
        print(f"\n📊 EXECUTIVE SUMMARY")
        print("-" * 50)
        
        total = self.translation_stats['total_files']
        fully = self.translation_stats['files_fully_translated']
        partial = self.translation_stats['files_partially_translated']
        none = self.translation_stats['files_no_translation']
        with_infra = self.translation_stats['files_with_translation']
        hardcoded = self.translation_stats['files_with_hardcoded']
        
        print(f"📁 Total Frontend Files: {total}")
        print(f"🌐 Files with Translation Infrastructure: {with_infra} ({with_infra/total*100:.1f}%)")
        print(f"✅ Fully Translated Files: {fully} ({fully/total*100:.1f}%)")
        print(f"🟡 Partially Translated Files: {partial} ({partial/total*100:.1f}%)")
        print(f"❌ Files with Hardcoded Strings: {hardcoded} ({hardcoded/total*100:.1f}%)")
        print(f"📊 Total Hardcoded User-Facing Strings: {self.translation_stats['total_hardcoded_strings']}")
        
        # Overall translation coverage
        translated_files = fully + partial
        coverage = (translated_files / total * 100) if total > 0 else 0
        print(f"\n🎯 OVERALL TRANSLATION COVERAGE: {coverage:.1f}%")
        
        if coverage >= 95:
            status = "🟢 EXCELLENT"
        elif coverage >= 85:
            status = "🟡 GOOD"
        elif coverage >= 70:
            status = "🟠 FAIR"
        else:
            status = "🔴 NEEDS WORK"
        
        print(f"🚦 TRANSLATION STATUS: {status}")
    
    def print_translation_file_status(self):
        """Print translation file status."""
        print(f"\n📚 TRANSLATION FILES STATUS")
        print("-" * 50)
        print(f"🇺🇸 English Translation Keys: {self.en_keys}")
        print(f"🇸🇪 Swedish Translation Keys: {self.sv_keys}")
        
        if self.en_keys == self.sv_keys:
            print("✅ Perfect key alignment between English and Swedish")
        else:
            diff = abs(self.en_keys - self.sv_keys)
            print(f"⚠️  Key mismatch: {diff} keys difference")
    
    def print_category_breakdown(self):
        """Print breakdown by file category."""
        print(f"\n🗂️  BREAKDOWN BY FILE CATEGORY")
        print("-" * 50)
        
        for category, files in self.file_categories.items():
            if not files:
                continue
            
            total = len(files)
            fully_translated = len([f for f in files if f.get('status') == 'FULLY_TRANSLATED'])
            with_hardcoded = len([f for f in files if f.get('hardcoded_count', 0) > 0])
            
            print(f"\n📂 {category.upper()}: {total} files")
            print(f"   ✅ Fully Translated: {fully_translated} ({fully_translated/total*100:.1f}%)")
            print(f"   ⚠️  With Hardcoded Strings: {with_hardcoded} ({with_hardcoded/total*100:.1f}%)")
    
    def print_detailed_file_analysis(self, file_analyses):
        """Print detailed file analysis."""
        print(f"\n🔍 DETAILED FILE ANALYSIS")
        print("-" * 50)
        
        # Group by status
        status_groups = defaultdict(list)
        for analysis in file_analyses:
            status = analysis.get('status', 'UNKNOWN')
            status_groups[status].append(analysis)
        
        # Print each status group
        for status, files in status_groups.items():
            if not files:
                continue
            
            status_icon = {
                'FULLY_TRANSLATED': '✅',
                'MOSTLY_TRANSLATED': '🟡',
                'PARTIALLY_TRANSLATED': '🟠',
                'NOT_TRANSLATED': '❌',
                'NO_USER_STRINGS': '⚪',
                'ERROR': '💥'
            }.get(status, '❓')
            
            print(f"\n{status_icon} {status}: {len(files)} files")
            
            # Show sample files for each status
            sample_files = files[:5]
            for file_info in sample_files:
                rel_path = file_info.get('relative_path', 'Unknown')
                hardcoded = file_info.get('hardcoded_count', 0)
                if hardcoded > 0:
                    print(f"   📄 {rel_path} ({hardcoded} hardcoded strings)")
                else:
                    print(f"   📄 {rel_path}")
            
            if len(files) > 5:
                print(f"   ... and {len(files) - 5} more files")
    
    def print_hardcoded_strings_report(self, file_analyses):
        """Print detailed hardcoded strings report."""
        files_with_hardcoded = [f for f in file_analyses if f.get('hardcoded_count', 0) > 0]
        
        if not files_with_hardcoded:
            print(f"\n🎉 NO HARDCODED USER-FACING STRINGS FOUND!")
            return
        
        print(f"\n⚠️  HARDCODED STRINGS DETAILED REPORT")
        print("-" * 50)
        
        # Sort by number of hardcoded strings
        files_with_hardcoded.sort(key=lambda x: x.get('hardcoded_count', 0), reverse=True)
        
        for file_info in files_with_hardcoded:
            rel_path = file_info.get('relative_path', 'Unknown')
            hardcoded_count = file_info.get('hardcoded_count', 0)
            hardcoded_strings = file_info.get('hardcoded_strings', [])
            
            print(f"\n📄 {rel_path}")
            print(f"   🔢 Hardcoded Strings: {hardcoded_count}")
            
            # Show sample strings
            sample_strings = hardcoded_strings[:3]
            for string in sample_strings:
                print(f"   📝 \"{string}\"")
            
            if len(hardcoded_strings) > 3:
                print(f"   ... and {len(hardcoded_strings) - 3} more")
    
    def print_recommendations(self):
        """Print recommendations for improvement."""
        print(f"\n💡 RECOMMENDATIONS")
        print("-" * 50)
        
        total_hardcoded = self.translation_stats['total_hardcoded_strings']
        files_without_infra = (self.translation_stats['total_files'] - 
                              self.translation_stats['files_with_translation'])
        
        if total_hardcoded == 0:
            print("🎉 EXCELLENT! No user-facing hardcoded strings found.")
            print("✅ All user-facing content is properly translated.")
        elif total_hardcoded <= 10:
            print(f"🟡 GOOD! Only {total_hardcoded} hardcoded strings remaining.")
            print("🔧 Focus on fixing the remaining few strings for 100% coverage.")
        else:
            print(f"🟠 {total_hardcoded} hardcoded strings need attention.")
            print("🔧 Prioritize high-traffic components and user-facing pages.")
        
        if files_without_infra > 0:
            print(f"🌐 {files_without_infra} files could benefit from translation infrastructure.")
            print("📈 Consider adding useTranslation to components with user-facing content.")
        
        print(f"\n🚀 NEXT STEPS:")
        print("1. Fix remaining hardcoded strings in critical components")
        print("2. Add translation infrastructure to high-priority files")
        print("3. Test language switching functionality")
        print("4. Validate user experience in both languages")

if __name__ == "__main__":
    reporter = DevOpsComprehensiveTranslationReport()
    analyses = reporter.generate_detailed_report()
