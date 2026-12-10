"""مولّد تلقائياً — مكتبة mmh3 لـ APL.

مكتبة mmh3 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mmh3، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MMH3_FUNCS = {
    "مه_3_مه_3_32": "mmh3.mmh3_32",
    "مه_3_مه_3_32_انسخ": "mmh3.mmh3_32.copy",
    "مه_3_مه_3_32_حدّث": "mmh3.mmh3_32.update",
    "مه_3_مه_3_32_ديجيست": "mmh3.mmh3_32.digest",
    "مه_3_مه_3_32_ديجيست_2": "mmh3.mmh3_32_digest",
    "مه_3_مه_3_32_سينتديجيست": "mmh3.mmh3_32.sintdigest",
    "مه_3_مه_3_32_سينتديجيست_2": "mmh3.mmh3_32_sintdigest",
    "مه_3_مه_3_32_وينتديجيست": "mmh3.mmh3_32.uintdigest",
    "مه_3_مه_3_32_وينتديجيست_2": "mmh3.mmh3_32_uintdigest",
    "مه_3_مه_3_كس_64_128": "mmh3.mmh3_x64_128",
    "مه_3_مه_3_كس_64_128_انسخ": "mmh3.mmh3_x64_128.copy",
    "مه_3_مه_3_كس_64_128_حدّث": "mmh3.mmh3_x64_128.update",
    "مه_3_مه_3_كس_64_128_ديجيست": "mmh3.mmh3_x64_128.digest",
    "مه_3_مه_3_كس_64_128_ديجيست_2": "mmh3.mmh3_x64_128_digest",
    "مه_3_مه_3_كس_64_128_ستوبليديجيست": "mmh3.mmh3_x64_128.stupledigest",
    "مه_3_مه_3_كس_64_128_ستوبليديجيست_2": "mmh3.mmh3_x64_128_stupledigest",
    "مه_3_مه_3_كس_64_128_سينتديجيست": "mmh3.mmh3_x64_128.sintdigest",
    "مه_3_مه_3_كس_64_128_سينتديجيست_2": "mmh3.mmh3_x64_128_sintdigest",
    "مه_3_مه_3_كس_64_128_وتوبليديجيست": "mmh3.mmh3_x64_128.utupledigest",
    "مه_3_مه_3_كس_64_128_وتوبليديجيست_2": "mmh3.mmh3_x64_128_utupledigest",
    "مه_3_مه_3_كس_64_128_وينتديجيست": "mmh3.mmh3_x64_128.uintdigest",
    "مه_3_مه_3_كس_64_128_وينتديجيست_2": "mmh3.mmh3_x64_128_uintdigest",
    "مه_3_مه_3_كس_86_128": "mmh3.mmh3_x86_128",
    "مه_3_مه_3_كس_86_128_انسخ": "mmh3.mmh3_x86_128.copy",
    "مه_3_مه_3_كس_86_128_حدّث": "mmh3.mmh3_x86_128.update",
    "مه_3_مه_3_كس_86_128_ديجيست": "mmh3.mmh3_x86_128.digest",
    "مه_3_مه_3_كس_86_128_ديجيست_2": "mmh3.mmh3_x86_128_digest",
    "مه_3_مه_3_كس_86_128_ستوبليديجيست": "mmh3.mmh3_x86_128.stupledigest",
    "مه_3_مه_3_كس_86_128_ستوبليديجيست_2": "mmh3.mmh3_x86_128_stupledigest",
    "مه_3_مه_3_كس_86_128_سينتديجيست": "mmh3.mmh3_x86_128.sintdigest",
    "مه_3_مه_3_كس_86_128_سينتديجيست_2": "mmh3.mmh3_x86_128_sintdigest",
    "مه_3_مه_3_كس_86_128_وتوبليديجيست": "mmh3.mmh3_x86_128.utupledigest",
    "مه_3_مه_3_كس_86_128_وتوبليديجيست_2": "mmh3.mmh3_x86_128_utupledigest",
    "مه_3_مه_3_كس_86_128_وينتديجيست": "mmh3.mmh3_x86_128.uintdigest",
    "مه_3_مه_3_كس_86_128_وينتديجيست_2": "mmh3.mmh3_x86_128_uintdigest",
    "مه_3_هاش": "mmh3.hash",
    "مه_3_هاش_128": "mmh3.hash128",
    "مه_3_هاش_64": "mmh3.hash64",
    "مه_3_هاش_بايتات": "mmh3.hash_bytes",
    "مه_3_هاش_فروم_بوفير": "mmh3.hash_from_buffer",
}

MMH3_CONSTS = {
}

IMPORT_MODULES = ['mmh3']
IMPORT_CHECK = r"(?<![\w.])(?:mmh3)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MMH3_HELP = [
    "# mmh3 - مكتبة mmh3 للغة APL",
]

_MMH3_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mmh3_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MMH3_CONSTS:
        return MMH3_CONSTS[word]
    if word in MMH3_FUNCS:
        return MMH3_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MMH3_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MMH3_TOKEN.sub(_mmh3_replace, text)
