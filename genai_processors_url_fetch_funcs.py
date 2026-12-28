"""مولّد تلقائياً — مكتبة genai_processors_url_fetch لـ APL.

مكتبة genai_processors_url_fetch للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية genai_processors_url_fetch، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GENAI_PROCESSORS_URL_FETCH_FUNCS = {
    "مكتبة_ورل_فيتش_فيتش_إعداد": "genai_processors_url_fetch.url_fetch.FetchConfig",
    "مكتبة_ورل_فيتش_فيتش_نتيجة": "genai_processors_url_fetch.url_fetch.FetchResult",
    "مكتبة_ورل_فيتش_كونتينت_بروسيسور": "genai_processors_url_fetch.url_fetch.ContentProcessor",
    "مكتبة_ورل_فيتش_ورل_فيتش_بروسيسور": "genai_processors_url_fetch.url_fetch.UrlFetchProcessor",
    "مكتبة_ورل_فيتش_ورل_فيتش_بروسيسور_استدعاء": "genai_processors_url_fetch.url_fetch.UrlFetchProcessor.call",
    "مكتبة_ورل_فيتش_ورل_فيتش_بروسيسور_طابق": "genai_processors_url_fetch.url_fetch.UrlFetchProcessor.match",
}

GENAI_PROCESSORS_URL_FETCH_CONSTS = {
    "مكتبة_ورل_فيتش_HAS_ماركيتدون": "genai_processors_url_fetch.url_fetch.HAS_MARKITDOWN",
}

IMPORT_MODULES = ['genai_processors_url_fetch', 'genai_processors_url_fetch.url_fetch']
IMPORT_CHECK = r"(?<![\w.])(?:genai_processors_url_fetch)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GENAI_PROCESSORS_URL_FETCH_HELP = [
    "# genai_processors_url_fetch - مكتبة genai_processors_url_fetch للغة APL",
]

_GENAI_PROCESSORS_URL_FETCH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _genai_processors_url_fetch_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GENAI_PROCESSORS_URL_FETCH_CONSTS:
        return GENAI_PROCESSORS_URL_FETCH_CONSTS[word]
    if word in GENAI_PROCESSORS_URL_FETCH_FUNCS:
        return GENAI_PROCESSORS_URL_FETCH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GENAI_PROCESSORS_URL_FETCH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GENAI_PROCESSORS_URL_FETCH_TOKEN.sub(_genai_processors_url_fetch_replace, text)
