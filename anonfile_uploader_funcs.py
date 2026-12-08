"""مولّد تلقائياً — مكتبة anonfile_uploader لـ APL.

مكتبة anonfile للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية anonfile، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ANONFILE_UPLOADER_FUNCS = {
    "انونفيل_انونفيل_انونفيل": "anonfile.anonfile.Anonfile",
    "انونفيل_انونفيل_انونفيل_احذف_ملف": "anonfile.anonfile.Anonfile.delete_file",
    "انونفيل_انونفيل_انونفيل_لوجين": "anonfile.anonfile.Anonfile.login",
    "انونفيل_انونفيل_انونفيل_وبلود_ملف": "anonfile.anonfile.Anonfile.upload_file",
    "انونفيل_انونفيل_انونفيل_يكستراكت_ملف_يد": "anonfile.anonfile.Anonfile.extract_file_id",
    "انونفيل_وتيلس_احذف_ملف": "anonfile.utils.delete_file",
    "انونفيل_وتيلس_لوجين_انونفيل": "anonfile.utils.login_anonfile",
    "انونفيل_وتيلس_وبلود_ملف": "anonfile.utils.upload_file",
    "انونفيل_يكسيبتيونس_انونفيل_خطأ": "anonfile.exceptions.AnonfileError",
    "انونفيل_يكسيبتيونس_جسون_ديكود_خطأ": "anonfile.exceptions.JsonDecodeError",
    "انونفيل_يكسيبتيونس_كونيكتيون_خطأ": "anonfile.exceptions.ConnectionError",
    "انونفيل_يكسيبتيونس_ملف_نوت_فاوند_خطأ": "anonfile.exceptions.FileNotFoundError",
    "انونفيل_يكسيبتيونس_مهلة_خطأ": "anonfile.exceptions.TimeoutError",
}

ANONFILE_UPLOADER_CONSTS = {
}

IMPORT_MODULES = ['anonfile', 'anonfile.anonfile', 'anonfile.exceptions', 'anonfile.utils']
IMPORT_CHECK = r"(?<![\w.])(?:anonfile)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ANONFILE_UPLOADER_HELP = [
    "# anonfile_uploader - مكتبة anonfile للغة APL",
]

_ANONFILE_UPLOADER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _anonfile_uploader_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ANONFILE_UPLOADER_CONSTS:
        return ANONFILE_UPLOADER_CONSTS[word]
    if word in ANONFILE_UPLOADER_FUNCS:
        return ANONFILE_UPLOADER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ANONFILE_UPLOADER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ANONFILE_UPLOADER_TOKEN.sub(_anonfile_uploader_replace, text)
