# 🎯 SSML Practical Use Cases

Real-world examples of how to use SSML for different applications and scenarios.

> ⚠️ **Command Line Note**: Examples below are formatted with line breaks for readability. When copying to your terminal, put the SSML on a single line to avoid shell issues with special characters (especially `!`). See [QUICK_START_SSML.md](QUICK_START_SSML.md) for single-line examples.

## 📚 Table of Contents

1. [Audiobook Production](#-audiobook-production)
2. [IVR & Voice Assistants](#-ivr--voice-assistants)
3. [Educational Content](#-educational-content)
4. [News & Broadcasting](#-news--broadcasting)
5. [Presentation & Training](#-presentation--training)
6. [Interactive Storytelling](#-interactive-storytelling)
7. [Customer Service Messages](#-customer-service-messages)
8. [Accessibility Applications](#-accessibility-applications)

---

## 📚 Audiobook Production

### Chapter Introduction with Dramatic Pauses

```bash
python synthesize.py "<speak speed='0.92'><prosody pitch='-0.2'>Глава двадцать третья.</prosody><break time='2s'/><prosody pitch='0.1'>Последняя встреча</prosody><break time='2.5s'/>Дождливым вечером, когда город погрузился во тьму, она приняла решение, которое изменило всё.</speak>" chapter_intro.wav --ssml --config config.ini
```

### Dialogue Between Characters

```bash
python synthesize.py "<speak speed='1.0'>
Старик посмотрел на путника и заговорил:
<break time='0.8s'/>
<voice name='gavrilov' style='neutral'>Куда путь держишь, странник?</voice>
<break time='1s'/>
Путник ответил с улыбкой:
<break time='0.8s'/>
<voice name='gandzhaev' style='happy'>Иду на север, к снежным горам.</voice>
<break time='1s'/>
<voice name='gavrilov' style='sad'>Опасная дорога, - вздохнул старик, - многие не вернулись оттуда.</voice>
</speak>" audiobook_dialogue.wav --ssml --config config.ini
```

### Emphasizing Emotional Moments

```bash
python synthesize.py "<speak speed='0.88'>
Она стояла у окна и смотрела на дождь.
<break time='1.2s'/>
<prosody speed='0.75' pitch='-0.3'>
Впервые за долгие годы она почувствовала себя по-настоящему одинокой.
</prosody>
<break time='1.5s'/>
Слезы медленно катились по её щекам.
</speak>" emotional_moment.wav --ssml --config config.ini
```

---

## 📞 IVR & Voice Assistants

### Welcome Message with Clear Instructions

```bash
python synthesize.py "<speak speed='1.0'>
Добро пожаловать в службу поддержки клиентов!
<break time='1s'/>
Для получения информации о балансе нажмите <prosody pitch='0.3'>один</prosody>.
<break time='0.5s'/>
Для разговора с оператором нажмите <prosody pitch='0.3'>два</prosody>.
<break time='0.5s'/>
Для возврата в главное меню нажмите <prosody pitch='0.3'>ноль</prosody>.
</speak>" ivr_welcome.wav --ssml --config config.ini
```

### Voice Assistant Response

```bash
python synthesize.py "<speak><voice name='borisova' style='happy'>Хорошо</voice><break time='0.5s'/>Я установила будильник на <prosody pitch='0.2'>семь часов утра</prosody>.<break time='0.8s'/>Нужно ли что-нибудь еще?</speak>" assistant_response.wav --ssml --config config.ini
```

### Error Message with Empathy

```bash
python synthesize.py "<speak>
<voice name='borisova' style='sad'>Извините,</voice>
<break time='0.5s'/>
<prosody speed='0.9'>
Я не смогла найти информацию о вашем заказе.
<break time='0.8s'/>
Пожалуйста, попробуйте повторить запрос или обратитесь к оператору.
</prosody>
</speak>" error_empathy.wav --ssml --config config.ini
```

---

## 🎓 Educational Content

### Math Lesson with Clear Pronunciation

```bash
python synthesize.py "<speak speed='0.9'>
Урок математики. Тема: умножение дробей.
<break time='1.5s'/>
Давайте рассмотрим пример.
<break time='1s'/>
<prosody speed='0.75' pitch='0.2'>
Две третьих умножить на три четверых
</prosody>
<break time='0.8s'/>
равняется
<break time='0.5s'/>
<prosody speed='0.7' pitch='0.3'>одной второй</prosody>.
<break time='1.5s'/>
Теперь вы попробуйте решить самостоятельно.
</speak>" math_lesson.wav --ssml --config config.ini
```

### Foreign Language Pronunciation

```bash
python synthesize.py "<speak speed='0.85'>
Урок английского языка. Слово дня:
<break time='1s'/>
<prosody speed='0.6'>Beautiful</prosody>
<break time='1s'/>
Повторим медленно:
<break time='0.5s'/>
<prosody speed='0.5'>Beau-ti-ful</prosody>
<break time='1s'/>
А теперь в нормальном темпе:
<break time='0.5s'/>
Beautiful
<break time='1s'/>
Отлично! Давайте повторим еще раз.
</speak>" language_lesson.wav --ssml --config config.ini
```

### Historical Date Emphasis

```bash
python synthesize.py "<speak speed='0.95'>
Важные даты Второй мировой войны.
<break time='1.5s'/>
<prosody pitch='0.3'>Первого сентября тысяча девятьсот тридцать девятого года</prosody>
<break time='0.8s'/>
началось вторжение в Польшу.
<break time='1.2s'/>
<prosody pitch='0.3'>Девятого мая тысяча девятьсот сорок пятого года</prosody>
<break time='0.8s'/>
Германия капитулировала.
</speak>" history_lesson.wav --ssml --config config.ini
```

---

## 📰 News & Broadcasting

### Breaking News Alert

```bash
python synthesize.py "<speak>
<voice name='gandzhaev' style='surprised'>Внимание! Экстренное сообщение!</voice>
<break time='1s'/>
<prosody speed='1.1'>
По данным метеослужбы, в течение следующих двух часов ожидается сильная гроза.
<break time='0.8s'/>
Рекомендуется воздержаться от поездок и оставаться в помещении.
</prosody>
</speak>" breaking_news.wav --ssml --config config.ini
```

### Weather Forecast

```bash
python synthesize.py "<speak speed='1.05'>
<voice name='borisova' style='neutral'>
Прогноз погоды на завтра.
<break time='1s'/>
Утром ожидается <prosody pitch='0.2'>плюс пять градусов</prosody>,
<break time='0.5s'/>
днем температура поднимется до <prosody pitch='0.3'>плюс двенадцати градусов</prosody>.
<break time='0.8s'/>
Возможен небольшой дождь во второй половине дня.
<break time='1s'/>
Желаем вам хорошего дня!
</voice>
</speak>" weather_forecast.wav --ssml --config config.ini
```

### Sports Commentary Style

```bash
python synthesize.py "<speak speed='1.15'>
<voice name='gandzhaev' style='surprised'>
Невероятно! <break time='0.3s'/>
Гол на последней минуте!
<break time='0.8s'/>
</voice>
<prosody speed='1.3'>
Форвард получает пас, обходит защитника, и - бьет!
</prosody>
<break time='0.5s'/>
<voice name='gandzhaev' style='happy'>
Счет три-два в пользу нашей команды!
</voice>
</speak>" sports_commentary.wav --ssml --config config.ini
```

---

## 💼 Presentation & Training

### Corporate Presentation Opening

```bash
python synthesize.py "<speak speed='1.0'>
<voice name='borisova' style='happy'>
Добрый день, уважаемые коллеги!
</voice>
<break time='1.5s'/>
<prosody speed='0.95'>
Сегодня я расскажу вам о результатах нашей работы за прошедший квартал.
<break time='1.2s'/>
Мы достигли трех важных целей:
<break time='1s'/>
Первое:<break time='0.5s'/> <prosody pitch='0.2'>рост продаж на двадцать процентов</prosody>.
<break time='0.8s'/>
Второе:<break time='0.5s'/> <prosody pitch='0.2'>расширение клиентской базы</prosody>.
<break time='0.8s'/>
Третье:<break time='0.5s'/> <prosody pitch='0.2'>повышение удовлетворенности клиентов</prosody>.
</prosody>
</speak>" presentation_opening.wav --ssml --config config.ini
```

### Safety Training Instruction

```bash
python synthesize.py "<speak speed='0.9'>
<voice name='gandzhaev' style='neutral'>
Инструкция по технике безопасности.
<break time='1.5s'/>
<prosody pitch='0.3'>Внимание! Это важно для вашей безопасности!</prosody>
<break time='1.2s'/>
Шаг первый:
<break time='0.5s'/>
<prosody speed='0.85'>
Убедитесь, что оборудование отключено от сети.
</prosody>
<break time='1s'/>
Шаг второй:
<break time='0.5s'/>
<prosody speed='0.85'>
Наденьте защитные очки и перчатки.
</prosody>
<break time='1s'/>
Только после этого можно приступать к работе.
</voice>
</speak>" safety_training.wav --ssml --config config.ini
```

---

## 📖 Interactive Storytelling

### Children's Story with Sound Effects Pauses

```bash
python synthesize.py "<speak speed='0.95'>
<voice name='borisova' style='happy'>
Жил-был маленький ёжик.
<break time='1s'/>
Каждое утро он гулял по лесу
<break time='0.5s'/>
и собирал <prosody pitch='0.4'>вкусные яблочки</prosody>.
<break time='1.2s'/>
</voice>
<voice name='borisova' style='surprised'>
Однажды он встретил белочку!
<break time='0.8s'/>
</voice>
<prosody speed='1.15' pitch='0.5'>
Привет, ёжик! Хочешь поиграть?
</prosody>
<break time='0.8s'/>
<voice name='borisova' style='happy'>
И они стали лучшими друзьями.
</voice>
</speak>" children_story.wav --ssml --config config.ini
```

### Mystery Story with Suspense

```bash
python synthesize.py "<speak speed='0.85'>
<prosody pitch='-0.3'>
Темная ночь окутала старый особняк.
<break time='1.5s'/>
</prosody>
<prosody speed='0.7' pitch='-0.4'>
Где-то на втором этаже раздались странные звуки.
<break time='2s'/>
</prosody>
<voice name='gandzhaev' style='surprised'>
<prosody speed='1.2'>
Кто там?!
</prosody>
</voice>
<break time='1.5s'/>
<prosody speed='0.75'>
Но ответа не последовало...
</prosody>
</speak>" mystery_story.wav --ssml --config config.ini
```

---

## 🛍️ Customer Service Messages

### Order Confirmation

```bash
python synthesize.py "<speak>
<voice name='borisova' style='happy'>
Спасибо за ваш заказ!
</voice>
<break time='1s'/>
<prosody speed='0.95'>
Ваш заказ номер <prosody pitch='0.2'>три два один</prosody>
<break time='0.5s'/>
принят в обработку.
<break time='1s'/>
Ожидаемая дата доставки:
<break time='0.5s'/>
<prosody pitch='0.2'>пятнадцатое ноября</prosody>.
<break time='1.2s'/>
Мы отправим вам SMS-уведомление, когда заказ будет в пути.
</prosody>
</speak>" order_confirmation.wav --ssml --config config.ini
```

### Appointment Reminder

```bash
python synthesize.py "<speak speed='1.0'>
Напоминание о записи.
<break time='1s'/>
<prosody pitch='0.2'>Завтра</prosody>,
<break time='0.3s'/>
<prosody pitch='0.3'>пятнадцатого ноября</prosody>,
<break time='0.3s'/>
в <prosody pitch='0.3'>десять часов утра</prosody>
<break time='0.8s'/>
у вас назначена встреча с врачом.
<break time='1.2s'/>
Если вам нужно перенести визит, позвоните нам по телефону,
<break time='0.5s'/>
указанному в SMS.
</speak>" appointment_reminder.wav --ssml --config config.ini
```

### Hold Message

```bash
python synthesize.py "<speak>
<voice name='borisova' style='neutral'>
Пожалуйста, оставайтесь на линии.
<break time='1s'/>
<prosody speed='0.9'>
Все операторы сейчас заняты.
<break time='0.8s'/>
Ваш звонок очень важен для нас.
<break time='1s'/>
Примерное время ожидания: <prosody pitch='0.2'>две минуты</prosody>.
</prosody>
</voice>
</speak>" hold_message.wav --ssml --config config.ini
```

---

## ♿ Accessibility Applications

### Screen Reader Enhancement

```bash
python synthesize.py "<speak speed='1.0'>
<prosody pitch='0.2'>Главная страница</prosody>.
<break time='0.5s'/>
Три элемента:
<break time='0.5s'/>
Кнопка <prosody pitch='0.3'>Войти</prosody>,
<break time='0.3s'/>
Кнопка <prosody pitch='0.3'>Регистрация</prosody>,
<break time='0.3s'/>
Ссылка <prosody pitch='0.3'>Забыли пароль</prosody>.
</speak>" screen_reader.wav --ssml --config config.ini
```

### Navigation Instructions

```bash
python synthesize.py "<speak speed='0.9'>
<voice name='borisova' style='neutral'>
Маршрут до ближайшей станции метро.
<break time='1s'/>
Шаг первый:
<break time='0.5s'/>
<prosody speed='0.85'>
Выйдите из здания и поверните направо.
</prosody>
<break time='1s'/>
Шаг второй:
<break time='0.5s'/>
<prosody speed='0.85'>
Пройдите прямо двести метров до перекрестка.
</prosody>
<break time='1s'/>
Шаг третий:
<break time='0.5s'/>
<prosody speed='0.85'>
Поверните налево. Вход в метро будет справа через пятьдесят метров.
</prosody>
</voice>
</speak>" navigation.wav --ssml --config config.ini
```

---

## 💡 Tips for Each Use Case

### General Guidelines

1. **Audiobooks**: Use slower speed (0.85-0.95) and pauses between paragraphs
2. **IVR**: Keep speed normal (1.0-1.1) and use clear pitch changes for numbers
3. **Education**: Use slower speed (0.85-0.9) and emphasize key terms
4. **News**: Use slightly faster speed (1.05-1.15) for urgency
5. **Presentations**: Use normal speed (0.95-1.05) with strategic pauses
6. **Storytelling**: Vary speed and emotion for dramatic effect
7. **Customer Service**: Use warm, friendly voice with normal speed
8. **Accessibility**: Use clear pronunciation and structured information

### Speed Recommendations by Use Case

| Use Case | Speed Range | Reason |
|----------|------------|---------|
| Audiobooks | 0.85 - 0.95 | Comfortable listening |
| IVR Menus | 0.95 - 1.05 | Clear instructions |
| Education | 0.85 - 0.90 | Better comprehension |
| News | 1.05 - 1.15 | Professional pace |
| Presentations | 0.95 - 1.05 | Balanced delivery |
| Children's Content | 0.90 - 1.00 | Engaging but clear |
| Emergency Alerts | 0.85 - 0.95 | Ensure understanding |
| Accessibility | 0.90 - 1.00 | Clear navigation |

---

## 🚀 Quick Command Template

Use this template for your own content:

```bash
python synthesize.py "<speak speed='[SPEED]' pitch='[PITCH]'>
[Your text here]
<break time='[TIME]s'/>
<prosody speed='[SPEED]' pitch='[PITCH]'>[Emphasized text]</prosody>
<voice name='[VOICE]' style='[EMOTION]'>[Dialogue]</voice>
</speak>" output.wav --ssml --config config.ini
```

Replace:
- `[SPEED]`: 0.1 to 2.0
- `[PITCH]`: -1.0 to 1.0  
- `[TIME]`: pause duration in seconds
- `[VOICE]`: gandzhaev, borisova, gavrilov, kishchik
- `[EMOTION]`: neutral, happy, sad, angry, surprised

---

**Made with ❤️ for practical SSML applications**

