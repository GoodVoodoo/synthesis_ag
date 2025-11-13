# 🚀 SSML Quick Start Guide

Get started with SSML in 5 minutes!

## Step 1: Test Your Setup (30 seconds)

```bash
# On macOS/Linux:
./test_ssml.sh

# On Windows PowerShell:
.\test_ssml.ps1
```

If all tests pass ✅, you're ready to use SSML!

---

## Step 2: Try Your First SSML Command (1 minute)

### Basic Example - Speed Control

```bash
python synthesize.py "<speak speed='1.5'>Привет! Это быстрая речь.</speak>" fast.wav --ssml --config config.ini
```

### Listen to the Result
Play `fast.wav` to hear fast speech!

---

## Step 3: Explore Pre-Made Examples (3 minutes)

### List All Examples
```bash
python ssml_examples.py --list
```

### Generate a Dialogue Example
```bash
python ssml_examples.py --example dialogue --config config.ini
```

### Generate ALL Examples
```bash
python ssml_examples.py --example all --config config.ini
```

All examples will be saved to `ssml_examples_output/` directory.

---

## Step 4: Learn the Basic Tags (2 minutes)

### 1. `<speak>` - The Root Tag (REQUIRED)
```xml
<speak>Your text here</speak>
<speak speed='1.5'>Fast speech</speak>
<speak pitch='0.5'>High pitch</speak>
```

### 2. `<break>` - Add Pauses
```xml
<speak>First part<break time='2s'/>Second part</speak>
```

### 3. `<prosody>` - Control Sections
```xml
<speak>Normal, <prosody speed='1.5'>now fast</prosody>, normal again</speak>
```

### 4. `<voice>` - Change Voice
```xml
<speak>
  <voice name='gandzhaev'>Male voice</voice>
  <voice name='borisova' style='happy'>Happy female voice!</voice>
</speak>
```

---

## Common SSML Patterns

### Pattern 1: Audiobook Style
```bash
python synthesize.py "<speak speed='0.9'>
Глава 1.<break time='1.5s'/>
Была темная и бурная ночь.
</speak>" audiobook.wav --ssml --config config.ini
```

### Pattern 2: Multi-Speaker Dialogue
```bash
python synthesize.py "<speak>
<voice name='gandzhaev'>Как дела?</voice>
<break time='0.8s'/>
<voice name='borisova' style='happy'>Отлично, спасибо!</voice>
</speak>" dialogue.wav --ssml --config config.ini
```

### Pattern 3: Presentation with Emphasis
```bash
python synthesize.py "<speak speed='1.05'>
Добро пожаловать на нашу презентацию.<break time='1s'/>
Сегодня мы обсудим три ключевых момента:
<break time='0.8s'/>
Первое:<break time='0.3s'/> <prosody pitch='0.2'>эффективность</prosody>.
<break time='0.8s'/>
Второе:<break time='0.3s'/> <prosody pitch='0.2'>снижение затрат</prosody>.
</speak>" presentation.wav --ssml --config config.ini
```

### Pattern 4: Speed Variations
```bash
python synthesize.py "<speak>
<prosody speed='0.7'>Медленная речь для ясности.</prosody>
<break time='1s'/>
Обычная скорость речи здесь.
<break time='1s'/>
<prosody speed='1.5'>Быстрая речь для экономии времени.</prosody>
</speak>" speeds.wav --ssml --config config.ini
```

---

## Quick Reference Card

### Speed Values
- `0.5` = Very slow
- `0.8` = Slow
- `1.0` = Normal (default)
- `1.3` = Fast
- `1.7` = Very fast

### Pitch Values
- `-0.5` = Low pitch
- `0.0` = Normal (default)
- `0.5` = High pitch

### Voices
- **Male**: `gandzhaev`, `gavrilov`
- **Female**: `borisova`, `kishchik`

### Emotions
- `neutral` - Calm (default)
- `happy` - Joyful
- `sad` - Sad
- `angry` - Angry
- `surprised` - Surprised

### Pause Durations
- `0.3s` = Short pause
- `1s` = Normal pause (default)
- `2s` = Long pause

---

## Need More Help?

### 📖 Documentation
- **Quick Reference**: `SSML_QUICK_REFERENCE.md` - All tags and syntax
- **Use Cases**: `SSML_USE_CASES.md` - Real-world examples
- **Full Docs**: `README.md` - Complete documentation
- **Changelog**: `CHANGELOG_SSML.md` - What's new

### 🧪 Testing
- **Test Script**: Run `./test_ssml.sh` (or `.ps1`) to verify setup
- **Examples**: `python ssml_examples.py --list` for pre-made examples

### 💡 Tips
1. Always wrap SSML in `<speak>` tags
2. Use `--ssml` flag for SSML content
3. Use straight quotes `"` not curly quotes
4. Test with examples first, then customize
5. Start simple, add complexity gradually

---

## Common Mistakes to Avoid

### ❌ Mistake 1: Forgetting --ssml flag
```bash
# WRONG - tags will be read aloud!
python synthesize.py "<speak>Text</speak>" output.wav --config config.ini

# CORRECT
python synthesize.py "<speak>Text</speak>" output.wav --ssml --config config.ini
```

### ❌ Mistake 2: Missing <speak> tags
```xml
<!-- WRONG -->
<break time='1s'/>Hello world

<!-- CORRECT -->
<speak><break time='1s'/>Hello world</speak>
```

### ❌ Mistake 3: Wrong quote marks
```xml
<!-- WRONG - curly quotes -->
<speak speed="1.5">Text</speak>

<!-- CORRECT - straight quotes -->
<speak speed='1.5'>Text</speak>
```

### ❌ Mistake 4: Missing 's' in time
```xml
<!-- WRONG -->
<break time='2'/>

<!-- CORRECT -->
<break time='2s'/>
```

---

## Your First Custom SSML

Try creating your own! Use this template:

```bash
python synthesize.py "<speak speed='1.0'>
[Ваш основной текст здесь]
<break time='1s'/>
<prosody speed='1.2'>[Выделенный текст]</prosody>
<break time='0.5s'/>
<voice name='borisova' style='happy'>[Радостный голос]</voice>
</speak>" my_custom.wav --ssml --config config.ini
```

Replace the bracketed parts with your own content!

---

## Next Steps

1. ✅ Ran test script
2. ✅ Generated examples
3. ✅ Tried basic patterns
4. 🎯 **Next**: Browse `SSML_USE_CASES.md` for your specific use case
5. 🎯 **Then**: Create your own SSML content
6. 🎯 **Finally**: Share your creations!

---

**Time to Master SSML**: ~5 minutes to start, ~30 minutes to proficiency

**Made with ❤️ for quick SSML learning**

