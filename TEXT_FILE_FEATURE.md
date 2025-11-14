# 📄 Text File Support Feature

## Overview

The synthesis service now supports reading text from `.txt` files in addition to direct text input. This enhancement makes it easier to work with longer texts, scripts, and batch processing workflows.

## What's New

### 1. Automatic File Detection
The script automatically detects if the input is a file path:

```bash
# If example_script.txt exists, it will be read automatically
python synthesize.py example_script.txt output.wav --config config.ini
```

### 2. Explicit File Input with `--text-file` Flag
You can explicitly specify a text file using the new `--text-file` flag:

```bash
python synthesize.py --text-file script.txt output.wav --voice borisova --config config.ini
```

### 3. Works with SSML
Text files can contain SSML markup. Just use the `--ssml` flag:

```bash
python synthesize.py example_ssml_script.txt output.wav --ssml --config config.ini
```

## Usage Examples

### Basic Text File
```bash
# Simple text file synthesis
python synthesize.py example_script.txt output.wav --config config.ini

# With specific voice
python synthesize.py script.txt output.wav --voice borisova --config config.ini
```

### SSML Text File
```bash
# SSML content from file
python synthesize.py example_ssml_script.txt output.wav --ssml --config config.ini
```

### Batch Processing
```bash
#!/bin/bash
# Process all .txt files in a directory
for txtfile in scripts/*.txt; do
    filename=$(basename "$txtfile" .txt)
    python synthesize.py "$txtfile" "output/${filename}.wav" --config config.ini
done
```

**PowerShell version:**
```powershell
Get-ChildItem -Path "scripts\*.txt" | ForEach-Object {
    $outputFile = "output\$($_.BaseName).wav"
    python synthesize.py $_.FullName $outputFile --config config.ini
}
```

## Example Files Included

### `example_script.txt`
A simple plain text example demonstrating basic file usage.

**Usage:**
```bash
python synthesize.py example_script.txt output.wav --config config.ini
```

### `example_ssml_script.txt`
An SSML example showing voice changes, pauses, and speed control.

**Usage:**
```bash
python synthesize.py example_ssml_script.txt output.wav --ssml --config config.ini
```

## Features

✅ **Automatic Detection**: Script automatically detects if input is a file path  
✅ **UTF-8 Encoding**: Full support for Unicode and Cyrillic text  
✅ **File Size Information**: Shows character count when reading from file  
✅ **Error Handling**: Clear error messages if file not found or cannot be read  
✅ **SSML Support**: Works seamlessly with SSML markup in files  
✅ **Flexible Input**: Use either direct text or file paths  

## Command-Line Reference

```
# Direct text (as before)
python synthesize.py "Your text" output.wav --config config.ini

# File path (automatic detection)
python synthesize.py script.txt output.wav --config config.ini

# Explicit file flag
python synthesize.py --text-file script.txt output.wav --config config.ini

# SSML from file
python synthesize.py ssml_script.txt output.wav --ssml --config config.ini
```

## Use Cases

1. **Audiobook Production**: Store chapters in separate .txt files and process them one by one
2. **Podcast Scripts**: Keep your podcast scripts in files and generate audio
3. **Educational Content**: Organize lessons in text files for consistent processing
4. **Documentation**: Convert documentation to audio format
5. **Batch Processing**: Process multiple scripts efficiently
6. **Version Control**: Track changes to your scripts in Git
7. **Collaboration**: Share text files with team members for audio production

## Technical Details

- **Encoding**: Files are read with UTF-8 encoding by default
- **File Extension**: While `.txt` is recommended, any text file can be read
- **Size Limit**: No artificial limit on file size (limited by API constraints)
- **Line Breaks**: Preserved as they appear in the file
- **Detection Logic**: If the text argument is a path to an existing file, it's read automatically

## Backward Compatibility

✅ All existing functionality remains unchanged  
✅ Direct text input still works as before  
✅ All command-line flags remain compatible  
✅ No breaking changes  

## Error Messages

The script provides clear feedback:

```
📄 Reading text from file: example_script.txt
📏 Text length: 425 characters
```

Or in case of errors:

```
❌ Error: Text file not found: nonexistent.txt
```

```
❌ Error reading text file: [permission denied / encoding error]
```

## Tips

1. **File Naming**: Use descriptive names like `chapter1.txt`, `intro_script.txt`
2. **Organization**: Create a `scripts/` directory for your text files
3. **SSML Files**: Consider using a suffix like `_ssml.txt` for SSML files
4. **Version Control**: Text files work great with Git for tracking changes
5. **Batch Scripts**: Create shell/PowerShell scripts for processing multiple files

## Future Enhancements

Potential improvements for future versions:
- Support for other text formats (e.g., `.md`, `.html`)
- Automatic SSML detection in files
- Directory processing with a single command
- Progress bar for batch processing

---

**Made with ❤️ for easy speech synthesis**

