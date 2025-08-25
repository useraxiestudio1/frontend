# Axie Studio Translation Automation Runner
# ==========================================
# PowerShell script to run the translation automation with embedded Python and Node.js

param(
    [switch]$Help,
    [switch]$FullAnalysis,
    [switch]$QuickScan,
    [switch]$ValidateOnly,
    [switch]$Report
)

# Configuration
$EMBEDDED_PYTHON = "C:\Users\mist24lk\Downloads\python-3.13.7-embed-amd64\python.exe"
$NODE_JS = "C:\Users\mist24lk\Downloads\node-v22.18.0-win-x64\node.exe"
$SCRIPT_DIR = Split-Path -Parent $MyInvocation.MyCommand.Path
$AUTOMATION_SCRIPT = Join-Path $SCRIPT_DIR "translation_automation.py"

function Show-Help {
    Write-Host ""
    Write-Host "🔧 Axie Studio Translation Automation" -ForegroundColor Cyan
    Write-Host "=====================================" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "Usage:" -ForegroundColor Yellow
    Write-Host "  .\run_translation_automation.ps1 [OPTIONS]"
    Write-Host ""
    Write-Host "Options:" -ForegroundColor Yellow
    Write-Host "  -Help          Show this help message"
    Write-Host "  -FullAnalysis  Run complete translation analysis (default)"
    Write-Host "  -QuickScan     Quick scan for hardcoded strings only"
    Write-Host "  -ValidateOnly  Validate existing translations only"
    Write-Host "  -Report        Generate report from existing data"
    Write-Host ""
    Write-Host "Examples:" -ForegroundColor Green
    Write-Host "  .\run_translation_automation.ps1 -FullAnalysis"
    Write-Host "  .\run_translation_automation.ps1 -QuickScan"
    Write-Host "  .\run_translation_automation.ps1 -ValidateOnly"
    Write-Host ""
}

function Test-Dependencies {
    Write-Host "🔍 Checking dependencies..." -ForegroundColor Blue
    
    $allGood = $true
    
    # Check Python
    if (Test-Path $EMBEDDED_PYTHON) {
        Write-Host "  ✅ Python found: $EMBEDDED_PYTHON" -ForegroundColor Green
    } else {
        Write-Host "  ❌ Python not found: $EMBEDDED_PYTHON" -ForegroundColor Red
        $allGood = $false
    }
    
    # Check Node.js
    if (Test-Path $NODE_JS) {
        Write-Host "  ✅ Node.js found: $NODE_JS" -ForegroundColor Green
    } else {
        Write-Host "  ❌ Node.js not found: $NODE_JS" -ForegroundColor Red
        $allGood = $false
    }
    
    # Check automation script
    if (Test-Path $AUTOMATION_SCRIPT) {
        Write-Host "  ✅ Automation script found: $AUTOMATION_SCRIPT" -ForegroundColor Green
    } else {
        Write-Host "  ❌ Automation script not found: $AUTOMATION_SCRIPT" -ForegroundColor Red
        $allGood = $false
    }
    
    # Check frontend source
    $frontendSrc = Join-Path $SCRIPT_DIR "src\frontend\src"
    if (Test-Path $frontendSrc) {
        Write-Host "  ✅ Frontend source found: $frontendSrc" -ForegroundColor Green
    } else {
        Write-Host "  ❌ Frontend source not found: $frontendSrc" -ForegroundColor Red
        $allGood = $false
    }
    
    return $allGood
}

function Start-TranslationAutomation {
    param($Mode = "full")
    
    Write-Host ""
    Write-Host "🚀 Starting Translation Automation..." -ForegroundColor Cyan
    Write-Host "Mode: $Mode" -ForegroundColor Yellow
    Write-Host ""
    
    try {
        # Change to script directory
        Push-Location $SCRIPT_DIR
        
        # Set environment variables for the Python script
        $env:TRANSLATION_MODE = $Mode
        
        # Run the Python automation script
        $arguments = @($AUTOMATION_SCRIPT)
        
        Write-Host "🐍 Executing: $EMBEDDED_PYTHON $AUTOMATION_SCRIPT" -ForegroundColor Blue
        & $EMBEDDED_PYTHON @arguments
        
        if ($LASTEXITCODE -eq 0) {
            Write-Host ""
            Write-Host "✅ Translation automation completed successfully!" -ForegroundColor Green
            
            # Show report if it exists
            $reportFile = Join-Path $SCRIPT_DIR "translation_report.md"
            if (Test-Path $reportFile) {
                Write-Host ""
                Write-Host "📄 Report generated: $reportFile" -ForegroundColor Blue
                Write-Host "   You can view it with: notepad `"$reportFile`"" -ForegroundColor Gray
            }
        } else {
            Write-Host ""
            Write-Host "❌ Translation automation failed with exit code: $LASTEXITCODE" -ForegroundColor Red
        }
    }
    catch {
        Write-Host ""
        Write-Host "❌ Error running translation automation: $($_.Exception.Message)" -ForegroundColor Red
    }
    finally {
        Pop-Location
    }
}

function Show-TranslationStats {
    Write-Host ""
    Write-Host "📊 Translation Statistics" -ForegroundColor Cyan
    Write-Host "========================" -ForegroundColor Cyan
    
    $localesDir = Join-Path $SCRIPT_DIR "src\frontend\src\locales"
    
    if (Test-Path $localesDir) {
        $languages = @()
        Get-ChildItem $localesDir -Directory | ForEach-Object {
            $translationFile = Join-Path $_.FullName "translation.json"
            if (Test-Path $translationFile) {
                try {
                    $content = Get-Content $translationFile -Raw | ConvertFrom-Json
                    $keyCount = ($content | ConvertTo-Json -Depth 100).Split('"').Count / 2
                    $languages += [PSCustomObject]@{
                        Language = $_.Name.ToUpper()
                        File = $translationFile
                        KeyCount = $keyCount
                        FileSize = (Get-Item $translationFile).Length
                    }
                }
                catch {
                    Write-Host "  ⚠️  Error reading $translationFile" -ForegroundColor Yellow
                }
            }
        }
        
        if ($languages.Count -gt 0) {
            $languages | Format-Table -AutoSize
        } else {
            Write-Host "  ❌ No translation files found" -ForegroundColor Red
        }
    } else {
        Write-Host "  ❌ Locales directory not found: $localesDir" -ForegroundColor Red
    }
}

# Main execution
Write-Host ""
Write-Host "🌐 Axie Studio Translation Automation" -ForegroundColor Magenta
Write-Host "=====================================" -ForegroundColor Magenta

if ($Help) {
    Show-Help
    exit 0
}

# Check dependencies
if (-not (Test-Dependencies)) {
    Write-Host ""
    Write-Host "❌ Dependency check failed. Please ensure all required tools are installed." -ForegroundColor Red
    exit 1
}

# Show current translation stats
Show-TranslationStats

# Determine mode
$mode = "full"
if ($QuickScan) { $mode = "quick" }
elseif ($ValidateOnly) { $mode = "validate" }
elseif ($Report) { $mode = "report" }

# Run automation
Start-TranslationAutomation -Mode $mode

Write-Host ""
Write-Host "🎉 Done!" -ForegroundColor Green
Write-Host "💡 For help, run: .\run_translation_automation.ps1 -Help" -ForegroundColor Gray
