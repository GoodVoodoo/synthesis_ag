#!/usr/bin/env python3
"""
Simple Audio Synthesis Service
Synthesizes speech using Audiogram TTS API with pre-configured voices.
"""

import argparse
import sys
from pathlib import Path
from typing import Optional

import grpc
from keycloak import KeycloakOpenID

# Import protobuf definitions (you'll need to copy these from the main project)
try:
    from genproto import tts_pb2, tts_pb2_grpc
except ImportError:
    print("Error: Missing protobuf definitions. Please copy the 'genproto' folder from the main project.")
    sys.exit(1)


# Default configuration
DEFAULT_CONFIG = {
    "api_address": "grpc.audiogram-demo.mts.ai",
    "use_ssl": True,
    "timeout": 60,
    "sso_url": "https://sso.dev.mts.ai",
    "realm": "audiogram-demo",
    "verify_sso": False,
    "sample_rate": 22050,  # Default sample rate
}

# Four default voices with descriptions
DEFAULT_VOICES = {
    "gandzhaev": "Male voice, Russian",
    "borisova": "Female voice, Russian",
    "gavrilov": "Male voice, Russian (alternative)",
    "kishchik": "Male voice, Russian (alternative 2)"
}


def get_access_token(
    sso_url: str,
    realm: str,
    client_id: str,
    client_secret: str,
    verify: bool = True
) -> str:
    """Get SSO access token from Keycloak."""
    print("🔐 Authenticating with SSO...")
    sso_connection = KeycloakOpenID(
        sso_url,
        realm,
        client_id,
        client_secret,
        verify=verify,
    )
    token_info = sso_connection.token(grant_type="client_credentials")
    return token_info["access_token"]


def create_grpc_channel(api_address: str, use_ssl: bool = True) -> grpc.Channel:
    """Create a gRPC channel with appropriate SSL configuration."""
    if use_ssl:
        credentials = grpc.ssl_channel_credentials()
        return grpc.secure_channel(api_address, credentials)
    else:
        return grpc.insecure_channel(api_address)


def synthesize_speech(
    text: str,
    voice_name: str,
    output_file: str,
    client_id: str,
    client_secret: str,
    iam_account: Optional[str] = None,
    iam_workspace: Optional[str] = None,
    sample_rate: int = 22050,
    config: dict = None,
    use_ssml: bool = False,
) -> None:
    """
    Synthesize speech from text using specified voice.
    
    Args:
        text: Text to synthesize (plain text or SSML markup)
        voice_name: Name of the voice to use
        output_file: Path where to save the audio file
        client_id: Keycloak client ID
        client_secret: Keycloak client secret
        iam_account: Optional IAM account name
        iam_workspace: Optional IAM workspace name
        sample_rate: Audio sample rate (default: 22050)
        config: Configuration dictionary
        use_ssml: Whether to treat text as SSML markup (default: False)
    """
    if config is None:
        config = DEFAULT_CONFIG
    
    # Validate voice
    if voice_name not in DEFAULT_VOICES:
        print(f"❌ Error: Voice '{voice_name}' not found.")
        print(f"\n📢 Available voices:")
        for voice, description in DEFAULT_VOICES.items():
            print(f"  • {voice}: {description}")
        sys.exit(1)
    
    # Get access token
    try:
        access_token = get_access_token(
            config["sso_url"],
            config["realm"],
            client_id,
            client_secret,
            config["verify_sso"],
        )
    except Exception as e:
        print(f"❌ Authentication failed: {e}")
        sys.exit(1)
    
    # Prepare metadata
    metadata = [("authorization", f"Bearer {access_token}")]
    if iam_account:
        metadata.append(("x-ai-account", iam_account))
    if iam_workspace:
        metadata.append(("x-ai-workspace", iam_workspace))
    
    # Create synthesis request
    synthesize_options = tts_pb2.SynthesizeOptions(
        voice_style=tts_pb2.VOICE_STYLE_NEUTRAL,
    )
    
    # Use either text or ssml field based on use_ssml parameter
    request_params = {
        "sample_rate_hertz": sample_rate,
        "voice_name": voice_name,
        "encoding": tts_pb2.LINEAR_PCM,
        "language_code": "ru",
        "synthesize_options": synthesize_options,
    }
    
    if use_ssml:
        request_params["ssml"] = text
    else:
        request_params["text"] = text
    
    request = tts_pb2.SynthesizeSpeechRequest(**request_params)
    
    # Connect and synthesize
    print(f"\n🎙️  Synthesizing with voice: {voice_name}")
    print(f"📝 {'SSML' if use_ssml else 'Text'}: {text}")
    print(f"🔊 Sample rate: {sample_rate} Hz")
    print(f"🌐 Connecting to: {config['api_address']}")
    
    try:
        with create_grpc_channel(config["api_address"], config["use_ssl"]) as channel:
            stub = tts_pb2_grpc.TTSStub(channel)
            
            response, call = stub.Synthesize.with_call(
                request,
                metadata=metadata,
                timeout=config["timeout"],
            )
            
            # Save audio
            output_path = Path(output_file)
            output_path.write_bytes(response.audio)
            
            print(f"\n✅ Success!")
            print(f"📁 Audio saved to: {output_file}")
            print(f"📊 Audio size: {len(response.audio)} bytes")
            
            # Show response metadata
            metadata_dict = dict(call.initial_metadata())
            if 'request_id' in metadata_dict:
                print(f"🆔 Request ID: {metadata_dict['request_id']}")
            
    except grpc.RpcError as e:
        print(f"\n❌ gRPC Error: {e.code()}")
        print(f"   Details: {e.details()}")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        description="🎤 Simple Audio Synthesis Service - Synthesize speech with ease!",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=f"""
Available voices:
{chr(10).join(f"  • {voice}: {desc}" for voice, desc in DEFAULT_VOICES.items())}

Examples:
  # Basic usage
  python synthesize.py "Hello, world!" output.wav --voice gandzhaev
  
  # Use config file
  python synthesize.py "Привет!" hello.wav --voice borisova --config config.ini
  
  # Read from text file
  python synthesize.py script.txt output.wav --voice gandzhaev --config config.ini
  
  # Or explicitly specify text file
  python synthesize.py --text-file script.txt output.wav --voice gandzhaev --config config.ini
  
  # Custom sample rate
  python synthesize.py "Test" test.wav --voice gavrilov --sample-rate 16000
  
  # SSML with speed and pitch control
  python synthesize.py "<speak speed='1.5' pitch='0.5'>Быстрая речь</speak>" output.wav --ssml --config config.ini
  
  # SSML with pauses
  python synthesize.py "<speak>Привет<break time='2s'/>как дела?</speak>" output.wav --ssml --config config.ini
  
  # SSML from file
  python synthesize.py script_ssml.txt output.wav --ssml --config config.ini
        """
    )
    
    parser.add_argument(
        "text",
        nargs='?',
        help="Text to synthesize or path to .txt file"
    )
    parser.add_argument(
        "--text-file",
        help="Path to .txt file containing text to synthesize"
    )
    parser.add_argument(
        "output",
        help="Output audio file path (e.g., output.wav)"
    )
    parser.add_argument(
        "--voice",
        default="gandzhaev",
        choices=list(DEFAULT_VOICES.keys()),
        help="Voice to use for synthesis (default: gandzhaev)"
    )
    parser.add_argument(
        "--sample-rate",
        type=int,
        default=22050,
        help="Audio sample rate in Hz (default: 22050)"
    )
    parser.add_argument(
        "--config",
        help="Path to config.ini file with credentials"
    )
    parser.add_argument(
        "--client-id",
        help="Keycloak client ID (overrides config)"
    )
    parser.add_argument(
        "--client-secret",
        help="Keycloak client secret (overrides config)"
    )
    parser.add_argument(
        "--iam-account",
        help="IAM account name"
    )
    parser.add_argument(
        "--iam-workspace",
        help="IAM workspace name"
    )
    parser.add_argument(
        "--list-voices",
        action="store_true",
        help="List all available voices and exit"
    )
    parser.add_argument(
        "--ssml",
        action="store_true",
        help="Treat input text as SSML markup (default: plain text)"
    )
    
    args = parser.parse_args()
    
    # List voices and exit
    if args.list_voices:
        print("\n📢 Available voices:\n")
        for voice, description in DEFAULT_VOICES.items():
            print(f"  • {voice:<12} - {description}")
        print()
        sys.exit(0)
    
    # Determine text source and read if from file
    text_to_synthesize = None
    
    if args.text_file:
        # Explicitly specified text file
        text_file_path = Path(args.text_file)
        if not text_file_path.exists():
            print(f"❌ Error: Text file not found: {args.text_file}")
            sys.exit(1)
        if not text_file_path.suffix.lower() == '.txt':
            print(f"⚠️  Warning: File doesn't have .txt extension: {args.text_file}")
        try:
            text_to_synthesize = text_file_path.read_text(encoding='utf-8')
            print(f"📄 Reading text from file: {args.text_file}")
            print(f"📏 Text length: {len(text_to_synthesize)} characters")
        except Exception as e:
            print(f"❌ Error reading text file: {e}")
            sys.exit(1)
    elif args.text:
        # Check if text argument is actually a file path
        text_path = Path(args.text)
        if text_path.exists() and text_path.is_file():
            # It's a file, try to read it
            try:
                text_to_synthesize = text_path.read_text(encoding='utf-8')
                print(f"📄 Reading text from file: {args.text}")
                print(f"📏 Text length: {len(text_to_synthesize)} characters")
            except Exception as e:
                # If reading fails, treat it as plain text
                print(f"⚠️  Warning: Could not read as file, treating as plain text: {e}")
                text_to_synthesize = args.text
        else:
            # It's plain text
            text_to_synthesize = args.text
    else:
        print("❌ Error: No text provided!")
        print("\nProvide text via:")
        print("  1. Direct text: python synthesize.py \"Your text\" output.wav")
        print("  2. Text file: python synthesize.py script.txt output.wav")
        print("  3. --text-file flag: python synthesize.py --text-file script.txt output.wav")
        sys.exit(1)
    
    # Load credentials from config file if provided
    client_id = args.client_id
    client_secret = args.client_secret
    iam_account = args.iam_account
    iam_workspace = args.iam_workspace
    
    if args.config:
        try:
            import configparser
            config_parser = configparser.ConfigParser()
            config_parser.read(args.config)
            
            if not client_id:
                client_id = config_parser.get("keycloak", "client_id", fallback=None)
            if not client_secret:
                client_secret = config_parser.get("keycloak", "client_secret", fallback=None)
            if not iam_account:
                iam_account = config_parser.get("iam", "iam_account", fallback=None)
            if not iam_workspace:
                iam_workspace = config_parser.get("iam", "iam_workspace", fallback=None)
        except Exception as e:
            print(f"⚠️  Warning: Could not read config file: {e}")
    
    # Validate credentials
    if not client_id or not client_secret:
        print("❌ Error: Client ID and secret are required!")
        print("\nProvide them via:")
        print("  1. --client-id and --client-secret arguments")
        print("  2. --config pointing to a config.ini file")
        sys.exit(1)
    
    # Synthesize
    synthesize_speech(
        text=text_to_synthesize,
        voice_name=args.voice,
        output_file=args.output,
        client_id=client_id,
        client_secret=client_secret,
        iam_account=iam_account,
        iam_workspace=iam_workspace,
        sample_rate=args.sample_rate,
        use_ssml=args.ssml,
    )


if __name__ == "__main__":
    main()



