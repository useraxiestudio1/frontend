# Axie Studio Translation System

🌐 **Complete translation automation and management for Axie Studio**

## Overview

This translation system provides comprehensive support for English and Swedish languages in the Axie Studio application, with automated tools for managing translation keys, detecting hardcoded strings, and maintaining translation consistency.

## 🚀 Quick Start

### Option 1: Simple Batch Execution
```bash
# Windows - Simple execution
run_translation_automation.bat
```

### Option 2: PowerShell with Options
```powershell
# Full analysis (recommended)
.\run_translation_automation.ps1 -FullAnalysis

# Quick scan for hardcoded strings only
.\run_translation_automation.ps1 -QuickScan

# Validate existing translations
.\run_translation_automation.ps1 -ValidateOnly

# Generate report only
.\run_translation_automation.ps1 -Report
```

### Option 3: Direct Python Execution
```bash
# Using embedded Python
C:\Users\mist24lk\Downloads\python-3.13.7-embed-amd64\python.exe translation_automation.py
```

## 🏗️ Architecture

### Dependencies
- **Embedded Python**: `C:\Users\mist24lk\Downloads\python-3.13.7-embed-amd64`
- **Standalone Node.js**: `C:\Users\mist24lk\Downloads\node-v22.18.0-win-x64`
- **React i18next**: For frontend translation functionality

### File Structure
```
axiestudio/
├── src/frontend/src/
│   ├── locales/
│   │   ├── en/translation.json          # English translations
│   │   ├── sv/translation.json          # Swedish translations
│   │   └── index.ts                     # Locale exports
│   ├── i18n.ts                          # i18next configuration
│   └── components/
│       └── common/LanguageSwitcher.tsx  # Language switcher component
├── translation_automation.py            # Main automation script
├── run_translation_automation.ps1       # PowerShell runner
├── run_translation_automation.bat       # Batch runner
└── TRANSLATION_README.md               # This file
```

## 🔧 Features

### ✅ Current Features

1. **Language Support**
   - ✅ English (en) - Complete
   - ✅ Swedish (sv) - Complete
   - 🔄 Framework ready for additional languages

2. **Translation Management**
   - ✅ Nested translation keys with dot notation
   - ✅ Interpolation support `{{variable}}`
   - ✅ Pluralization support
   - ✅ Context-aware translations

3. **Automation Tools**
   - ✅ Hardcoded string detection
   - ✅ Missing translation key identification
   - ✅ Translation validation
   - ✅ Comprehensive reporting
   - ✅ Node.js + Python dual analysis

4. **Developer Experience**
   - ✅ Real-time language switching
   - ✅ TypeScript support
   - ✅ Hot reload during development
   - ✅ Browser language detection

### 🎯 Translation Coverage

| Section | English | Swedish | Coverage |
|---------|---------|---------|----------|
| Authentication | ✅ 47 keys | ✅ 47 keys | 100% |
| Navigation | ✅ 6 keys | ✅ 6 keys | 100% |
| Common Actions | ✅ 10 keys | ✅ 10 keys | 100% |
| Admin Panel | ✅ 20 keys | ✅ 20 keys | 100% |
| Showcase | ✅ 24 keys | ✅ 24 keys | 100% |
| Forms | ✅ 7 keys | ✅ 7 keys | 100% |
| Errors | ✅ 6 keys | ✅ 6 keys | 100% |
| **Total** | **120 keys** | **120 keys** | **100%** |

## 🛠️ Usage Guide

### Adding New Translation Keys

1. **Add to English translations** (`src/frontend/src/locales/en/translation.json`):
```json
{
  "newSection": {
    "newKey": "New English text",
    "withVariable": "Hello {{name}}!"
  }
}
```

2. **Add to Swedish translations** (`src/frontend/src/locales/sv/translation.json`):
```json
{
  "newSection": {
    "newKey": "Ny svensk text",
    "withVariable": "Hej {{name}}!"
  }
}
```

3. **Use in React components**:
```typescript
import { useTranslation } from 'react-i18next';

function MyComponent() {
  const { t } = useTranslation();
  
  return (
    <div>
      <h1>{t('newSection.newKey')}</h1>
      <p>{t('newSection.withVariable', { name: 'User' })}</p>
    </div>
  );
}
```

### Language Switching

The `LanguageSwitcher` component provides easy language switching:

```typescript
// Already integrated in the header
import LanguageSwitcher from '@/components/common/LanguageSwitcher';

// Use anywhere in your app
<LanguageSwitcher />
```

### Running Automation

#### Full Analysis (Recommended)
```bash
# Comprehensive analysis of all translation aspects
.\run_translation_automation.ps1 -FullAnalysis
```

This will:
- ✅ Load and validate existing translations
- 🔍 Scan for hardcoded strings in React/TypeScript files
- 🔍 Identify missing translation keys
- ✅ Validate translation consistency
- 📊 Run Node.js codebase analysis
- 📄 Generate detailed report

#### Quick Scan
```bash
# Fast scan for hardcoded strings only
.\run_translation_automation.ps1 -QuickScan
```

#### Validation Only
```bash
# Validate existing translations without scanning
.\run_translation_automation.ps1 -ValidateOnly
```

## 📊 Analysis Reports

The automation generates detailed reports (`translation_report.md`) containing:

### Translation Status
- Key count per language
- Coverage percentages
- Missing translations

### Hardcoded Strings
- File locations of hardcoded text
- Suggested translation keys
- Priority recommendations

### Validation Issues
- Missing interpolation variables
- Empty translation values
- Syntax errors
- Inconsistencies between languages

### Code Analysis
- React component analysis
- Translation usage statistics
- File coverage metrics

## 🔧 Development Workflow

### 1. Development Phase
```bash
# Start development server with hot reload
npm run dev

# Switch languages in browser to test translations
# Use LanguageSwitcher component
```

### 2. Before Committing
```bash
# Run full translation analysis
.\run_translation_automation.ps1 -FullAnalysis

# Review translation_report.md
# Fix any identified issues
```

### 3. Adding New Features
```bash
# 1. Develop feature with English translations
# 2. Run quick scan to identify hardcoded strings
.\run_translation_automation.ps1 -QuickScan

# 3. Add missing Swedish translations
# 4. Validate translations
.\run_translation_automation.ps1 -ValidateOnly
```

## 🌐 Supported Languages

### Current Languages
- **English (en)**: Complete ✅
- **Swedish (sv)**: Complete ✅

### Adding New Languages

1. **Create translation file**:
```bash
mkdir src/frontend/src/locales/de
cp src/frontend/src/locales/en/translation.json src/frontend/src/locales/de/
```

2. **Update i18n configuration** (`src/frontend/src/i18n.ts`):
```typescript
import deTranslations from './locales/de/translation.json';

const resources = {
  en: { translation: enTranslations },
  sv: { translation: svTranslations },
  de: { translation: deTranslations }  // Add new language
};
```

3. **Update LanguageSwitcher**:
```typescript
const languages = [
  { code: 'en', name: 'English', flag: '🇺🇸' },
  { code: 'sv', name: 'Svenska', flag: '🇸🇪' },
  { code: 'de', name: 'Deutsch', flag: '🇩🇪' }  // Add new language
];
```

4. **Update automation script**:
```python
self.supported_languages = ["en", "sv", "de"]  # Add to automation
```

## 🚨 Common Issues & Solutions

### Issue: Language not switching
**Solution**: Check browser console for i18next errors, ensure translation files are valid JSON

### Issue: Missing translation shows key instead of text
**Solution**: Verify the translation key exists in the active language file

### Issue: Interpolation not working
**Solution**: Ensure variables match between all language files

### Issue: Automation script fails
**Solution**: Verify Python and Node.js paths in configuration

### Issue: Build fails with translation errors
**Solution**: Run validation to check for JSON syntax errors

## 📝 Best Practices

### 1. Translation Key Naming
```typescript
// ✅ Good - Clear hierarchy
t('auth.login.submitButton')
t('admin.users.deleteConfirmation')

// ❌ Bad - Unclear structure
t('button1')
t('text')
```

### 2. Interpolation
```typescript
// ✅ Good - Clear variable names
t('welcome.greeting', { userName: 'John', siteName: 'Axie Studio' })

// ❌ Bad - Unclear variables
t('text', { a: 'John', b: 'Site' })
```

### 3. Pluralization
```json
{
  "items": {
    "zero": "No items",
    "one": "{{count}} item", 
    "other": "{{count}} items"
  }
}
```

### 4. Context
```json
{
  "button": {
    "save": "Save",
    "saveAndContinue": "Save & Continue",
    "saveAsDraft": "Save as Draft"
  }
}
```

## 🔄 CI/CD Integration

### GitHub Actions Example
```yaml
name: Translation Check
on: [push, pull_request]
jobs:
  translation-check:
    runs-on: windows-latest
    steps:
      - uses: actions/checkout@v2
      - name: Run Translation Validation
        run: .\run_translation_automation.ps1 -ValidateOnly
      - name: Check for hardcoded strings
        run: .\run_translation_automation.ps1 -QuickScan
```

## 📚 Resources

### Documentation
- [React i18next](https://react.i18next.com/)
- [i18next](https://www.i18next.com/)
- [Translation Best Practices](https://www.i18next.com/principles/translation-principles)

### Tools
- [i18next Scanner](https://github.com/i18next/i18next-scanner) - Extract translation keys
- [Google Translate API](https://cloud.google.com/translate) - Automated translation
- [Lokalise](https://lokalise.com/) - Translation management platform

## 🤝 Contributing

### Adding Translations
1. Follow the key naming conventions
2. Test in both languages
3. Run automation to validate
4. Update this README if needed

### Reporting Issues
1. Run full analysis to gather context
2. Include `translation_report.md` in issue
3. Specify affected languages
4. Provide reproduction steps

---

## 📞 Support

For translation-related issues:
1. Run `.\run_translation_automation.ps1 -Help`
2. Check `translation_report.md` for automated analysis
3. Review this README for common solutions
4. Check browser console for i18next errors

**Happy translating! 🌐✨**
