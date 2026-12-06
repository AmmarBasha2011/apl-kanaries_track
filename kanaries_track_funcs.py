"""مولّد تلقائياً — مكتبة kanaries_track لـ APL.

مكتبة kanaries_track للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية kanaries_track، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

KANARIES_TRACK_FUNCS = {
    "كاناريس_تراك_تراك": "kanaries_track.track",
    "كاناريس_تراك_ريكويست_ريكويست_كلينت": "kanaries_track.request.RequestClient",
    "كاناريس_تراك_ريكويست_ريكويست_كلينت_تراك": "kanaries_track.request.RequestClient.track",
    "كاناريس_تراك_كلينت_كلينت": "kanaries_track.client.Client",
    "كاناريس_تراك_كلينت_كلينت_تراك": "kanaries_track.client.Client.track",
}

KANARIES_TRACK_CONSTS = {
}

IMPORT_MODULES = ['kanaries_track', 'kanaries_track.client', 'kanaries_track.config', 'kanaries_track.request']
IMPORT_CHECK = r"(?<![\w.])(?:kanaries_track)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

KANARIES_TRACK_HELP = [
    "# kanaries_track - مكتبة kanaries_track للغة APL",
]

_KANARIES_TRACK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _kanaries_track_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in KANARIES_TRACK_CONSTS:
        return KANARIES_TRACK_CONSTS[word]
    if word in KANARIES_TRACK_FUNCS:
        return KANARIES_TRACK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def KANARIES_TRACK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _KANARIES_TRACK_TOKEN.sub(_kanaries_track_replace, text)
