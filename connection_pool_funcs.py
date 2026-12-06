"""مولّد تلقائياً — مكتبة connection_pool لـ APL.

مكتبة connection_pool للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية connection_pool، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CONNECTION_POOL_FUNCS = {
    "كونيكتيون_بول_تو_كثير_كونيكتيونس": "connection_pool.TooManyConnections",
    "كونيكتيون_بول_غلاف_كونيكتيون": "connection_pool.WrapperConnection",
    "كونيكتيون_بول_غلاف_كونيكتيون_ريسيت": "connection_pool.WrapperConnection.reset",
    "كونيكتيون_بول_غلاف_كونيكتيون_وسينج": "connection_pool.WrapperConnection.using",
    "كونيكتيون_بول_كونيكتيون_بول": "connection_pool.ConnectionPool",
    "كونيكتيون_بول_كونيكتيون_بول_ريليس": "connection_pool.ConnectionPool.release",
    "كونيكتيون_بول_كونيكتيون_بول_عنصر": "connection_pool.ConnectionPool.item",
    "كونيكتيون_بول_مدة_حياة_يكسيديد": "connection_pool.TtlExceeded",
    "كونيكتيون_بول_منتهي": "connection_pool.Expired",
    "كونيكتيون_بول_وساج_يكسيديد": "connection_pool.UsageExceeded",
    "كونيكتيون_بول_يدل_يكسيديد": "connection_pool.IdleExceeded",
}

CONNECTION_POOL_CONSTS = {
}

IMPORT_MODULES = ['connection_pool']
IMPORT_CHECK = r"(?<![\w.])(?:connection_pool)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CONNECTION_POOL_HELP = [
    "# connection_pool - مكتبة connection_pool للغة APL",
]

_CONNECTION_POOL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _connection_pool_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CONNECTION_POOL_CONSTS:
        return CONNECTION_POOL_CONSTS[word]
    if word in CONNECTION_POOL_FUNCS:
        return CONNECTION_POOL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CONNECTION_POOL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CONNECTION_POOL_TOKEN.sub(_connection_pool_replace, text)
