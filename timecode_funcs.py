"""مولّد تلقائياً — مكتبة timecode لـ APL.

مكتبة timecode للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية timecode، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TIMECODE_FUNCS = {
    "تيميكود_تيميكود_تيميكود": "timecode.timecode.Timecode",
    "تيميكود_تيميكود_تيميكود_أضف_فراميس": "timecode.timecode.Timecode.add_frames",
    "تيميكود_تيميكود_تيميكود_إلى_ريلتيم": "timecode.timecode.Timecode.to_realtime",
    "تيميكود_تيميكود_تيميكود_إلى_سيستيمتيم": "timecode.timecode.Timecode.to_systemtime",
    "تيميكود_تيميكود_تيميكود_التالي": "timecode.timecode.Timecode.next",
    "تيميكود_تيميكود_تيميكود_بارس_تيميكود": "timecode.timecode.Timecode.parse_timecode",
    "تيميكود_تيميكود_تيميكود_باك": "timecode.timecode.Timecode.back",
    "تيميكود_تيميكود_تيميكود_تك_إلى_فراميس": "timecode.timecode.Timecode.tc_to_frames",
    "تيميكود_تيميكود_تيميكود_تك_إلى_نص": "timecode.timecode.Timecode.tc_to_string",
    "تيميكود_تيميكود_تيميكود_خطأ": "timecode.timecode.TimecodeError",
    "تيميكود_تيميكود_تيميكود_ديف_فراميس": "timecode.timecode.Timecode.div_frames",
    "تيميكود_تيميكود_تيميكود_سوب_فراميس": "timecode.timecode.Timecode.sub_frames",
    "تيميكود_تيميكود_تيميكود_ضبط_تيميكود": "timecode.timecode.Timecode.set_timecode",
    "تيميكود_تيميكود_تيميكود_ضبط_كسري": "timecode.timecode.Timecode.set_fractional",
    "تيميكود_تيميكود_تيميكود_عشري_إلى_تك": "timecode.timecode.Timecode.float_to_tc",
    "تيميكود_تيميكود_تيميكود_فراميس_إلى_تك": "timecode.timecode.Timecode.frames_to_tc",
    "تيميكود_تيميكود_تيميكود_مولت_فراميس": "timecode.timecode.Timecode.mult_frames",
}

TIMECODE_CONSTS = {
    "تيميكود_تيميكود_TYPE_تشيكينج": "timecode.timecode.TYPE_CHECKING",
}

IMPORT_MODULES = ['timecode', 'timecode.timecode']
IMPORT_CHECK = r"(?<![\w.])(?:timecode)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TIMECODE_HELP = [
    "# timecode - مكتبة timecode للغة APL",
]

_TIMECODE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _timecode_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TIMECODE_CONSTS:
        return TIMECODE_CONSTS[word]
    if word in TIMECODE_FUNCS:
        return TIMECODE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TIMECODE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TIMECODE_TOKEN.sub(_timecode_replace, text)
