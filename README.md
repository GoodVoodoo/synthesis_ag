# 🎤 Simple Audio Synthesis Service

A user-friendly service for synthesizing speech using the Audiogram TTS API. This tool makes it easy to generate high-quality speech audio from text using pre-configured Russian voices.

## ✨ Features

- **Simple to Use**: Single command to synthesize speech
- **Four Default Voices**: Pre-configured Russian voices ready to use
- **High Quality**: Default 22050 Hz sample rate for excellent audio quality
- **SSML Support**: Full support for SSML markup (speed, pitch, pauses, voice changes, emotions)
- **Flexible Configuration**: Use config files or command-line arguments
- **Beautiful Output**: Emoji-enhanced console output for better readability

## 🎙️ Available Voices

| Voice Name  | Description                   |
|-------------|-------------------------------|
| `gandzhaev` | Male voice, Russian (default) |
| `borisova`  | Female voice, Russian         |
| `gavrilov`  | Male voice, Russian (alternative) |
| `kishchik`  | Male voice, Russian (alternative 2) |

## 📋 Prerequisites

- Python 3.11 or higher
- Access to Audiogram TTS API (client ID and secret)
- Internet connection

## 🚀 Quick Start

### 1. Installation

**Note:** The user works on Windows 11 with PowerShell. Commands below show both bash and PowerShell versions.

```bash
# Navigate to project directory
cd synthesis

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows PowerShell:
# .\venv\Scripts\Activate.ps1

# Install dependencies
pip install -e .
```

### 2. Setup Credentials

Copy the example config file and add your credentials:

```bash
cp config.ini.example config.ini
# Edit config.ini with your actual credentials
```

Edit `config.ini`:

```ini
[keycloak]
# Keycloak authentication credentials
client_id = your-actual-client-id
client_secret = your-actual-client-secret

[iam]
# IAM credentials (optional)
iam_account = demo
iam_workspace = default
```

### 3. Synthesize Your First Audio

```bash
python synthesize.py "Привет! Это тест синтеза речи." output.wav --voice gandzhaev --config config.ini
```

### 4. Test SSML Functionality (Optional)

Run the test script to verify SSML is working correctly:

```bash
# On macOS/Linux:
./test_ssml.sh

# On Windows PowerShell:
.\test_ssml.ps1
```

## 📖 Usage Examples

### Basic Usage

```bash
# Synthesize with default voice (gandzhaev)
python synthesize.py "Привет, мир!" hello.wav --config config.ini

# Use a specific voice
python synthesize.py "Добрый день!" greeting.wav --voice borisova --config config.ini

# Female voice
python synthesize.py "Тестовое сообщение" test.wav --voice borisova --config config.ini
```

### Using Text Files

```bash
# Read text from a .txt file (automatic detection)
python synthesize.py script.txt output.wav --config config.ini

# Explicitly specify text file with --text-file flag
python synthesize.py --text-file script.txt output.wav --voice borisova --config config.ini

# Use text file with SSML content
python synthesize.py ssml_script.txt output.wav --ssml --config config.ini

# Try the included example files
python synthesize.py example_script.txt output.wav --config config.ini
python synthesize.py example_ssml_script.txt output_ssml.wav --ssml --config config.ini
```

**Note**: The script automatically detects if the input is a file path. If a file with that name exists, it will read from it. You can also use the `--text-file` flag to explicitly specify a file.

### List Available Voices

```bash
python synthesize.py --list-voices
```

### Custom Sample Rate

```bash
# Lower quality, smaller file size (16 kHz)
python synthesize.py "Test" test_16k.wav --voice gavrilov --sample-rate 16000 --config config.ini

# Higher quality (48 kHz)
python synthesize.py "Test" test_48k.wav --voice gandzhaev --sample-rate 48000 --config config.ini
```

### Using Command-Line Credentials (Without Config File)

```bash
python synthesize.py "Привет!" output.wav \
  --voice gandzhaev \
  --client-id "your-client-id" \
  --client-secret "your-client-secret" \
  --iam-account "demo" \
  --iam-workspace "default"
```

## 🎨 SSML Support

SSML (Speech Synthesis Markup Language) allows you to fine-tune speech synthesis with precise control over speed, pitch, pauses, voice changes, and emotions.

> 🚀 **Quick Start**: See [QUICK_START_SSML.md](QUICK_START_SSML.md) to get started with SSML in 5 minutes.
>
> 📖 **Quick Reference**: See [SSML_QUICK_REFERENCE.md](SSML_QUICK_REFERENCE.md) for a condensed guide to all SSML tags and examples.
> 
> 🎯 **Practical Examples**: See [SSML_USE_CASES.md](SSML_USE_CASES.md) for real-world use cases (audiobooks, IVR, education, news, presentations, storytelling, customer service, accessibility).

### Enabling SSML Mode

To use SSML markup, add the `--ssml` flag to your command:

```bash
python synthesize.py "<speak>Your SSML markup here</speak>" output.wav --ssml --config config.ini
```

### Supported SSML Tags

#### 1. `<speak>` - Root Tag (Required)

All SSML content must be wrapped in the `<speak>` tag. It can control speed and pitch for the entire text.

**Parameters:**
- `speed` - Speech rate (recommended: 0.1 to 2.0, default: 1.0)
  - Values < 1.0: slower speech
  - Values > 1.0: faster speech
- `pitch` - Tone height (recommended: -1.0 to 1.0, default: 0.0)
  - Negative values: lower tone
  - Positive values: higher tone

**Example:**
```bash
# Normal speed with higher pitch
python synthesize.py "<speak pitch='0.5'>Привет, мир!</speak>" output.wav --ssml --config config.ini

# Fast speech with lower pitch
python synthesize.py "<speak speed='1.5' pitch='-0.3'>Быстрая речь с низким тоном</speak>" output.wav --ssml --config config.ini

# Slow speech
python synthesize.py "<speak speed='0.7'>Медленная речь для лучшего понимания</speak>" output.wav --ssml --config config.ini
```

#### 2. `<prosody>` - Control Speed and Pitch for Text Sections

The `<prosody>` tag allows you to change speed and pitch for specific parts of text, useful for emphasizing direct speech or important phrases.

**Parameters:** Same as `<speak>` (speed, pitch)

**Example:**
```bash
# Emphasize direct speech with different speed
python synthesize.py "<speak>Он сказал: <prosody speed='1.3'>Я уверен это сработает</prosody>, и ушел.</speak>" output.wav --ssml --config config.ini

# Different pitch for different speakers in a narrative
python synthesize.py "<speak>Рассказчик говорит <prosody pitch='0.5'>а герой отвечает высоким голосом</prosody></speak>" output.wav --ssml --config config.ini

# Combine speed and pitch changes
python synthesize.py "<speak>Обычный текст, а теперь <prosody speed='0.8' pitch='-0.5'>медленно и низко</prosody>.</speak>" output.wav --ssml --config config.ini
```

#### 3. `<break>` - Add Pauses

Insert pauses of any duration into your speech. Self-closing tag.

**Parameters:**
- `time` - Duration in seconds (default: 1s if not specified)
  - Must include "s" unit: `time="2s"`

**Example:**
```bash
# 1.5 second pause
python synthesize.py "<speak>Глава первая.<break time='1.5s'/>Начало истории.</speak>" output.wav --ssml --config config.ini

# Multiple pauses
python synthesize.py "<speak>Раз<break time='1s'/>Два<break time='1s'/>Три<break time='1s'/>Старт!</speak>" output.wav --ssml --config config.ini

# Default 1 second pause
python synthesize.py "<speak>Первая часть.<break/>Вторая часть.</speak>" output.wav --ssml --config config.ini
```

#### 4. `<voice>` - Change Voice and Emotion

Switch between different voices and emotional styles within the same synthesis.

**Parameters:**
- `name` - Voice name:
  - Male voices: `gandzhaev`, `gavrilov`
  - Female voices: `borisova`, `kishchik`
- `style` - Emotional style:
  - `neutral` - Calm/neutral state
  - `happy` - Joyful
  - `sad` - Sad
  - `angry` - Angry
  - `surprised` - Surprised

**Example:**
```bash
# Change voice mid-speech
python synthesize.py "<speak><voice name='gandzhaev'>Мужской голос</voice><break/><voice name='borisova'>Женский голос</voice></speak>" output.wav --ssml --config config.ini

# Different emotions
python synthesize.py "<speak><voice name='borisova' style='happy'>Я так рада!</voice><break/><voice name='borisova' style='sad'>Но теперь мне грустно.</voice></speak>" output.wav --ssml --config config.ini

# Multiple speakers dialogue
python synthesize.py "<speak><voice name='gandzhaev'>Как дела?</voice><break/><voice name='borisova' style='happy'>Отлично, спасибо!</voice></speak>" output.wav --ssml --config config.ini
```

### 📍 Stress Marks

Mark stressed vowels in words using `{'}` after the vowel:

```bash
# Correct pronunciation of ambiguous words
python synthesize.py "<speak>Мы ели жа{'}ркое, было очень жарко{'}е лето.</speak>" output.wav --ssml --config config.ini

# жа{'}ркое -> жАркое (the dish)
# жарко{'}е -> жаркОе (hot weather)
```

**Note:** Stress marks work in both SSML and plain text modes.

### 🎯 Complete SSML Examples

#### Example 1: Audiobook Chapter with Pauses and Speed Control

```bash
python synthesize.py "<speak>Глава 1.<break time='1.5s'/>Жаркое лето изменило все планы. Было решено сэкономить на поездке к морю и провести весь отпуск на даче.<break time='0.5s'/><prosody speed='1.2'>Я уверен вам понравится, поставим бассейн, будем шашлыки жарить</prosody> - резюмировал Георгий.<break time='0.5s'/>Супруга не разделяла радость: <prosody pitch='0.3'>Я чувствую комары нас съедят</prosody>.</speak>" audiobook.wav --ssml --config config.ini
```

#### Example 2: Dynamic Dialogue with Multiple Voices

```bash
python synthesize.py "<speak><voice name='gandzhaev' style='neutral'>Добрый день. Как прошло совещание?</voice><break time='0.8s'/><voice name='borisova' style='happy'>Отлично. Нас всех похвалили.</voice><break time='0.8s'/><voice name='gandzhaev' style='surprised'>Правда? Это замечательно.</voice></speak>" dialogue.wav --ssml --config config.ini
```

#### Example 3: Presentation with Speed Variations

```bash
python synthesize.py "<speak speed='1.1'>Добро пожаловать на презентацию.<break time='1s'/><prosody speed='0.9'>Сегодня мы рассмотрим три ключевых момента.</prosody><break time='1.5s'/>Первое:<break time='0.5s'/> повышение эффективности.<break time='0.8s'/>Второе:<break time='0.5s'/> снижение затрат.<break time='0.8s'/>Третье:<break time='0.5s'/> улучшение качества.</speak>" presentation.wav --ssml --config config.ini
```

#### Example 4: Emotional Narrative

```bash
python synthesize.py "<speak><voice name='borisova' style='neutral'>Это была обычная история.</voice><break time='0.8s'/><voice name='borisova' style='happy'>Но все изменилось в один прекрасный день.</voice><break time='0.8s'/><voice name='borisova' style='surprised'>Никто не ожидал такого поворота событий.</voice><break time='0.8s'/><voice name='borisova' style='sad'>К сожалению, конец был грустным.</voice></speak>" narrative.wav --ssml --config config.ini
```

### ⚠️ Important SSML Notes

1. **Quote Marks**: Always use straight double quotes `"` (ASCII 34) for parameter values, not curly quotes.

2. **Text vs SSML Fields**: 
   - Plain text → use without `--ssml` flag
   - SSML markup → use with `--ssml` flag
   - If you send SSML tags as plain text (without `--ssml`), the tags will be read aloud!

3. **Root Tag Required**: All SSML content must be wrapped in `<speak>` tags.

4. **Nesting**: You can nest `<prosody>` inside `<speak>`, and combine multiple tags.

5. **Stress Marks**: The `{'}` notation works in both SSML and plain text modes.

## 🛠️ Command-Line Options

```
usage: synthesize.py [-h] [--text-file TEXT_FILE] [--voice {gandzhaev,borisova,gavrilov,kishchik}]
                     [--sample-rate SAMPLE_RATE] [--config CONFIG]
                     [--client-id CLIENT_ID] [--client-secret CLIENT_SECRET]
                     [--iam-account IAM_ACCOUNT] [--iam-workspace IAM_WORKSPACE]
                     [--list-voices] [--ssml]
                     [text] output

Arguments:
  text                  Text to synthesize (plain text, SSML markup, or path to .txt file)
  output                Output audio file path (e.g., output.wav)

Options:
  -h, --help           Show help message and exit
  --text-file          Path to .txt file containing text to synthesize
  --voice              Voice to use for synthesis (default: gandzhaev)
  --sample-rate        Audio sample rate in Hz (default: 22050)
  --config             Path to config.ini file with credentials
  --client-id          Keycloak client ID (overrides config)
  --client-secret      Keycloak client secret (overrides config)
  --iam-account        IAM account name
  --iam-workspace      IAM workspace name
  --list-voices        List all available voices and exit
  --ssml               Treat input text as SSML markup (default: plain text)
```

## 📁 Project Structure

```
synthesis/
├── synthesize.py              # Main synthesis script
├── ssml_examples.py           # Helper script with SSML examples
├── test_ssml.sh               # Test script for SSML (bash)
├── test_ssml.ps1              # Test script for SSML (PowerShell)
├── setup.sh                   # Setup script for bash
├── setup.ps1                  # Setup script for PowerShell
├── config.ini                 # Configuration file (with your credentials)
├── config.ini.example         # Example configuration file
├── pyproject.toml             # Python project dependencies
│
├── Example Files:
├── example_script.txt         # Example plain text file for synthesis
├── example_ssml_script.txt    # Example SSML text file for synthesis
│
├── Documentation:
├── README.md                  # Main comprehensive documentation
├── QUICK_START_SSML.md        # 5-minute SSML quick start guide
├── SSML_QUICK_REFERENCE.md    # Quick SSML reference (all tags)
├── SSML_USE_CASES.md          # Real-world SSML use cases (25+ examples)
├── CHANGELOG_SSML.md          # SSML enhancement changelog
├── ENHANCEMENT_SUMMARY.md     # Summary of all SSML improvements
│
├── .gitignore                 # Git ignore rules
├── genproto/                  # gRPC protocol definitions
│   ├── tts_pb2.py
│   ├── tts_pb2_grpc.py
│   └── ...
├── ssml_examples_output/      # Generated SSML examples (created by ssml_examples.py)
└── venv/                      # Virtual environment (created during setup)
```

## 🔧 Configuration File Format

The `config.ini` file uses INI format with sections:

```ini
[keycloak]
# Required: Authentication credentials
client_id = your-client-id
client_secret = your-client-secret

[iam]
# Optional: IAM credentials
iam_account = demo
iam_workspace = default

[api]
# Optional: API settings (usually no need to change)
api_address = grpc.audiogram-demo.mts.ai
use_ssl = false
timeout = 60

[sso]
# Optional: SSO settings
sso_url = https://sso.dev.mts.ai
realm = audiogram-demo
verify_sso = false

[audio]
# Optional: Audio settings
sample_rate = 22050
```

## 🎯 Use Cases

1. **Quick Voice Testing**: Test different voices quickly to choose the best one for your project
2. **Prototype Development**: Generate audio samples for prototyping voice applications
3. **Content Creation**: Create audio content from text scripts with SSML control
4. **Voice Comparison**: Compare different voices with the same text
5. **Integration Testing**: Test TTS API integration before full implementation
6. **Audiobook Production**: Create dynamic audiobooks with pauses, speed variations, and emotional narration (load chapters from .txt files)
7. **Interactive Dialogues**: Generate multi-speaker dialogues with different voices and emotions
8. **Presentations**: Create presentation audio with emphasis and timing control (use text files for scripts)
9. **Educational Content**: Produce learning materials with adjustable speech speed and emphasis
10. **Batch Processing**: Process multiple text files to generate audio for podcasts, courses, or documentaries

## 🔍 Troubleshooting

### Authentication Errors

```
❌ Authentication failed: ...
```

**Solution**: Check your `client_id` and `client_secret` in `config.ini`. Make sure they are valid and not expired.

### Connection Errors

```
❌ gRPC Error: UNAVAILABLE
```

**Solutions**:
- Check your internet connection
- Verify the API address is correct
- Ensure SSL/TLS is properly configured

### Import Errors

```
Error: Missing protobuf definitions
```

**Solution**: Make sure the `genproto` folder is present in the project directory. Copy it from the main audiogram client project.

### Voice Not Found

```
❌ Error: Voice 'xyz' not found.
```

**Solution**: Use `--list-voices` to see available voices, or check the list in this README.

## 🔐 Security Notes

- **Never commit `config.ini`** with real credentials to version control
- The `.gitignore` file is configured to exclude `config.ini`
- Keep your client secret secure and don't share it publicly
- Consider using environment variables for production deployments

## 📊 Output Format

The service generates audio in the following format:

- **Encoding**: LINEAR16 (PCM)
- **Sample Rate**: 22050 Hz (default, configurable)
- **Channels**: Mono
- **File Format**: WAV
- **Language**: Russian (ru)

## 🌟 Examples with Different Voices

### Plain Text Examples

```bash
# Example 1: Male voice (default)
python synthesize.py "Добро пожаловать в наш сервис!" welcome_male.wav --config config.ini

# Example 2: Female voice
python synthesize.py "Добро пожаловать в наш сервис!" welcome_female.wav --voice borisova --config config.ini

# Example 3: Alternative male voice
python synthesize.py "Добро пожаловать в наш сервис!" welcome_male2.wav --voice gavrilov --config config.ini

# Example 4: Another alternative
python synthesize.py "Добро пожаловать в наш сервис!" welcome_male3.wav --voice kishchik --config config.ini
```

### SSML Examples

```bash
# Example 1: Speed control
python synthesize.py "<speak speed='1.3'>Добро пожаловать в наш сервис!</speak>" welcome_fast.wav --ssml --config config.ini

# Example 2: With emotion
python synthesize.py "<speak><voice name='borisova' style='happy'>Добро пожаловать в наш сервис!</voice></speak>" welcome_happy.wav --ssml --config config.ini

# Example 3: Multi-voice greeting
python synthesize.py "<speak><voice name='gandzhaev'>Добро пожаловать</voice><break/><voice name='borisova' style='happy'>в наш сервис!</voice></speak>" welcome_duo.wav --ssml --config config.ini

# Example 4: With pauses and emphasis
python synthesize.py "<speak>Добро пожаловать<break time='0.5s'/><prosody speed='0.9' pitch='0.3'>в наш сервис!</prosody></speak>" welcome_emphasis.wav --ssml --config config.ini
```

## 🔄 Batch Processing

Create a simple script for batch processing multiple texts:

### Option 1: Process multiple text strings

```bash
#!/bin/bash

# batch_synthesize.sh
declare -a texts=(
    "Первое сообщение"
    "Второе сообщение"
    "Третье сообщение"
)

for i in "${!texts[@]}"; do
    python synthesize.py "${texts[$i]}" "output_$i.wav" --voice gandzhaev --config config.ini
done
```

### Option 2: Process multiple text files

```bash
#!/bin/bash

# batch_synthesize_files.sh
for txtfile in scripts/*.txt; do
    filename=$(basename "$txtfile" .txt)
    python synthesize.py "$txtfile" "output/${filename}.wav" --voice gandzhaev --config config.ini
done
```

**PowerShell version:**

```powershell
# batch_synthesize_files.ps1
Get-ChildItem -Path "scripts\*.txt" | ForEach-Object {
    $outputFile = "output\$($_.BaseName).wav"
    python synthesize.py $_.FullName $outputFile --voice gandzhaev --config config.ini
}
```

## 📝 Advanced Usage

### SSML Examples Script

We provide a convenient helper script with pre-made SSML examples that you can use to learn and test different SSML features:

```bash
# List all available examples
python ssml_examples.py --list

# Generate a specific example
python ssml_examples.py --example dialogue --config config.ini

# Generate all examples at once
python ssml_examples.py --example all --config config.ini

# Specify output directory
python ssml_examples.py --example all --config config.ini --output-dir my_examples
```

**Available Examples:**
- `speed_control` - Demonstrates speed variations (slow, normal, fast)
- `pitch_control` - Demonstrates pitch variations (low, normal, high)
- `pauses` - Different pause durations
- `dialogue` - Multi-speaker dialogue with emotions
- `audiobook` - Audiobook-style narration with direct speech
- `presentation` - Professional presentation with emphasis
- `emotions` - Different emotional styles (neutral, happy, sad, surprised)
- `stress_marks` - Using stress marks for correct pronunciation
- `combined` - Complex example combining multiple features

The generated audio files will be saved in the `ssml_examples_output/` directory by default.

### Programmatic Usage

You can also import and use the synthesis function in your own Python scripts:

```python
from synthesize import synthesize_speech

# Plain text synthesis
synthesize_speech(
    text="Привет, мир!",
    voice_name="gandzhaev",
    output_file="output.wav",
    client_id="your-client-id",
    client_secret="your-client-secret",
    iam_account="demo",
    iam_workspace="default",
    sample_rate=22050,
)

# SSML synthesis
synthesize_speech(
    text="<speak speed='1.2'>Быстрая речь<break time='1s'/>с паузой</speak>",
    voice_name="borisova",
    output_file="ssml_output.wav",
    client_id="your-client-id",
    client_secret="your-client-secret",
    iam_account="demo",
    iam_workspace="default",
    sample_rate=22050,
    use_ssml=True,  # Enable SSML mode
)
```

## 🆘 Support

For issues with:
- **This tool**: Check the troubleshooting section above
- **Audiogram API**: Contact your API provider
- **Credentials**: Contact your administrator

## 📄 License

This is a demonstration client. Check with your Audiogram API provider for terms of use.

## 🙏 Credits

Built on top of the Audiogram TTS API using gRPC and Python.

---

**Made with ❤️ for easy speech synthesis**



