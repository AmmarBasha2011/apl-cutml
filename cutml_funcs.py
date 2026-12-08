"""مولّد تلقائياً — مكتبة cutml لـ APL.

مكتبة cutml للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cutml، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CUTML_FUNCS = {
    "كوتمل_اوتو_ML": "cutml.AutoML",
    "كوتمل_كلي_شو_اسي_لوجو": "cutml.cli.show_ascii_logo",
    "كوتمل_كلي_شو_ديفيلوبمينت_ميساج": "cutml.cli.show_development_message",
    "كوتمل_كلي_شو_مل_بيبيلين_انيماتيون": "cutml.cli.show_ml_pipeline_animation",
    "كوتمل_موديل_كومباراتور": "cutml.ModelComparator",
    "كوتمل_يكسبلينابيليتي_ينجين": "cutml.ExplainabilityEngine",
}

CUTML_CONSTS = {
}

IMPORT_MODULES = ['cutml', 'cutml.cli']
IMPORT_CHECK = r"(?<![\w.])(?:cutml)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CUTML_HELP = [
    "# cutml - مكتبة cutml للغة APL",
]

_CUTML_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cutml_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CUTML_CONSTS:
        return CUTML_CONSTS[word]
    if word in CUTML_FUNCS:
        return CUTML_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CUTML_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CUTML_TOKEN.sub(_cutml_replace, text)
