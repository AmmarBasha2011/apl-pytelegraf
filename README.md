Last updated: 2026-12-07

# مكتبة pytelegraf للغة APL

مكتبة telegraf للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `telegraf`.

## التثبيت

```
عمار مكتبة تحميل pytelegraf
```

أو من داخل مشروعك:

```apl
استورد telegraf
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `telegraf`، فلازم تكون متسطبة:

```
pip install pytelegraf
```

## الكلمات اللي بتضيفها

**17 عنصراً عربياً** (الدوال: 15، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تيليجراف_بروتوكول_سطر` | `telegraf.protocol.Line` | دالة |
| `تيليجراف_بروتوكول_سطر_إلى_سطر_بروتوكول` | `telegraf.protocol.Line.to_line_protocol` | دالة |
| `تيليجراف_بروتوكول_سطر_جلب_اوتبوت_تاجس` | `telegraf.protocol.Line.get_output_tags` | دالة |
| `تيليجراف_بروتوكول_سطر_جلب_اوتبوت_تيميستامب` | `telegraf.protocol.Line.get_output_timestamp` | دالة |
| `تيليجراف_بروتوكول_سطر_جلب_اوتبوت_قيم` | `telegraf.protocol.Line.get_output_values` | دالة |
| `تيليجراف_بروتوكول_سطر_جلب_اوتبوت_ميسوريمينت` | `telegraf.protocol.Line.get_output_measurement` | دالة |
| `تيليجراف_كلينت_تيليجراف_كلينت` | `telegraf.client.TelegrafClient` | دالة |
| `تيليجراف_كلينت_تيليجراف_كلينت_سيند` | `telegraf.client.TelegrafClient.send` | دالة |
| `تيليجراف_كلينت_كلينت_أساس` | `telegraf.client.ClientBase` | دالة |
| `تيليجراف_كلينت_كلينت_أساس_سيند` | `telegraf.client.ClientBase.send` | دالة |
| `تيليجراف_كلينت_كلينت_أساس_متري` | `telegraf.client.ClientBase.metric` | دالة |
| `تيليجراف_كلينت_هتب_كلينت` | `telegraf.client.HttpClient` | دالة |
| `تيليجراف_كلينت_هتب_كلينت_سيند` | `telegraf.client.HttpClient.send` | دالة |
| `تيليجراف_وتيلس_فورمات_قيمة` | `telegraf.utils.format_value` | دالة |
| `تيليجراف_وتيلس_فورمات_نص` | `telegraf.utils.format_string` | دالة |
| `تيليجراف_ديفاولتس_HOST` | `telegraf.defaults.HOST` | ثابت |
| `تيليجراف_ديفاولتس_PORT` | `telegraf.defaults.PORT` | ثابت |
