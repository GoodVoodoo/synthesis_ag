#!/usr/bin/env python3
"""
SSML Examples Script
Provides pre-made SSML examples for testing and learning different SSML features.
"""

import argparse
import sys
from pathlib import Path
from typing import Dict
import configparser

from synthesize import synthesize_speech


# Dictionary of SSML examples
SSML_EXAMPLES: Dict[str, tuple[str, str, str]] = {
    "speed_control": (
        "Speed Control",
        "borisova",
        """<speak>
Это нормальная скорость речи.
<break time='1s'/>
<prosody speed='0.7'>А это медленная речь для лучшего понимания.</prosody>
<break time='1s'/>
<prosody speed='1.5'>А это быстрая речь для экономии времени.</prosody>
</speak>"""
    ),
    
    "pitch_control": (
        "Pitch Control",
        "gandzhaev",
        """<speak>
Это нормальный тон голоса.
<break time='1s'/>
<prosody pitch='-0.5'>А это низкий тон голоса.</prosody>
<break time='1s'/>
<prosody pitch='0.5'>А это высокий тон голоса.</prosody>
</speak>"""
    ),
    
    "pauses": (
        "Pause Variations",
        "gandzhaev",
        """<speak>
Короткая пауза<break time='0.3s'/>готово.
<break time='1s'/>
Средняя пауза<break time='1s'/>готово.
<break time='1s'/>
Длинная пауза<break time='2s'/>готово.
</speak>"""
    ),
    
    "dialogue": (
        "Multi-Speaker Dialogue",
        "gandzhaev",  # Default voice, will be overridden by <voice> tags
        """<speak>
<voice name='gandzhaev' style='neutral'>Добрый день! Как прошла встреча?</voice>
<break time='0.8s'/>
<voice name='borisova' style='happy'>Отлично! Все согласились с нашим предложением!</voice>
<break time='0.8s'/>
<voice name='gandzhaev' style='surprised'>Правда? Это замечательная новость!</voice>
<break time='0.8s'/>
<voice name='borisova' style='neutral'>Да, теперь можем начинать работу над проектом.</voice>
</speak>"""
    ),
    
    "audiobook": (
        "Audiobook Style",
        "gavrilov",
        """<speak speed='0.95'>
Глава первая.<break time='1.5s'/>
Жа{'}ркое лето изменило все планы. Было решено сэкономить на поездке к морю и провести весь отпуск на даче.
<break time='0.8s'/>
<prosody speed='1.1'>Я уверен вам понравится, поставим бассейн, будем шашлыки жарить</prosody> - резюмировал Георгий.
<break time='0.8s'/>
Супруга не разделяла радость: <prosody pitch='0.3' speed='0.95'>Я чувствую комары нас съедят</prosody>.
</speak>"""
    ),
    
    "presentation": (
        "Professional Presentation",
        "borisova",
        """<speak speed='1.05'>
Добро пожаловать на презентацию наших результатов.<break time='1.2s'/>
<prosody speed='0.9'>Сегодня мы рассмотрим три ключевых направления.</prosody>
<break time='1.5s'/>
Первое:<break time='0.5s'/> <prosody pitch='0.2'>повышение эффективности на двадцать процентов</prosody>.<break time='1s'/>
Второе:<break time='0.5s'/> <prosody pitch='0.2'>снижение затрат на пятнадцать процентов</prosody>.<break time='1s'/>
Третье:<break time='0.5s'/> <prosody pitch='0.2'>улучшение качества продукции</prosody>.
<break time='1.5s'/>
Давайте рассмотрим каждый пункт подробнее.
</speak>"""
    ),
    
    "emotions": (
        "Emotional Variations",
        "borisova",
        """<speak>
<voice name='borisova' style='neutral'>Это нейтральная эмоция, спокойный рассказ.</voice>
<break time='1s'/>
<voice name='borisova' style='happy'>А это радость! Какой замечательный день!</voice>
<break time='1s'/>
<voice name='borisova' style='sad'>А это грусть... Все закончилось так печально.</voice>
<break time='1s'/>
<voice name='borisova' style='surprised'>А это удивление! Никто этого не ожидал!</voice>
</speak>"""
    ),
    
    "stress_marks": (
        "Stress Mark Usage",
        "gandzhaev",
        """<speak>
Сегодня на обед было жа{'}ркое из говядины.
<break time='1s'/>
На улице было очень жарко{'}е лето.
<break time='1.5s'/>
За{'}мок открывался старым ключом.
<break time='1s'/>
Древний замо{'}к стоял на холме.
</speak>"""
    ),
    
    "combined": (
        "Complex Combined Example",
        "gandzhaev",
        """<speak speed='1.0' pitch='0.0'>
<voice name='gandzhaev' style='neutral'>Внимание! Важное объявление!</voice>
<break time='1.5s'/>
<prosody speed='0.85'>
Уважаемые пассажиры,<break time='0.5s'/> поезд номер три тридцать семь
<break time='0.3s'/>
отправляется через <prosody pitch='0.3'>пять минут</prosody>
<break time='0.3s'/>
с платформы номер два.
</prosody>
<break time='1.2s'/>
<voice name='borisova' style='happy'>Желаем вам приятного путешествия!</voice>
</speak>"""
    ),
    
    "speed_comparison": (
        "Speed Comparison",
        "gavrilov",
        """<speak>
<prosody speed='0.5'>Это очень медленная речь, каждое слово произносится четко и разборчиво.</prosody>
<break time='1s'/>
Это нормальная скорость речи, комфортная для восприятия.
<break time='1s'/>
<prosody speed='1.5'>А это достаточно быстрая речь, которая помогает сократить время озвучивания.</prosody>
<break time='1s'/>
<prosody speed='2.0'>И это очень быстрая речь для максимальной экономии времени!</prosody>
</speak>"""
    ),
}


def list_examples():
    """Print all available examples."""
    print("\n📚 Available SSML Examples:\n")
    for key, (name, voice, _) in SSML_EXAMPLES.items():
        print(f"  • {key:<20} - {name} (voice: {voice})")
    print()


def generate_example(example_key: str, config_path: str, output_dir: Path, 
                     client_id: str = None, client_secret: str = None,
                     iam_account: str = None, iam_workspace: str = None):
    """Generate audio for a specific example."""
    
    if example_key not in SSML_EXAMPLES:
        print(f"❌ Error: Example '{example_key}' not found. Use --list to see all examples.")
        return False
    
    # Load credentials from config if available
    if config_path and not client_id:
        try:
            config_parser = configparser.ConfigParser()
            config_parser.read(config_path)
            
            client_id = config_parser.get("keycloak", "client_id", fallback=None)
            client_secret = config_parser.get("keycloak", "client_secret", fallback=None)
            iam_account = config_parser.get("iam", "iam_account", fallback=None)
            iam_workspace = config_parser.get("iam", "iam_workspace", fallback=None)
        except Exception as e:
            print(f"⚠️  Warning: Could not read config file: {e}")
    
    # Validate credentials
    if not client_id or not client_secret:
        print("❌ Error: Client ID and secret are required!")
        print("\nProvide them via:")
        print("  1. --config pointing to a config.ini file")
        print("  2. --client-id and --client-secret arguments")
        return False
    
    name, voice, ssml_text = SSML_EXAMPLES[example_key]
    output_file = output_dir / f"{example_key}.wav"
    
    print(f"\n🎙️  Generating: {name}")
    print(f"📝 Using voice: {voice}")
    print(f"📁 Output: {output_file}")
    
    try:
        synthesize_speech(
            text=ssml_text,
            voice_name=voice,
            output_file=str(output_file),
            client_id=client_id,
            client_secret=client_secret,
            iam_account=iam_account,
            iam_workspace=iam_workspace,
            use_ssml=True,
        )
        print(f"✅ Successfully generated: {output_file}\n")
        return True
    except Exception as e:
        print(f"❌ Failed to generate {example_key}: {e}\n")
        return False


def main():
    parser = argparse.ArgumentParser(
        description="🎨 SSML Examples Generator - Test and learn SSML features",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # List all available examples
  python ssml_examples.py --list
  
  # Generate a specific example
  python ssml_examples.py --example dialogue --config config.ini
  
  # Generate all examples
  python ssml_examples.py --example all --config config.ini
  
  # Specify output directory
  python ssml_examples.py --example all --config config.ini --output-dir my_examples
        """
    )
    
    parser.add_argument(
        "--list",
        action="store_true",
        help="List all available examples and exit"
    )
    parser.add_argument(
        "--example",
        help=f"Example to generate ('all' for all examples). Available: {', '.join(SSML_EXAMPLES.keys())}"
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
        "--output-dir",
        default="ssml_examples_output",
        help="Output directory for generated audio files (default: ssml_examples_output)"
    )
    
    args = parser.parse_args()
    
    # List examples and exit
    if args.list:
        list_examples()
        sys.exit(0)
    
    # Validate that --example is provided
    if not args.example:
        print("❌ Error: Please specify --example or use --list to see available examples.")
        parser.print_help()
        sys.exit(1)
    
    # Create output directory
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    print(f"📂 Output directory: {output_dir}")
    
    # Generate examples
    if args.example.lower() == "all":
        print(f"\n🎵 Generating all {len(SSML_EXAMPLES)} examples...\n")
        success_count = 0
        
        for key in SSML_EXAMPLES.keys():
            if generate_example(
                key, 
                args.config, 
                output_dir,
                args.client_id,
                args.client_secret,
                args.iam_account,
                args.iam_workspace
            ):
                success_count += 1
        
        print(f"\n✨ Generated {success_count}/{len(SSML_EXAMPLES)} examples successfully!")
        print(f"📁 All files saved to: {output_dir}/")
        
    else:
        # Generate single example
        success = generate_example(
            args.example,
            args.config,
            output_dir,
            args.client_id,
            args.client_secret,
            args.iam_account,
            args.iam_workspace
        )
        
        if not success:
            sys.exit(1)


if __name__ == "__main__":
    main()
