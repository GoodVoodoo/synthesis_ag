# Quick SSML Test Script (PowerShell)
# Tests basic SSML functionality with the synthesis service

Write-Host "🧪 SSML Test Script" -ForegroundColor Cyan
Write-Host "==================" -ForegroundColor Cyan
Write-Host ""

# Check if config.ini exists
if (-not (Test-Path "config.ini")) {
    Write-Host "❌ Error: config.ini not found!" -ForegroundColor Red
    Write-Host "Please copy config.ini.example to config.ini and add your credentials."
    exit 1
}

Write-Host "✅ Config file found" -ForegroundColor Green
Write-Host ""

# Test 1: Basic SSML
Write-Host "Test 1: Basic SSML with <speak> tag"
python synthesize.py "<speak>Привет! Это тест базовой SSML разметки.</speak>" test_basic.wav --ssml --config config.ini
if ($LASTEXITCODE -eq 0) {
    Write-Host "✅ Test 1 passed" -ForegroundColor Green
} else {
    Write-Host "❌ Test 1 failed" -ForegroundColor Red
    exit 1
}
Write-Host ""

# Test 2: Speed control
Write-Host "Test 2: Speed control"
python synthesize.py "<speak speed='1.5'>Это быстрая речь</speak>" test_speed.wav --ssml --config config.ini
if ($LASTEXITCODE -eq 0) {
    Write-Host "✅ Test 2 passed" -ForegroundColor Green
} else {
    Write-Host "❌ Test 2 failed" -ForegroundColor Red
    exit 1
}
Write-Host ""

# Test 3: Pauses
Write-Host "Test 3: Pauses with <break> tag"
python synthesize.py "<speak>Первая часть<break time='1s'/>Вторая часть</speak>" test_break.wav --ssml --config config.ini
if ($LASTEXITCODE -eq 0) {
    Write-Host "✅ Test 3 passed" -ForegroundColor Green
} else {
    Write-Host "❌ Test 3 failed" -ForegroundColor Red
    exit 1
}
Write-Host ""

# Test 4: Plain text (no SSML)
Write-Host "Test 4: Plain text synthesis (no SSML)"
python synthesize.py "Это обычный текст без SSML" test_plain.wav --config config.ini
if ($LASTEXITCODE -eq 0) {
    Write-Host "✅ Test 4 passed" -ForegroundColor Green
} else {
    Write-Host "❌ Test 4 failed" -ForegroundColor Red
    exit 1
}
Write-Host ""

# Clean up test files
Write-Host "🧹 Cleaning up test files..."
Remove-Item -Path test_basic.wav, test_speed.wav, test_break.wav, test_plain.wav -ErrorAction SilentlyContinue

Write-Host ""
Write-Host "✨ All tests passed!" -ForegroundColor Green
Write-Host ""
Write-Host "Next steps:"
Write-Host "  • Try the SSML examples: python ssml_examples.py --list"
Write-Host "  • Read the quick reference: SSML_QUICK_REFERENCE.md"
Write-Host "  • See full documentation: README.md"

