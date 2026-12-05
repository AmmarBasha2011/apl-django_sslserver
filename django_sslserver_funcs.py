"""مولّد تلقائياً — مكتبة django_sslserver لـ APL.

مكتبة sslserver للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sslserver، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_SSLSERVER_FUNCS = {
    "سلسيرفير_ماناجيمينت_كوماندس_رونسلسيرفير_WSGI_ريكويست_هاندلير": "sslserver.management.commands.runsslserver.WSGIRequestHandler",
    "سلسيرفير_ماناجيمينت_كوماندس_رونسلسيرفير_WSGI_ريكويست_هاندلير_جلب_ينفيرون": "sslserver.management.commands.runsslserver.WSGIRequestHandler.get_environ",
    "سلسيرفير_ماناجيمينت_كوماندس_رونسلسيرفير_افتراضي_سل_فيليس_دير": "sslserver.management.commands.runsslserver.default_ssl_files_dir",
    "سلسيرفير_ماناجيمينت_كوماندس_رونسلسيرفير_سيكور_HTTP_سيرفير": "sslserver.management.commands.runsslserver.SecureHTTPServer",
    "سلسيرفير_ماناجيمينت_كوماندس_رونسلسيرفير_كوماند": "sslserver.management.commands.runsslserver.Command",
    "سلسيرفير_ماناجيمينت_كوماندس_رونسلسيرفير_كوماند_أضف_ارجومينتس": "sslserver.management.commands.runsslserver.Command.add_arguments",
    "سلسيرفير_ماناجيمينت_كوماندس_رونسلسيرفير_كوماند_تشيك_سيرتس": "sslserver.management.commands.runsslserver.Command.check_certs",
    "سلسيرفير_ماناجيمينت_كوماندس_رونسلسيرفير_كوماند_جلب_هاندلير": "sslserver.management.commands.runsslserver.Command.get_handler",
    "سلسيرفير_ماناجيمينت_كوماندس_رونسلسيرفير_كوماند_شاولد_وس_ستاتيك_هاندلير": "sslserver.management.commands.runsslserver.Command.should_use_static_handler",
    "سلسيرفير_ماناجيمينت_كوماندس_رونسلسيرفير_كوماند_ينير_شغّل": "sslserver.management.commands.runsslserver.Command.inner_run",
}

DJANGO_SSLSERVER_CONSTS = {
}

IMPORT_MODULES = ['sslserver', 'sslserver.management.commands.runsslserver']
IMPORT_CHECK = r"(?<![\w.])(?:sslserver)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_SSLSERVER_HELP = [
    "# django_sslserver - مكتبة sslserver للغة APL",
]

_DJANGO_SSLSERVER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_sslserver_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_SSLSERVER_CONSTS:
        return DJANGO_SSLSERVER_CONSTS[word]
    if word in DJANGO_SSLSERVER_FUNCS:
        return DJANGO_SSLSERVER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_SSLSERVER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_SSLSERVER_TOKEN.sub(_django_sslserver_replace, text)
