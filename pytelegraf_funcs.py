"""مولّد تلقائياً — مكتبة pytelegraf لـ APL.

مكتبة telegraf للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية telegraf، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTELEGRAF_FUNCS = {
    "تيليجراف_بروتوكول_سطر": "telegraf.protocol.Line",
    "تيليجراف_بروتوكول_سطر_إلى_سطر_بروتوكول": "telegraf.protocol.Line.to_line_protocol",
    "تيليجراف_بروتوكول_سطر_جلب_اوتبوت_تاجس": "telegraf.protocol.Line.get_output_tags",
    "تيليجراف_بروتوكول_سطر_جلب_اوتبوت_تيميستامب": "telegraf.protocol.Line.get_output_timestamp",
    "تيليجراف_بروتوكول_سطر_جلب_اوتبوت_قيم": "telegraf.protocol.Line.get_output_values",
    "تيليجراف_بروتوكول_سطر_جلب_اوتبوت_ميسوريمينت": "telegraf.protocol.Line.get_output_measurement",
    "تيليجراف_كلينت_تيليجراف_كلينت": "telegraf.client.TelegrafClient",
    "تيليجراف_كلينت_تيليجراف_كلينت_سيند": "telegraf.client.TelegrafClient.send",
    "تيليجراف_كلينت_كلينت_أساس": "telegraf.client.ClientBase",
    "تيليجراف_كلينت_كلينت_أساس_سيند": "telegraf.client.ClientBase.send",
    "تيليجراف_كلينت_كلينت_أساس_متري": "telegraf.client.ClientBase.metric",
    "تيليجراف_كلينت_هتب_كلينت": "telegraf.client.HttpClient",
    "تيليجراف_كلينت_هتب_كلينت_سيند": "telegraf.client.HttpClient.send",
    "تيليجراف_وتيلس_فورمات_قيمة": "telegraf.utils.format_value",
    "تيليجراف_وتيلس_فورمات_نص": "telegraf.utils.format_string",
}

PYTELEGRAF_CONSTS = {
    "تيليجراف_ديفاولتس_HOST": "telegraf.defaults.HOST",
    "تيليجراف_ديفاولتس_PORT": "telegraf.defaults.PORT",
}

IMPORT_MODULES = ['telegraf', 'telegraf.client', 'telegraf.defaults', 'telegraf.protocol', 'telegraf.utils']
IMPORT_CHECK = r"(?<![\w.])(?:telegraf)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTELEGRAF_HELP = [
    "# pytelegraf - مكتبة telegraf للغة APL",
]

_PYTELEGRAF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytelegraf_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTELEGRAF_CONSTS:
        return PYTELEGRAF_CONSTS[word]
    if word in PYTELEGRAF_FUNCS:
        return PYTELEGRAF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTELEGRAF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTELEGRAF_TOKEN.sub(_pytelegraf_replace, text)
