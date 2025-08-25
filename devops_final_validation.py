#!/usr/bin/env python3
"""
DevOps Final Validation - PRODUCTION READY CHECK
Validates the complete translation implementation
"""

import json
import re
from pathlib import Path
import time

class DevOpsFinalValidator:
    def __init__(self):
        self.frontend_src = Path("axiestudio/src/frontend/src")
        
    def validate_json_files(self):
        """Validate all translation JSON files."""
        print("🔍 JSON Validation")
        print("-" * 40)
        
        files = [
            ("EN Frontend", "axiestudio/src/frontend/src/locales/en/translation.json"),
            ("SV Frontend", "axiestudio/src/frontend/src/locales/sv/translation.json"),
        ]
        
        results = {}
        
        for name, file_path in files:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                
                def count_keys(obj):
                    if isinstance(obj, dict):
                        return sum(count_keys(v) for v in obj.values()) + len(obj)
                    return 0
                
                key_count = count_keys(data)
                results[name] = {"status": "✅ VALID", "keys": key_count}
                print(f"  {name}: ✅ {key_count} keys")
                
            except Exception as e:
                results[name] = {"status": "❌ ERROR", "error": str(e)}
                print(f"  {name}: ❌ {e}")
        
        return results
    
    def analyze_translation_coverage(self):
        """Analyze translation coverage."""
        print(f"\n📊 Translation Coverage Analysis")
        print("-" * 40)
        
        total_files = 0
        files_with_translation = 0
        files_with_hardcoded = 0
        
        for file_path in self.frontend_src.rglob("*.tsx"):
            if any(skip in str(file_path) for skip in ['.test.', '.spec.', 'node_modules']):
                continue
            
            total_files += 1
            
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                # Check for translation import
                if 'useTranslation' in content:
                    files_with_translation += 1
                
                # Check for remaining hardcoded strings
                hardcoded = re.findall(r'"[A-Z][a-zA-Z\s]{4,}"', content)
                if hardcoded:
                    files_with_hardcoded += 1
                    
            except:
                pass
        
        coverage_percent = (files_with_translation / total_files * 100) if total_files > 0 else 0
        remaining_percent = (files_with_hardcoded / total_files * 100) if total_files > 0 else 0
        
        print(f"  📁 Total TSX files: {total_files}")
        print(f"  🌐 Files with useTranslation: {files_with_translation}")
        print(f"  📈 Translation coverage: {coverage_percent:.1f}%")
        print(f"  ⚠️  Files with hardcoded strings: {files_with_hardcoded}")
        print(f"  📉 Remaining hardcoded: {remaining_percent:.1f}%")
        
        return {
            "total_files": total_files,
            "translated_files": files_with_translation,
            "coverage_percent": coverage_percent,
            "hardcoded_files": files_with_hardcoded,
            "remaining_percent": remaining_percent
        }
    
    def check_critical_components(self):
        """Check if critical components are translated."""
        print(f"\n🎯 Critical Components Check")
        print("-" * 40)
        
        critical_components = [
            "pages/LoginPage/index.tsx",
            "pages/SignUpPage/index.tsx", 
            "pages/StorePage/index.tsx",
            "pages/MainPage/pages/homePage/components/McpServerTab.tsx",
            "components/common/crashErrorComponent/index.tsx",
            "components/core/editFlowSettingsComponent/index.tsx",
            "components/core/appHeaderComponent/index.tsx"
        ]
        
        results = {}
        
        for component in critical_components:
            file_path = self.frontend_src / component
            
            if not file_path.exists():
                results[component] = "❌ NOT FOUND"
                continue
            
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                has_translation = 'useTranslation' in content
                hardcoded_count = len(re.findall(r'"[A-Z][a-zA-Z\s]{4,}"', content))
                
                if has_translation and hardcoded_count == 0:
                    status = "✅ FULLY TRANSLATED"
                elif has_translation and hardcoded_count < 3:
                    status = f"🟡 MOSTLY TRANSLATED ({hardcoded_count} remaining)"
                elif has_translation:
                    status = f"🟠 PARTIALLY TRANSLATED ({hardcoded_count} remaining)"
                else:
                    status = f"❌ NOT TRANSLATED ({hardcoded_count} hardcoded)"
                
                results[component] = status
                print(f"  {component.split('/')[-1]}: {status}")
                
            except Exception as e:
                results[component] = f"❌ ERROR: {e}"
                print(f"  {component}: ❌ ERROR")
        
        return results
    
    def generate_production_readiness_report(self):
        """Generate final production readiness report."""
        print("🚀 DevOps Final Validation - Production Readiness")
        print("=" * 60)
        
        start_time = time.time()
        
        # Run all validations
        json_results = self.validate_json_files()
        coverage_results = self.analyze_translation_coverage()
        critical_results = self.check_critical_components()
        
        # Calculate scores
        json_score = len([r for r in json_results.values() if "✅" in r["status"]]) / len(json_results) * 100
        coverage_score = coverage_results["coverage_percent"]
        critical_score = len([r for r in critical_results.values() if "✅" in r]) / len(critical_results) * 100
        
        # Overall score
        overall_score = (json_score + coverage_score + critical_score) / 3
        
        # Final report
        print(f"\n📋 PRODUCTION READINESS REPORT")
        print("=" * 60)
        print(f"🔧 JSON Files: {json_score:.0f}% ({len([r for r in json_results.values() if '✅' in r['status']])}/{len(json_results)} valid)")
        print(f"📊 Translation Coverage: {coverage_score:.1f}% ({coverage_results['translated_files']}/{coverage_results['total_files']} files)")
        print(f"🎯 Critical Components: {critical_score:.0f}% ({len([r for r in critical_results.values() if '✅' in r])}/{len(critical_results)} ready)")
        
        print(f"\n🎖️  OVERALL SCORE: {overall_score:.1f}%")
        
        # Production readiness assessment
        if overall_score >= 90:
            status = "🟢 PRODUCTION READY"
            recommendation = "✅ Ready for deployment! Excellent translation coverage."
        elif overall_score >= 75:
            status = "🟡 NEAR PRODUCTION READY"
            recommendation = "⚠️  Minor improvements needed. Consider adding more translations."
        elif overall_score >= 50:
            status = "🟠 DEVELOPMENT READY"
            recommendation = "🔧 Good progress. Continue adding translations to critical components."
        else:
            status = "🔴 NEEDS WORK"
            recommendation = "❌ Significant translation work needed before production."
        
        print(f"\n🚦 STATUS: {status}")
        print(f"💡 RECOMMENDATION: {recommendation}")
        
        # Performance metrics
        validation_time = time.time() - start_time
        print(f"\n⚡ Validation completed in {validation_time:.2f} seconds")
        
        # Next steps
        print(f"\n🚀 NEXT STEPS:")
        if coverage_score < 80:
            print("1. Add useTranslation to more components")
        if critical_score < 100:
            print("2. Complete translation of critical components")
        if json_score < 100:
            print("3. Fix JSON syntax errors")
        
        print("4. Test language switching in browser")
        print("5. Validate user experience in both languages")
        
        return {
            "overall_score": overall_score,
            "status": status,
            "json_score": json_score,
            "coverage_score": coverage_score,
            "critical_score": critical_score
        }

if __name__ == "__main__":
    validator = DevOpsFinalValidator()
    results = validator.generate_production_readiness_report()
