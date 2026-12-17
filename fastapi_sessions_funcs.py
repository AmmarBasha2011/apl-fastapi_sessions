"""مولّد تلقائياً — مكتبة fastapi_sessions لـ APL.

مكتبة fastapi_sessions للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fastapi_sessions، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FASTAPI_SESSIONS_FUNCS = {
    "فاستابي_سيسيونس_باكيندس_سيسيون_باكيند_باكيند_خطأ": "fastapi_sessions.backends.session_backend.BackendError",
    "فاستابي_سيسيونس_باكيندس_سيسيون_باكيند_سيسيون_باكيند": "fastapi_sessions.backends.session_backend.SessionBackend",
    "فاستابي_سيسيونس_باكيندس_سيسيون_باكيند_سيسيون_باكيند_إنشاء": "fastapi_sessions.backends.session_backend.SessionBackend.create",
    "فاستابي_سيسيونس_باكيندس_سيسيون_باكيند_سيسيون_باكيند_احذف": "fastapi_sessions.backends.session_backend.SessionBackend.delete",
    "فاستابي_سيسيونس_باكيندس_سيسيون_باكيند_سيسيون_باكيند_اقرأ": "fastapi_sessions.backends.session_backend.SessionBackend.read",
    "فاستابي_سيسيونس_باكيندس_سيسيون_باكيند_سيسيون_باكيند_حدّث": "fastapi_sessions.backends.session_backend.SessionBackend.update",
    "فاستابي_سيسيونس_باكيندس_يمبليمينتاتيونس_ين_ميموري_باكيند_ين_ميموري_باكيند": "fastapi_sessions.backends.implementations.in_memory_backend.InMemoryBackend",
    "فاستابي_سيسيونس_باكيندس_يمبليمينتاتيونس_ين_ميموري_باكيند_ين_ميموري_باكيند_إنشاء": "fastapi_sessions.backends.implementations.in_memory_backend.InMemoryBackend.create",
    "فاستابي_سيسيونس_باكيندس_يمبليمينتاتيونس_ين_ميموري_باكيند_ين_ميموري_باكيند_احذف": "fastapi_sessions.backends.implementations.in_memory_backend.InMemoryBackend.delete",
    "فاستابي_سيسيونس_باكيندس_يمبليمينتاتيونس_ين_ميموري_باكيند_ين_ميموري_باكيند_اقرأ": "fastapi_sessions.backends.implementations.in_memory_backend.InMemoryBackend.read",
    "فاستابي_سيسيونس_باكيندس_يمبليمينتاتيونس_ين_ميموري_باكيند_ين_ميموري_باكيند_حدّث": "fastapi_sessions.backends.implementations.in_memory_backend.InMemoryBackend.update",
    "فاستابي_سيسيونس_سيسيون_فيريفير_سيسيون_فيريفير": "fastapi_sessions.session_verifier.SessionVerifier",
    "فاستابي_سيسيونس_سيسيون_فيريفير_سيسيون_فيريفير_فيريفي_سيسيون": "fastapi_sessions.session_verifier.SessionVerifier.verify_session",
    "فاستابي_سيسيونس_فرونتيندس_سيسيون_فرونتيند_سيسيون_فرونتيند": "fastapi_sessions.frontends.session_frontend.SessionFrontend",
    "فاستابي_سيسيونس_فرونتيندس_سيسيون_فرونتيند_سيسيون_فرونتيند_اتاتش_إلى_ريسبونس": "fastapi_sessions.frontends.session_frontend.SessionFrontend.attach_to_response",
    "فاستابي_سيسيونس_فرونتيندس_سيسيون_فرونتيند_سيسيون_فرونتيند_اتاتش_يد_حالة": "fastapi_sessions.frontends.session_frontend.SessionFrontend.attach_id_state",
    "فاستابي_سيسيونس_فرونتيندس_سيسيون_فرونتيند_سيسيون_فرونتيند_احذف_فروم_ريسبونس": "fastapi_sessions.frontends.session_frontend.SessionFrontend.delete_from_response",
    "فاستابي_سيسيونس_فرونتيندس_سيسيون_فرونتيند_فرونتيند_خطأ": "fastapi_sessions.frontends.session_frontend.FrontendError",
    "فاستابي_سيسيونس_فرونتيندس_يمبليمينتاتيونس_كوكي_سام_سيت_ينوم": "fastapi_sessions.frontends.implementations.cookie.SameSiteEnum",
    "فاستابي_سيسيونس_فرونتيندس_يمبليمينتاتيونس_كوكي_سيسيون_كوكي": "fastapi_sessions.frontends.implementations.cookie.SessionCookie",
    "فاستابي_سيسيونس_فرونتيندس_يمبليمينتاتيونس_كوكي_سيسيون_كوكي_اتاتش_إلى_ريسبونس": "fastapi_sessions.frontends.implementations.cookie.SessionCookie.attach_to_response",
    "فاستابي_سيسيونس_فرونتيندس_يمبليمينتاتيونس_كوكي_سيسيون_كوكي_احذف_فروم_ريسبونس": "fastapi_sessions.frontends.implementations.cookie.SessionCookie.delete_from_response",
    "فاستابي_سيسيونس_فرونتيندس_يمبليمينتاتيونس_كوكي_كوكي_باراميتيرس": "fastapi_sessions.frontends.implementations.cookie.CookieParameters",
}

FASTAPI_SESSIONS_CONSTS = {
}

IMPORT_MODULES = ['fastapi_sessions', 'fastapi_sessions.backends.implementations.in_memory_backend', 'fastapi_sessions.backends.session_backend', 'fastapi_sessions.frontends.implementations.cookie', 'fastapi_sessions.frontends.session_frontend', 'fastapi_sessions.session_verifier']
IMPORT_CHECK = r"(?<![\w.])(?:fastapi_sessions)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FASTAPI_SESSIONS_HELP = [
    "# fastapi_sessions - مكتبة fastapi_sessions للغة APL",
]

_FASTAPI_SESSIONS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fastapi_sessions_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FASTAPI_SESSIONS_CONSTS:
        return FASTAPI_SESSIONS_CONSTS[word]
    if word in FASTAPI_SESSIONS_FUNCS:
        return FASTAPI_SESSIONS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FASTAPI_SESSIONS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FASTAPI_SESSIONS_TOKEN.sub(_fastapi_sessions_replace, text)
