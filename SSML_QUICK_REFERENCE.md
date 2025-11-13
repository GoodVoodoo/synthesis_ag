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
<speak>Базовый текст</speak>
<speak speed='1.5'>Быстрая речь</speak>
<speak pitch='0.5'>Высокий тон</speak>
<speak speed='0.8' pitch='-0.3'>Медленно и низко</speak>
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
  Обычный текст, затем 
  <prosody speed='1.3'>быстрая секция</prosody>, 
  обратно к обычному.
</speak>
```

---

### 3. `<break>` - Pauses

Add pauses of any duration. Self-closing tag.

**Attributes:**
- `time` - Duration in seconds (e.g., `"1.5s"`, default: `"1s"`)

**Examples:**
```xml
<speak>Первая часть<break/>Вторая часть</speak>
<speak>Ждите<break time='2s'/>Готово!</speak>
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
  <voice name='gandzhaev'>Мужской голос</voice>
  <break/>
  <voice name='borisova' style='happy'>Радостный женский голос!</voice>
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
<speak speed='0.7'>Медленно</speak>
<speak speed='1.0'>Нормально</speak>
<speak speed='1.5'>Быстро</speak>
```

### Pitch Variations
```xml
<speak pitch='-0.5'>Низкий тон</speak>
<speak pitch='0.0'>Нормальный тон</speak>
<speak pitch='0.5'>Высокий тон</speak>
```

### Dialogue
```xml
<speak>
  <voice name='gandzhaev'>Как дела?</voice>
  <break time='0.8s'/>
  <voice name='borisova' style='happy'>Отлично, спасибо!</voice>
</speak>
```

### Audiobook Style
```xml
<speak speed='0.9'>
  Глава 1.<break time='1.5s'/>
  Была темная и бурная ночь.
  <break time='0.8s'/>
  <prosody speed='1.2'>Быстрые шаги приближались</prosody>, 
  прошептал рассказчик.
</speak>
```

### Presentation
```xml
<speak speed='1.05'>
  Добро пожаловать на нашу презентацию.<break time='1s'/>
  <prosody speed='0.9'>Сегодня мы рассмотрим три темы:</prosody>
  <break time='1.5s'/>
  Первое:<break time='0.5s'/> <prosody pitch='0.2'>эффективность</prosody>.
  <break time='0.8s'/>
  Второе:<break time='0.5s'/> <prosody pitch='0.2'>снижение затрат</prosody>.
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
python synthesize.py "<speak>Привет, мир</speak>" output.wav --ssml --config config.ini
```

### With Speed Control
```bash
python synthesize.py "<speak speed='1.5'>Быстрая речь</speak>" output.wav --ssml --config config.ini
```

### With Pauses
```bash
python synthesize.py "<speak>Первое<break time='2s'/>Второе</speak>" output.wav --ssml --config config.ini
```

### Multiple Voices
```bash
python synthesize.py "<speak><voice name='gandzhaev'>Мужской</voice><break/><voice name='borisova'>Женский</voice></speak>" output.wav --ssml --config config.ini
```

### Complex Example
```bash
python synthesize.py "<speak speed='0.95'>Глава 1<break time='1.5s'/><prosody speed='1.1'>Прямая речь здесь</prosody>, сказал рассказчик.</speak>" output.wav --ssml --config config.ini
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

