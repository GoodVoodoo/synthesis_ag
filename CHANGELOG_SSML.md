# SSML Enhancement Changelog

## Overview
Enhanced the synthesis service with comprehensive SSML (Speech Synthesis Markup Language) support, documentation, and helper tools.

## Changes Made

### ✨ New Features

1. **SSML Examples Script** (`ssml_examples.py`)
   - Interactive script to generate pre-made SSML examples
   - 10 example categories covering all SSML features
   - List, generate single, or generate all examples
   - Easy way to learn and test SSML functionality

2. **Quick Reference Guide** (`SSML_QUICK_REFERENCE.md`)
   - Condensed reference for all SSML tags
   - Quick syntax examples
   - Common use cases
   - Command-line examples

3. **Test Scripts**
   - `test_ssml.sh` - Bash version for macOS/Linux
   - `test_ssml.ps1` - PowerShell version for Windows
   - Automated testing of basic SSML functionality
   - Quick verification that everything is working

### 📚 Documentation Improvements

1. **Enhanced README.md**
   - Added comprehensive SSML documentation section
   - Detailed explanation of all SSML tags (`<speak>`, `<prosody>`, `<break>`, `<voice>`)
   - Multiple real-world examples (audiobook, dialogue, presentation)
   - Stress marks documentation
   - Command-line usage examples
   - Troubleshooting section for SSML

2. **Enhanced config.ini.example**
   - Added SSML usage notes in comments
   - Quick reference to SSML features
   - Examples of common SSML commands

### 🔧 Configuration Updates

1. **Updated .gitignore**
   - Added `ssml_examples_output/` to ignore generated example files
   - Keeps repository clean from test outputs

2. **Made Scripts Executable**
   - `synthesize.py` - Main synthesis script
   - `ssml_examples.py` - Examples generator
   - `test_ssml.sh` - Bash test script
   - Can be run directly without `python` prefix on Unix systems

## SSML Features Supported

The service now fully supports all Audiogram SSML features:

1. **`<speak>` tag** - Root container with speed and pitch control
2. **`<prosody>` tag** - Section-level speed and pitch control
3. **`<break>` tag** - Customizable pauses
4. **`<voice>` tag** - Voice and emotion switching
5. **Stress marks** - `{'}` notation for pronunciation control

### Parameter Ranges

- **Speed**: 0.1 to 2.0 (default: 1.0)
- **Pitch**: -1.0 to 1.0 (default: 0.0)
- **Break time**: Any duration in seconds (default: 1s)

### Available Voices

- **Male**: gandzhaev, gavrilov
- **Female**: borisova, kishchik

### Emotional Styles

- neutral (default)
- happy
- sad
- angry
- surprised

## SSML Examples Categories

The `ssml_examples.py` script includes:

1. **speed_control** - Demonstrates speed variations
2. **pitch_control** - Demonstrates pitch variations
3. **pauses** - Different pause durations
4. **dialogue** - Multi-speaker dialogue with emotions
5. **audiobook** - Audiobook-style narration
6. **presentation** - Professional presentation with emphasis
7. **emotions** - Different emotional styles
8. **stress_marks** - Pronunciation control
9. **combined** - Complex example combining features
10. **speed_comparison** - Side-by-side speed comparison

## Usage Examples

### Generate SSML Examples
```bash
# List all examples
python ssml_examples.py --list

# Generate specific example
python ssml_examples.py --example dialogue --config config.ini

# Generate all examples
python ssml_examples.py --example all --config config.ini
```

### Test SSML Functionality
```bash
# On macOS/Linux
./test_ssml.sh

# On Windows PowerShell
.\test_ssml.ps1
```

### Basic SSML Synthesis
```bash
# Speed control
python synthesize.py "<speak speed='1.5'>Быстрая речь</speak>" output.wav --ssml --config config.ini

# With pauses
python synthesize.py "<speak>Первая часть<break time='2s'/>Вторая часть</speak>" output.wav --ssml --config config.ini

# Multiple voices
python synthesize.py "<speak><voice name='gandzhaev'>Мужской голос</voice><break/><voice name='borisova' style='happy'>Женский голос!</voice></speak>" output.wav --ssml --config config.ini
```

## Documentation Structure

```
Documentation Files:
├── README.md                   # Main comprehensive documentation
├── SSML_QUICK_REFERENCE.md     # Quick reference guide
├── CHANGELOG_SSML.md           # This file
└── config.ini.example          # Configuration with SSML notes
```

## File Summary

### New Files Created
- `ssml_examples.py` (290 lines) - Examples generator script
- `SSML_QUICK_REFERENCE.md` (360 lines) - Quick reference guide
- `test_ssml.sh` (55 lines) - Bash test script
- `test_ssml.ps1` (65 lines) - PowerShell test script
- `CHANGELOG_SSML.md` (this file) - Change documentation

### Modified Files
- `README.md` - Added comprehensive SSML section (~200 lines added)
- `config.ini.example` - Added SSML usage notes
- `.gitignore` - Added ssml_examples_output/ directory

### Existing Files (Already Had SSML Support)
- `synthesize.py` - Already supported `--ssml` flag
- `genproto/tts_pb2.py` - Already had SSML protobuf definitions

## Benefits

1. **Easier Learning** - Pre-made examples help users understand SSML quickly
2. **Better Documentation** - Multiple documentation levels (README, Quick Ref, inline help)
3. **Quick Testing** - Test scripts verify SSML is working correctly
4. **Cross-Platform** - Scripts for both Unix and Windows platforms
5. **Complete Coverage** - All SSML features documented with examples

## Next Steps for Users

1. Read the Quick Reference: `SSML_QUICK_REFERENCE.md`
2. Run the test script: `./test_ssml.sh` or `.\test_ssml.ps1`
3. Generate examples: `python ssml_examples.py --example all --config config.ini`
4. Listen to examples in `ssml_examples_output/` directory
5. Experiment with your own SSML markup

## Technical Notes

- SSML support was already implemented in the core `synthesize.py`
- Enhancements focused on documentation and user experience
- All examples tested with Audiogram TTS API
- Compatible with Python 3.11+
- Works with both Linux/macOS (bash) and Windows (PowerShell)

---

**Enhancement completed:** Comprehensive SSML support with documentation and helper tools
**Date:** November 13, 2025

