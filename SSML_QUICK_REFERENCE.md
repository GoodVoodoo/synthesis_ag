# 🎨 SSML Quick Reference Guide

Quick reference for Speech Synthesis Markup Language (SSML) tags supported by Audiogram TTS.

## 📌 Basic Usage

To use SSML, add the `--ssml` flag to your command:

```bash
python synthesize.py "<speak>Your SSML here</speak>" output.wav --ssml --config config.ini
```

## 🏷️ Supported Tags

### 1. `<speak>` - Root Tag ⭐ REQUIRED

All SSML content must be wrapped in `<speak>` tags.

**Attributes:**
- `speed` - Speech rate (0.1 to 2.0, default: 1.0)
- `pitch` - Tone height (-1.0 to 1.0, default: 0.0)

**Examples:**
```xml
<speak>Basic text</speak>
<speak speed='1.5'>Fast speech</speak>
<speak pitch='0.5'>High pitch</speak>
<speak speed='0.8' pitch='-0.3'>Slow and low</speak>
```

---

### 2. `<prosody>` - Section Control

Control speed and pitch for specific text sections.

**Attributes:**
- `speed` - Same as `<speak>`
- `pitch` - Same as `<speak>`

**Example:**
```xml
<speak>
  Normal text, then 
  <prosody speed='1.3'>fast section</prosody>, 
  back to normal.
</speak>
```

---

### 3. `<break>` - Pauses

Add pauses of any duration. Self-closing tag.

**Attributes:**
- `time` - Duration in seconds (e.g., `"1.5s"`, default: `"1s"`)

**Examples:**
```xml
<speak>First part<break/>Second part</speak>
<speak>Wait<break time='2s'/>Done!</speak>
```

---

### 4. `<voice>` - Change Voice & Emotion

Switch voices and emotional styles.

**Attributes:**
- `name` - Voice name:
  - **Male:** `gandzhaev`, `gavrilov`
  - **Female:** `borisova`, `kishchik`
- `style` - Emotion:
  - `neutral` - Calm/neutral
  - `happy` - Joyful
  - `sad` - Sad
  - `angry` - Angry
  - `surprised` - Surprised

**Examples:**
```xml
<speak>
  <voice name='gandzhaev'>Male voice</voice>
  <break/>
  <voice name='borisova' style='happy'>Happy female voice!</voice>
</speak>
```

---

## 🎯 Stress Marks

Mark stressed vowels using `{'}` after the vowel:

```xml
<speak>жа{'}ркое лето</speak>  <!-- жАркое (dish) -->
<speak>жарко{'}е лето</speak>  <!-- жаркОе (hot) -->
```

**Note:** Works in both SSML and plain text modes!

---

## 💡 Quick Examples

### Speed Variations
```xml
<speak speed='0.7'>Slow</speak>
<speak speed='1.0'>Normal</speak>
<speak speed='1.5'>Fast</speak>
```

### Pitch Variations
```xml
<speak pitch='-0.5'>Low pitch</speak>
<speak pitch='0.0'>Normal pitch</speak>
<speak pitch='0.5'>High pitch</speak>
```

### Dialogue
```xml
<speak>
  <voice name='gandzhaev'>How are you?</voice>
  <break time='0.8s'/>
  <voice name='borisova' style='happy'>Great, thanks!</voice>
</speak>
```

### Audiobook Style
```xml
<speak speed='0.9'>
  Chapter 1.<break time='1.5s'/>
  It was a dark and stormy night.
  <break time='0.8s'/>
  <prosody speed='1.2'>Quick footsteps approached</prosody>, 
  whispered the narrator.
</speak>
```

### Presentation
```xml
<speak speed='1.05'>
  Welcome to our presentation.<break time='1s'/>
  <prosody speed='0.9'>Today we'll cover three topics:</prosody>
  <break time='1.5s'/>
  First:<break time='0.5s'/> <prosody pitch='0.2'>efficiency</prosody>.
  <break time='0.8s'/>
  Second:<break time='0.5s'/> <prosody pitch='0.2'>cost reduction</prosody>.
</speak>
```

---

## ⚠️ Important Notes

1. **Quote Marks**: Use straight double quotes `"` (ASCII 34), not curly quotes.

2. **Root Tag Required**: All SSML must be wrapped in `<speak>` tags.

3. **Plain Text vs SSML**:
   - Without `--ssml` flag → plain text (tags will be read aloud!)
   - With `--ssml` flag → SSML processing

4. **Nesting**: You can nest `<prosody>` inside `<speak>` and combine tags.

5. **Speed Range**: Recommended 0.1 to 2.0
   - < 1.0 = slower
   - > 1.0 = faster

6. **Pitch Range**: Recommended -1.0 to 1.0
   - Negative = lower tone
   - Positive = higher tone

---

## 🚀 Command Examples

### Basic SSML
```bash
python synthesize.py "<speak>Hello world</speak>" output.wav --ssml --config config.ini
```

### With Speed Control
```bash
python synthesize.py "<speak speed='1.5'>Fast speech</speak>" output.wav --ssml --config config.ini
```

### With Pauses
```bash
python synthesize.py "<speak>First<break time='2s'/>Second</speak>" output.wav --ssml --config config.ini
```

### Multiple Voices
```bash
python synthesize.py "<speak><voice name='gandzhaev'>Male</voice><break/><voice name='borisova'>Female</voice></speak>" output.wav --ssml --config config.ini
```

### Complex Example
```bash
python synthesize.py "<speak speed='0.95'>Chapter 1<break time='1.5s'/><prosody speed='1.1'>Direct speech here</prosody>, said the narrator.</speak>" output.wav --ssml --config config.ini
```

---

## 🎓 Learning Resources

### Pre-made Examples

Use the `ssml_examples.py` script to generate and listen to various examples:

```bash
# List all examples
python ssml_examples.py --list

# Generate specific example
python ssml_examples.py --example dialogue --config config.ini

# Generate all examples
python ssml_examples.py --example all --config config.ini
```

### Available Example Categories

- `speed_control` - Speed variations
- `pitch_control` - Pitch variations
- `pauses` - Pause durations
- `dialogue` - Multi-speaker dialogues
- `audiobook` - Audiobook narration
- `presentation` - Professional presentations
- `emotions` - Emotional styles
- `stress_marks` - Pronunciation control
- `combined` - Complex combinations

---

## 📚 Full Documentation

For complete documentation with detailed explanations and more examples, see [README.md](README.md).

---

**Made with ❤️ for easy speech synthesis**

