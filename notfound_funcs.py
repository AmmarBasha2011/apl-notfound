"""مولّد تلقائياً — مكتبة notfound لـ APL.

مكتبة notfound للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية notfound، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NOTFOUND_FUNCS = {
    "مكتبة_وتيلس_ريبلاك_وريس": "notfound.utils.replace_uris",
    "مكتبة_يكستينسيون_أساس_URI_خطأ": "notfound.extension.BaseURIError",
    "مكتبة_يكستينسيون_دوكتري_ريسولفيد": "notfound.extension.doctree_resolved",
    "مكتبة_يكستينسيون_سيتوب": "notfound.extension.setup",
    "مكتبة_يكستينسيون_فاليدات_كونفيجس": "notfound.extension.validate_configs",
    "مكتبة_يكستينسيون_فيناليز_ميديا": "notfound.extension.finalize_media",
    "مكتبة_يكستينسيون_هتمل_كوليكت_باجيس": "notfound.extension.html_collect_pages",
    "مكتبة_يكستينسيون_ورفان_ميتاداتا_كوليكتور": "notfound.extension.OrphanMetadataCollector",
    "مكتبة_يكستينسيون_ورفان_ميتاداتا_كوليكتور_امسح_دوك": "notfound.extension.OrphanMetadataCollector.clear_doc",
    "مكتبة_يكستينسيون_ورفان_ميتاداتا_كوليكتور_بروسيس_دوك": "notfound.extension.OrphanMetadataCollector.process_doc",
    "مكتبة_يكستينسيون_ورفان_ميتاداتا_كوليكتور_ميرج_وثير": "notfound.extension.OrphanMetadataCollector.merge_other",
}

NOTFOUND_CONSTS = {
}

IMPORT_MODULES = ['notfound', 'notfound.extension', 'notfound.utils']
IMPORT_CHECK = r"(?<![\w.])(?:notfound)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NOTFOUND_HELP = [
    "# notfound - مكتبة notfound للغة APL",
]

_NOTFOUND_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _notfound_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NOTFOUND_CONSTS:
        return NOTFOUND_CONSTS[word]
    if word in NOTFOUND_FUNCS:
        return NOTFOUND_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NOTFOUND_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NOTFOUND_TOKEN.sub(_notfound_replace, text)
