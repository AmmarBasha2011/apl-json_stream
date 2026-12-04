"""مولّد تلقائياً — مكتبة json_stream لـ APL.

مكتبة json_stream للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية json_stream، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JSON_STREAM_FUNCS = {
    "جسون_تدفق_أساس_بيرسيستينت_ستريمينج_JSON_أساس": "json_stream.base.PersistentStreamingJSONBase",
    "جسون_تدفق_أساس_بيرسيستينت_ستريمينج_JSON_أساس_ترانسينت": "json_stream.base.PersistentStreamingJSONBase.transient",
    "جسون_تدفق_أساس_بيرسيستينت_ستريمينج_JSON_قائمة": "json_stream.base.PersistentStreamingJSONList",
    "جسون_تدفق_أساس_بيرسيستينت_ستريمينج_JSON_وبجيكت": "json_stream.base.PersistentStreamingJSONObject",
    "جسون_تدفق_أساس_بيرسيستينت_ستريمينج_JSON_وبجيكت_عناصر": "json_stream.base.PersistentStreamingJSONObject.items",
    "جسون_تدفق_أساس_بيرسيستينت_ستريمينج_JSON_وبجيكت_قيم": "json_stream.base.PersistentStreamingJSONObject.values",
    "جسون_تدفق_أساس_بيرسيستينت_ستريمينج_JSON_وبجيكت_مفاتيح": "json_stream.base.PersistentStreamingJSONObject.keys",
    "جسون_تدفق_أساس_ترانسينت_اكسيس_استثناء": "json_stream.base.TransientAccessException",
    "جسون_تدفق_أساس_ترانسينت_ستريمينج_JSON_أساس": "json_stream.base.TransientStreamingJSONBase",
    "جسون_تدفق_أساس_ترانسينت_ستريمينج_JSON_أساس_بيرسيستينت": "json_stream.base.TransientStreamingJSONBase.persistent",
    "جسون_تدفق_أساس_ترانسينت_ستريمينج_JSON_قائمة": "json_stream.base.TransientStreamingJSONList",
    "جسون_تدفق_أساس_ترانسينت_ستريمينج_JSON_وبجيكت": "json_stream.base.TransientStreamingJSONObject",
    "جسون_تدفق_أساس_ترانسينت_ستريمينج_JSON_وبجيكت_عناصر": "json_stream.base.TransientStreamingJSONObject.items",
    "جسون_تدفق_أساس_ترانسينت_ستريمينج_JSON_وبجيكت_قيم": "json_stream.base.TransientStreamingJSONObject.values",
    "جسون_تدفق_أساس_ترانسينت_ستريمينج_JSON_وبجيكت_مفاتيح": "json_stream.base.TransientStreamingJSONObject.keys",
    "جسون_تدفق_أساس_ستريمينج_JSON_أساس": "json_stream.base.StreamingJSONBase",
    "جسون_تدفق_أساس_ستريمينج_JSON_أساس_اقرأ_كل": "json_stream.base.StreamingJSONBase.read_all",
    "جسون_تدفق_أساس_ستريمينج_JSON_أساس_فاكتوري": "json_stream.base.StreamingJSONBase.factory",
    "جسون_تدفق_أساس_ستريمينج_JSON_قائمة": "json_stream.base.StreamingJSONList",
    "جسون_تدفق_أساس_ستريمينج_JSON_وبجيكت": "json_stream.base.StreamingJSONObject",
    "جسون_تدفق_أساس_ستريمينج_JSON_وبجيكت_جلب": "json_stream.base.StreamingJSONObject.get",
    "جسون_تدفق_أساس_ستريمينج_JSON_وبجيكت_عناصر": "json_stream.base.StreamingJSONObject.items",
    "جسون_تدفق_أساس_ستريمينج_JSON_وبجيكت_قيم": "json_stream.base.StreamingJSONObject.values",
    "جسون_تدفق_أساس_ستريمينج_JSON_وبجيكت_مفاتيح": "json_stream.base.StreamingJSONObject.keys",
    "جسون_تدفق_توكينيزير_توكين_نوع": "json_stream.tokenizer.TokenType",
    "جسون_تدفق_توكينيزير_توكينيز": "json_stream.tokenizer.tokenize",
    "جسون_تدفق_توكينيزير_حالة": "json_stream.tokenizer.State",
    "جسون_تدفق_توكينيزير_سبيسيال_حرف": "json_stream.tokenizer.SpecialChar",
    "جسون_تدفق_ريكويستس_حمّل": "json_stream.requests.load",
    "جسون_تدفق_ريكويستس_حمّل_كثير": "json_stream.requests.load_many",
    "جسون_تدفق_ريكويستس_فيسيت": "json_stream.requests.visit",
    "جسون_تدفق_ريكويستس_فيسيت_كثير": "json_stream.requests.visit_many",
    "جسون_تدفق_فرّغ_JSON_تدفق_ينكودير": "json_stream.dump.JSONStreamEncoder",
    "جسون_تدفق_فرّغ_JSON_تدفق_ينكودير_افتراضي": "json_stream.dump.JSONStreamEncoder.default",
    "جسون_تدفق_فرّغ_ثريدينج_ثريد_ساف_JSON_تدفق_ينكودير": "json_stream.dump.threading.ThreadSafeJSONStreamEncoder",
    "جسون_تدفق_فرّغ_ثريدينج_ثريد_ساف_JSON_تدفق_ينكودير_افتراضي": "json_stream.dump.threading.ThreadSafeJSONStreamEncoder.default",
    "جسون_تدفق_فيسيتور_فيسيت": "json_stream.visitor.visit",
    "جسون_تدفق_فيسيتور_فيسيت_كثير": "json_stream.visitor.visit_many",
    "جسون_تدفق_لودير_حمّل": "json_stream.loader.load",
    "جسون_تدفق_لودير_حمّل_كثير": "json_stream.loader.load_many",
    "جسون_تدفق_هتبكس_حمّل": "json_stream.httpx.load",
    "جسون_تدفق_هتبكس_حمّل_كثير": "json_stream.httpx.load_many",
    "جسون_تدفق_هتبكس_فيسيت": "json_stream.httpx.visit",
    "جسون_تدفق_هتبكس_فيسيت_كثير": "json_stream.httpx.visit_many",
    "جسون_تدفق_وتيل_إلى_ستاندارد_أنواع": "json_stream.util.to_standard_types",
    "جسون_تدفق_وتيل_كونتيكست": "json_stream.util.Context",
    "جسون_تدفق_وريتير_ستريمابل": "json_stream.writer.Streamable",
    "جسون_تدفق_وريتير_ستريمابل_قائمة": "json_stream.writer.StreamableList",
    "جسون_تدفق_وريتير_ستريمابل_قائمة_2": "json_stream.writer.streamable_list",
    "جسون_تدفق_وريتير_ستريمابل_قاموس": "json_stream.writer.StreamableDict",
    "جسون_تدفق_وريتير_ستريمابل_قاموس_2": "json_stream.writer.streamable_dict",
    "جسون_تدفق_وريتير_ستريمابل_قاموس_عناصر": "json_stream.writer.StreamableDict.items",
    "جسون_تدفق_يتيراتورس_يتيرابل_تدفق": "json_stream.iterators.IterableStream",
    "جسون_تدفق_يتيراتورس_يتيرابل_تدفق_ريدابل": "json_stream.iterators.IterableStream.readable",
    "جسون_تدفق_يتيراتورس_يتيرابل_تدفق_ريدينتو": "json_stream.iterators.IterableStream.readinto",
    "جسون_تدفق_يتيراتورس_ينسور_ملف": "json_stream.iterators.ensure_file",
}

JSON_STREAM_CONSTS = {
    "جسون_تدفق_أساس_ستريمينج_JSON_أساس_ينكومبليت_ERROR": "json_stream.base.StreamingJSONBase.INCOMPLETE_ERROR",
    "جسون_تدفق_أساس_ستريمينج_JSON_قائمة_ينكومبليت_ERROR": "json_stream.base.StreamingJSONList.INCOMPLETE_ERROR",
    "جسون_تدفق_أساس_ستريمينج_JSON_وبجيكت_ينكومبليت_ERROR": "json_stream.base.StreamingJSONObject.INCOMPLETE_ERROR",
    "جسون_تدفق_أساس_نص": "json_stream.base.STRING",
    "جسون_تدفق_أساس_وبيراتور": "json_stream.base.OPERATOR",
    "جسون_تدفق_توكينيزير_توكين_نوع_NULL": "json_stream.tokenizer.TokenType.NULL",
    "جسون_تدفق_توكينيزير_توكين_نوع_بولين": "json_stream.tokenizer.TokenType.BOOLEAN",
    "جسون_تدفق_توكينيزير_توكين_نوع_رقم": "json_stream.tokenizer.TokenType.NUMBER",
    "جسون_تدفق_توكينيزير_توكين_نوع_نص": "json_stream.tokenizer.TokenType.STRING",
    "جسون_تدفق_توكينيزير_توكين_نوع_وبيراتور": "json_stream.tokenizer.TokenType.OPERATOR",
    "جسون_تدفق_توكينيزير_حالة_FALSE_1": "json_stream.tokenizer.State.FALSE_1",
    "جسون_تدفق_توكينيزير_حالة_FALSE_2": "json_stream.tokenizer.State.FALSE_2",
    "جسون_تدفق_توكينيزير_حالة_FALSE_3": "json_stream.tokenizer.State.FALSE_3",
    "جسون_تدفق_توكينيزير_حالة_FALSE_4": "json_stream.tokenizer.State.FALSE_4",
    "جسون_تدفق_توكينيزير_حالة_INF_1": "json_stream.tokenizer.State.INF_1",
    "جسون_تدفق_توكينيزير_حالة_INF_2": "json_stream.tokenizer.State.INF_2",
    "جسون_تدفق_توكينيزير_حالة_INF_3": "json_stream.tokenizer.State.INF_3",
    "جسون_تدفق_توكينيزير_حالة_INF_4": "json_stream.tokenizer.State.INF_4",
    "جسون_تدفق_توكينيزير_حالة_INF_5": "json_stream.tokenizer.State.INF_5",
    "جسون_تدفق_توكينيزير_حالة_INF_6": "json_stream.tokenizer.State.INF_6",
    "جسون_تدفق_توكينيزير_حالة_INF_7": "json_stream.tokenizer.State.INF_7",
    "جسون_تدفق_توكينيزير_حالة_NAN_1": "json_stream.tokenizer.State.NAN_1",
    "جسون_تدفق_توكينيزير_حالة_NAN_2": "json_stream.tokenizer.State.NAN_2",
    "جسون_تدفق_توكينيزير_حالة_NULL_1": "json_stream.tokenizer.State.NULL_1",
    "جسون_تدفق_توكينيزير_حالة_NULL_2": "json_stream.tokenizer.State.NULL_2",
    "جسون_تدفق_توكينيزير_حالة_NULL_3": "json_stream.tokenizer.State.NULL_3",
    "جسون_تدفق_توكينيزير_حالة_TRUE_1": "json_stream.tokenizer.State.TRUE_1",
    "جسون_تدفق_توكينيزير_حالة_TRUE_2": "json_stream.tokenizer.State.TRUE_2",
    "جسون_تدفق_توكينيزير_حالة_TRUE_3": "json_stream.tokenizer.State.TRUE_3",
    "جسون_تدفق_توكينيزير_حالة_فلوتينج_POINT": "json_stream.tokenizer.State.FLOATING_POINT",
    "جسون_تدفق_توكينيزير_حالة_فلوتينج_POINT_0": "json_stream.tokenizer.State.FLOATING_POINT_0",
    "جسون_تدفق_توكينيزير_حالة_نص": "json_stream.tokenizer.State.STRING",
    "جسون_تدفق_توكينيزير_حالة_نص_END": "json_stream.tokenizer.State.STRING_END",
    "جسون_تدفق_توكينيزير_حالة_نص_يسكاب": "json_stream.tokenizer.State.STRING_ESCAPE",
    "جسون_تدفق_توكينيزير_حالة_ونيكود": "json_stream.tokenizer.State.UNICODE",
    "جسون_تدفق_توكينيزير_حالة_ونيكود_سوروجات": "json_stream.tokenizer.State.UNICODE_SURROGATE",
    "جسون_تدفق_توكينيزير_حالة_ونيكود_سوروجات_START": "json_stream.tokenizer.State.UNICODE_SURROGATE_START",
    "جسون_تدفق_توكينيزير_حالة_ونيكود_سوروجات_نص_يسكاب": "json_stream.tokenizer.State.UNICODE_SURROGATE_STRING_ESCAPE",
    "جسون_تدفق_توكينيزير_حالة_وهيتيسباك": "json_stream.tokenizer.State.WHITESPACE",
    "جسون_تدفق_توكينيزير_حالة_ينتيجير": "json_stream.tokenizer.State.INTEGER",
    "جسون_تدفق_توكينيزير_حالة_ينتيجير_0": "json_stream.tokenizer.State.INTEGER_0",
    "جسون_تدفق_توكينيزير_حالة_ينتيجير_EXP": "json_stream.tokenizer.State.INTEGER_EXP",
    "جسون_تدفق_توكينيزير_حالة_ينتيجير_EXP_0": "json_stream.tokenizer.State.INTEGER_EXP_0",
    "جسون_تدفق_توكينيزير_حالة_ينتيجير_SIGN": "json_stream.tokenizer.State.INTEGER_SIGN",
    "جسون_تدفق_توكينيزير_سبيسيال_حرف_EOF": "json_stream.tokenizer.SpecialChar.EOF",
    "جسون_تدفق_توكينيزير_سوروجات": "json_stream.tokenizer.SURROGATE",
    "جسون_تدفق_ريكويستس_كونتينت_CHUNK_SIZE": "json_stream.requests.CONTENT_CHUNK_SIZE",
    "جسون_تدفق_هتبكس_كونتينت_CHUNK_SIZE": "json_stream.httpx.CONTENT_CHUNK_SIZE",
    "جسون_تدفق_وتيل_كونتيكست_DICT": "json_stream.util.Context.DICT",
    "جسون_تدفق_وتيل_كونتيكست_LIST": "json_stream.util.Context.LIST",
}

IMPORT_MODULES = ['json_stream', 'json_stream.base', 'json_stream.dump', 'json_stream.dump.threading', 'json_stream.httpx', 'json_stream.iterators', 'json_stream.loader', 'json_stream.requests', 'json_stream.tokenizer', 'json_stream.util', 'json_stream.visitor', 'json_stream.writer']
IMPORT_CHECK = r"(?<![\w.])(?:json_stream)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JSON_STREAM_HELP = [
    "# json_stream - مكتبة json_stream للغة APL",
]

_JSON_STREAM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _json_stream_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JSON_STREAM_CONSTS:
        return JSON_STREAM_CONSTS[word]
    if word in JSON_STREAM_FUNCS:
        return JSON_STREAM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JSON_STREAM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JSON_STREAM_TOKEN.sub(_json_stream_replace, text)
