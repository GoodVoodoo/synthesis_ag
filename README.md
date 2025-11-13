# 🎤 Simple Audio Synthesis Service

A user-friendly service for synthesizing speech using the Audiogram TTS API. This tool makes it easy to generate high-quality speech audio from text using pre-configured Russian voices.

## ✨ Features

- **Simple to Use**: Single command to synthesize speech
- **Four Default Voices**: Pre-configured Russian voices ready to use
- **High Quality**: Default 22050 Hz sample rate for excellent audio quality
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

## 🛠️ Command-Line Options

```
usage: synthesize.py [-h] [--voice {gandzhaev,borisova,gavrilov,kishchik}]
                     [--sample-rate SAMPLE_RATE] [--config CONFIG]
                     [--client-id CLIENT_ID] [--client-secret CLIENT_SECRET]
                     [--iam-account IAM_ACCOUNT] [--iam-workspace IAM_WORKSPACE]
                     [--list-voices]
                     text output

Arguments:
  text                  Text to synthesize
  output                Output audio file path (e.g., output.wav)

Options:
  -h, --help           Show help message and exit
  --voice              Voice to use for synthesis (default: gandzhaev)
  --sample-rate        Audio sample rate in Hz (default: 22050)
  --config             Path to config.ini file with credentials
  --client-id          Keycloak client ID (overrides config)
  --client-secret      Keycloak client secret (overrides config)
  --iam-account        IAM account name
  --iam-workspace      IAM workspace name
  --list-voices        List all available voices and exit
```

## 📁 Project Structure

```
synthesis/
├── synthesize.py          # Main synthesis script
├── config.ini            # Configuration file (with your credentials)
├── pyproject.toml        # Python project dependencies
├── README.md             # This file
├── .gitignore           # Git ignore rules
├── genproto/            # gRPC protocol definitions
│   ├── tts_pb2.py
│   ├── tts_pb2_grpc.py
│   └── ...
└── venv/                # Virtual environment (created during setup)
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
3. **Content Creation**: Create audio content from text scripts
4. **Voice Comparison**: Compare different voices with the same text
5. **Integration Testing**: Test TTS API integration before full implementation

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

## 🔄 Batch Processing

Create a simple script for batch processing multiple texts:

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

## 📝 Advanced Usage

### Programmatic Usage

You can also import and use the synthesis function in your own Python scripts:

```python
from synthesize import synthesize_speech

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


