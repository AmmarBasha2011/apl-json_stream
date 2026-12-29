Last updated: 2026-12-04

# مكتبة json_stream للغة APL

مكتبة json_stream للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `json_stream`.

## التثبيت

```
عمار مكتبة تحميل json_stream
```

أو من داخل مشروعك:

```apl
استورد json_stream
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `json_stream`، فلازم تكون متسطبة:

```
pip install json-stream
```

## الكلمات اللي بتضيفها

**106 عنصراً عربياً** (الدوال: 56، الثوابت: 50).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جسون_تدفق_أساس_بيرسيستينت_ستريمينج_JSON_أساس` | `json_stream.base.PersistentStreamingJSONBase` | دالة |
| `جسون_تدفق_أساس_بيرسيستينت_ستريمينج_JSON_أساس_ترانسينت` | `json_stream.base.PersistentStreamingJSONBase.transient` | دالة |
| `جسون_تدفق_أساس_بيرسيستينت_ستريمينج_JSON_قائمة` | `json_stream.base.PersistentStreamingJSONList` | دالة |
| `جسون_تدفق_أساس_بيرسيستينت_ستريمينج_JSON_وبجيكت` | `json_stream.base.PersistentStreamingJSONObject` | دالة |
| `جسون_تدفق_أساس_بيرسيستينت_ستريمينج_JSON_وبجيكت_عناصر` | `json_stream.base.PersistentStreamingJSONObject.items` | دالة |
| `جسون_تدفق_أساس_بيرسيستينت_ستريمينج_JSON_وبجيكت_قيم` | `json_stream.base.PersistentStreamingJSONObject.values` | دالة |
| `جسون_تدفق_أساس_بيرسيستينت_ستريمينج_JSON_وبجيكت_مفاتيح` | `json_stream.base.PersistentStreamingJSONObject.keys` | دالة |
| `جسون_تدفق_أساس_ترانسينت_اكسيس_استثناء` | `json_stream.base.TransientAccessException` | دالة |
| `جسون_تدفق_أساس_ترانسينت_ستريمينج_JSON_أساس` | `json_stream.base.TransientStreamingJSONBase` | دالة |
| `جسون_تدفق_أساس_ترانسينت_ستريمينج_JSON_أساس_بيرسيستينت` | `json_stream.base.TransientStreamingJSONBase.persistent` | دالة |
| `جسون_تدفق_أساس_ترانسينت_ستريمينج_JSON_قائمة` | `json_stream.base.TransientStreamingJSONList` | دالة |
| `جسون_تدفق_أساس_ترانسينت_ستريمينج_JSON_وبجيكت` | `json_stream.base.TransientStreamingJSONObject` | دالة |
| `جسون_تدفق_أساس_ترانسينت_ستريمينج_JSON_وبجيكت_عناصر` | `json_stream.base.TransientStreamingJSONObject.items` | دالة |
| `جسون_تدفق_أساس_ترانسينت_ستريمينج_JSON_وبجيكت_قيم` | `json_stream.base.TransientStreamingJSONObject.values` | دالة |
| `جسون_تدفق_أساس_ترانسينت_ستريمينج_JSON_وبجيكت_مفاتيح` | `json_stream.base.TransientStreamingJSONObject.keys` | دالة |
| `جسون_تدفق_أساس_ستريمينج_JSON_أساس` | `json_stream.base.StreamingJSONBase` | دالة |
| `جسون_تدفق_أساس_ستريمينج_JSON_أساس_اقرأ_كل` | `json_stream.base.StreamingJSONBase.read_all` | دالة |
| `جسون_تدفق_أساس_ستريمينج_JSON_أساس_فاكتوري` | `json_stream.base.StreamingJSONBase.factory` | دالة |
| `جسون_تدفق_أساس_ستريمينج_JSON_قائمة` | `json_stream.base.StreamingJSONList` | دالة |
| `جسون_تدفق_أساس_ستريمينج_JSON_وبجيكت` | `json_stream.base.StreamingJSONObject` | دالة |
| `جسون_تدفق_أساس_ستريمينج_JSON_وبجيكت_جلب` | `json_stream.base.StreamingJSONObject.get` | دالة |
| `جسون_تدفق_أساس_ستريمينج_JSON_وبجيكت_عناصر` | `json_stream.base.StreamingJSONObject.items` | دالة |
| `جسون_تدفق_أساس_ستريمينج_JSON_وبجيكت_قيم` | `json_stream.base.StreamingJSONObject.values` | دالة |
| `جسون_تدفق_أساس_ستريمينج_JSON_وبجيكت_مفاتيح` | `json_stream.base.StreamingJSONObject.keys` | دالة |
| `جسون_تدفق_توكينيزير_توكين_نوع` | `json_stream.tokenizer.TokenType` | دالة |
| `جسون_تدفق_توكينيزير_توكينيز` | `json_stream.tokenizer.tokenize` | دالة |
| `جسون_تدفق_توكينيزير_حالة` | `json_stream.tokenizer.State` | دالة |
| `جسون_تدفق_توكينيزير_سبيسيال_حرف` | `json_stream.tokenizer.SpecialChar` | دالة |
| `جسون_تدفق_ريكويستس_حمّل` | `json_stream.requests.load` | دالة |
| `جسون_تدفق_ريكويستس_حمّل_كثير` | `json_stream.requests.load_many` | دالة |
| `جسون_تدفق_ريكويستس_فيسيت` | `json_stream.requests.visit` | دالة |
| `جسون_تدفق_ريكويستس_فيسيت_كثير` | `json_stream.requests.visit_many` | دالة |
| `جسون_تدفق_فرّغ_JSON_تدفق_ينكودير` | `json_stream.dump.JSONStreamEncoder` | دالة |
| `جسون_تدفق_فرّغ_JSON_تدفق_ينكودير_افتراضي` | `json_stream.dump.JSONStreamEncoder.default` | دالة |
| `جسون_تدفق_فرّغ_ثريدينج_ثريد_ساف_JSON_تدفق_ينكودير` | `json_stream.dump.threading.ThreadSafeJSONStreamEncoder` | دالة |
| `جسون_تدفق_فرّغ_ثريدينج_ثريد_ساف_JSON_تدفق_ينكودير_افتراضي` | `json_stream.dump.threading.ThreadSafeJSONStreamEncoder.default` | دالة |
| `جسون_تدفق_فيسيتور_فيسيت` | `json_stream.visitor.visit` | دالة |
| `جسون_تدفق_فيسيتور_فيسيت_كثير` | `json_stream.visitor.visit_many` | دالة |
| `جسون_تدفق_لودير_حمّل` | `json_stream.loader.load` | دالة |
| `جسون_تدفق_لودير_حمّل_كثير` | `json_stream.loader.load_many` | دالة |
| `جسون_تدفق_هتبكس_حمّل` | `json_stream.httpx.load` | دالة |
| `جسون_تدفق_هتبكس_حمّل_كثير` | `json_stream.httpx.load_many` | دالة |
| `جسون_تدفق_هتبكس_فيسيت` | `json_stream.httpx.visit` | دالة |
| `جسون_تدفق_هتبكس_فيسيت_كثير` | `json_stream.httpx.visit_many` | دالة |
| `جسون_تدفق_وتيل_إلى_ستاندارد_أنواع` | `json_stream.util.to_standard_types` | دالة |
| `جسون_تدفق_وتيل_كونتيكست` | `json_stream.util.Context` | دالة |
| `جسون_تدفق_وريتير_ستريمابل` | `json_stream.writer.Streamable` | دالة |
| `جسون_تدفق_وريتير_ستريمابل_قائمة` | `json_stream.writer.StreamableList` | دالة |
| `جسون_تدفق_وريتير_ستريمابل_قائمة_2` | `json_stream.writer.streamable_list` | دالة |
| `جسون_تدفق_وريتير_ستريمابل_قاموس` | `json_stream.writer.StreamableDict` | دالة |
| `جسون_تدفق_وريتير_ستريمابل_قاموس_2` | `json_stream.writer.streamable_dict` | دالة |
| `جسون_تدفق_وريتير_ستريمابل_قاموس_عناصر` | `json_stream.writer.StreamableDict.items` | دالة |
| `جسون_تدفق_يتيراتورس_يتيرابل_تدفق` | `json_stream.iterators.IterableStream` | دالة |
| `جسون_تدفق_يتيراتورس_يتيرابل_تدفق_ريدابل` | `json_stream.iterators.IterableStream.readable` | دالة |
| `جسون_تدفق_يتيراتورس_يتيرابل_تدفق_ريدينتو` | `json_stream.iterators.IterableStream.readinto` | دالة |
| `جسون_تدفق_يتيراتورس_ينسور_ملف` | `json_stream.iterators.ensure_file` | دالة |
| `جسون_تدفق_أساس_ستريمينج_JSON_أساس_ينكومبليت_ERROR` | `json_stream.base.StreamingJSONBase.INCOMPLETE_ERROR` | ثابت |
| `جسون_تدفق_أساس_ستريمينج_JSON_قائمة_ينكومبليت_ERROR` | `json_stream.base.StreamingJSONList.INCOMPLETE_ERROR` | ثابت |
| `جسون_تدفق_أساس_ستريمينج_JSON_وبجيكت_ينكومبليت_ERROR` | `json_stream.base.StreamingJSONObject.INCOMPLETE_ERROR` | ثابت |
| `جسون_تدفق_أساس_نص` | `json_stream.base.STRING` | ثابت |
| `جسون_تدفق_أساس_وبيراتور` | `json_stream.base.OPERATOR` | ثابت |
| `جسون_تدفق_توكينيزير_توكين_نوع_NULL` | `json_stream.tokenizer.TokenType.NULL` | ثابت |
| `جسون_تدفق_توكينيزير_توكين_نوع_بولين` | `json_stream.tokenizer.TokenType.BOOLEAN` | ثابت |
| `جسون_تدفق_توكينيزير_توكين_نوع_رقم` | `json_stream.tokenizer.TokenType.NUMBER` | ثابت |
| `جسون_تدفق_توكينيزير_توكين_نوع_نص` | `json_stream.tokenizer.TokenType.STRING` | ثابت |
| `جسون_تدفق_توكينيزير_توكين_نوع_وبيراتور` | `json_stream.tokenizer.TokenType.OPERATOR` | ثابت |
| `جسون_تدفق_توكينيزير_حالة_FALSE_1` | `json_stream.tokenizer.State.FALSE_1` | ثابت |
| `جسون_تدفق_توكينيزير_حالة_FALSE_2` | `json_stream.tokenizer.State.FALSE_2` | ثابت |
| `جسون_تدفق_توكينيزير_حالة_FALSE_3` | `json_stream.tokenizer.State.FALSE_3` | ثابت |
| `جسون_تدفق_توكينيزير_حالة_FALSE_4` | `json_stream.tokenizer.State.FALSE_4` | ثابت |
| `جسون_تدفق_توكينيزير_حالة_INF_1` | `json_stream.tokenizer.State.INF_1` | ثابت |
| `جسون_تدفق_توكينيزير_حالة_INF_2` | `json_stream.tokenizer.State.INF_2` | ثابت |
| `جسون_تدفق_توكينيزير_حالة_INF_3` | `json_stream.tokenizer.State.INF_3` | ثابت |
| `جسون_تدفق_توكينيزير_حالة_INF_4` | `json_stream.tokenizer.State.INF_4` | ثابت |
| `جسون_تدفق_توكينيزير_حالة_INF_5` | `json_stream.tokenizer.State.INF_5` | ثابت |
| `جسون_تدفق_توكينيزير_حالة_INF_6` | `json_stream.tokenizer.State.INF_6` | ثابت |
| `جسون_تدفق_توكينيزير_حالة_INF_7` | `json_stream.tokenizer.State.INF_7` | ثابت |
| `جسون_تدفق_توكينيزير_حالة_NAN_1` | `json_stream.tokenizer.State.NAN_1` | ثابت |
| `جسون_تدفق_توكينيزير_حالة_NAN_2` | `json_stream.tokenizer.State.NAN_2` | ثابت |
| `جسون_تدفق_توكينيزير_حالة_NULL_1` | `json_stream.tokenizer.State.NULL_1` | ثابت |
| `جسون_تدفق_توكينيزير_حالة_NULL_2` | `json_stream.tokenizer.State.NULL_2` | ثابت |
| `جسون_تدفق_توكينيزير_حالة_NULL_3` | `json_stream.tokenizer.State.NULL_3` | ثابت |
| `جسون_تدفق_توكينيزير_حالة_TRUE_1` | `json_stream.tokenizer.State.TRUE_1` | ثابت |
| `جسون_تدفق_توكينيزير_حالة_TRUE_2` | `json_stream.tokenizer.State.TRUE_2` | ثابت |
| `جسون_تدفق_توكينيزير_حالة_TRUE_3` | `json_stream.tokenizer.State.TRUE_3` | ثابت |
| `جسون_تدفق_توكينيزير_حالة_فلوتينج_POINT` | `json_stream.tokenizer.State.FLOATING_POINT` | ثابت |
| `جسون_تدفق_توكينيزير_حالة_فلوتينج_POINT_0` | `json_stream.tokenizer.State.FLOATING_POINT_0` | ثابت |
| `جسون_تدفق_توكينيزير_حالة_نص` | `json_stream.tokenizer.State.STRING` | ثابت |
| `جسون_تدفق_توكينيزير_حالة_نص_END` | `json_stream.tokenizer.State.STRING_END` | ثابت |
| `جسون_تدفق_توكينيزير_حالة_نص_يسكاب` | `json_stream.tokenizer.State.STRING_ESCAPE` | ثابت |
| `جسون_تدفق_توكينيزير_حالة_ونيكود` | `json_stream.tokenizer.State.UNICODE` | ثابت |
| `جسون_تدفق_توكينيزير_حالة_ونيكود_سوروجات` | `json_stream.tokenizer.State.UNICODE_SURROGATE` | ثابت |
| `جسون_تدفق_توكينيزير_حالة_ونيكود_سوروجات_START` | `json_stream.tokenizer.State.UNICODE_SURROGATE_START` | ثابت |
| `جسون_تدفق_توكينيزير_حالة_ونيكود_سوروجات_نص_يسكاب` | `json_stream.tokenizer.State.UNICODE_SURROGATE_STRING_ESCAPE` | ثابت |
| `جسون_تدفق_توكينيزير_حالة_وهيتيسباك` | `json_stream.tokenizer.State.WHITESPACE` | ثابت |
| `جسون_تدفق_توكينيزير_حالة_ينتيجير` | `json_stream.tokenizer.State.INTEGER` | ثابت |
| `جسون_تدفق_توكينيزير_حالة_ينتيجير_0` | `json_stream.tokenizer.State.INTEGER_0` | ثابت |
| `جسون_تدفق_توكينيزير_حالة_ينتيجير_EXP` | `json_stream.tokenizer.State.INTEGER_EXP` | ثابت |
| `جسون_تدفق_توكينيزير_حالة_ينتيجير_EXP_0` | `json_stream.tokenizer.State.INTEGER_EXP_0` | ثابت |
| `جسون_تدفق_توكينيزير_حالة_ينتيجير_SIGN` | `json_stream.tokenizer.State.INTEGER_SIGN` | ثابت |
| `جسون_تدفق_توكينيزير_سبيسيال_حرف_EOF` | `json_stream.tokenizer.SpecialChar.EOF` | ثابت |
| `جسون_تدفق_توكينيزير_سوروجات` | `json_stream.tokenizer.SURROGATE` | ثابت |
| `جسون_تدفق_ريكويستس_كونتينت_CHUNK_SIZE` | `json_stream.requests.CONTENT_CHUNK_SIZE` | ثابت |
| `جسون_تدفق_هتبكس_كونتينت_CHUNK_SIZE` | `json_stream.httpx.CONTENT_CHUNK_SIZE` | ثابت |
| `جسون_تدفق_وتيل_كونتيكست_DICT` | `json_stream.util.Context.DICT` | ثابت |
| `جسون_تدفق_وتيل_كونتيكست_LIST` | `json_stream.util.Context.LIST` | ثابت |
