#!/bin/bash
# Quick SSML Test Script
# Tests basic SSML functionality with the synthesis service

echo "🧪 SSML Test Script"
echo "=================="
echo ""

# Check if config.ini exists
if [ ! -f "config.ini" ]; then
    echo "❌ Error: config.ini not found!"
    echo "Please copy config.ini.example to config.ini and add your credentials."
    exit 1
fi

echo "✅ Config file found"
echo ""

# Test 1: Basic SSML
echo "Test 1: Basic SSML with <speak> tag"
python synthesize.py "<speak>Привет! Это тест базовой SSML разметки.</speak>" test_basic.wav --ssml --config config.ini
if [ $? -eq 0 ]; then
    echo "✅ Test 1 passed"
else
    echo "❌ Test 1 failed"
    exit 1
fi
echo ""

# Test 2: Speed control
echo "Test 2: Speed control"
python synthesize.py "<speak speed='1.5'>Это быстрая речь</speak>" test_speed.wav --ssml --config config.ini
if [ $? -eq 0 ]; then
    echo "✅ Test 2 passed"
else
    echo "❌ Test 2 failed"
    exit 1
fi
echo ""

# Test 3: Pauses
echo "Test 3: Pauses with <break> tag"
python synthesize.py "<speak>Первая часть<break time='1s'/>Вторая часть</speak>" test_break.wav --ssml --config config.ini
if [ $? -eq 0 ]; then
    echo "✅ Test 3 passed"
else
    echo "❌ Test 3 failed"
    exit 1
fi
echo ""

# Test 4: Plain text (no SSML)
echo "Test 4: Plain text synthesis (no SSML)"
python synthesize.py "Это обычный текст без SSML" test_plain.wav --config config.ini
if [ $? -eq 0 ]; then
    echo "✅ Test 4 passed"
else
    echo "❌ Test 4 failed"
    exit 1
fi
echo ""

# Clean up test files
echo "🧹 Cleaning up test files..."
rm -f test_basic.wav test_speed.wav test_break.wav test_plain.wav

echo ""
echo "✨ All tests passed!"
echo ""
echo "Next steps:"
echo "  • Try the SSML examples: python ssml_examples.py --list"
echo "  • Read the quick reference: SSML_QUICK_REFERENCE.md"
echo "  • See full documentation: README.md"

