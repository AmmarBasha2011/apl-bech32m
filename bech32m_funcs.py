"""مولّد تلقائياً — مكتبة bech32m لـ APL.

مكتبة bech32m للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bech32m، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BECH32M_FUNCS = {
    "بيتش_32_م_كوديكس_بيتش_32_إنشاء_تشيكسوم": "bech32m.codecs.bech32_create_checksum",
    "بيتش_32_م_كوديكس_بيتش_32_بوليمود": "bech32m.codecs.bech32_polymod",
    "بيتش_32_م_كوديكس_بيتش_32_ديكود": "bech32m.codecs.bech32_decode",
    "بيتش_32_م_كوديكس_بيتش_32_فيريفي_تشيكسوم": "bech32m.codecs.bech32_verify_checksum",
    "بيتش_32_م_كوديكس_بيتش_32_هرب_يكسباند": "bech32m.codecs.bech32_hrp_expand",
    "بيتش_32_م_كوديكس_بيتش_32_ينكود": "bech32m.codecs.bech32_encode",
    "بيتش_32_م_كوديكس_ديكود": "bech32m.codecs.decode",
    "بيتش_32_م_كوديكس_ديكود_خطأ": "bech32m.codecs.DecodeError",
    "بيتش_32_م_كوديكس_ديكوديد_ادريس": "bech32m.codecs.DecodedAddress",
    "بيتش_32_م_كوديكس_كونفيرتبيتس": "bech32m.codecs.convertbits",
    "بيتش_32_م_كوديكس_هرب_دويس_نوت_طابق": "bech32m.codecs.HrpDoesNotMatch",
    "بيتش_32_م_كوديكس_ينكود": "bech32m.codecs.encode",
    "بيتش_32_م_كوديكس_ينكودينج": "bech32m.codecs.Encoding",
}

BECH32M_CONSTS = {
    "بيتش_32_م_كوديكس_بيتش32م_CONST": "bech32m.codecs.BECH32M_CONST",
    "بيتش_32_م_كوديكس_تشارسيت": "bech32m.codecs.CHARSET",
}

IMPORT_MODULES = ['bech32m', 'bech32m.codecs']
IMPORT_CHECK = r"(?<![\w.])(?:bech32m)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BECH32M_HELP = [
    "# bech32m - مكتبة bech32m للغة APL",
]

_BECH32M_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bech32m_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BECH32M_CONSTS:
        return BECH32M_CONSTS[word]
    if word in BECH32M_FUNCS:
        return BECH32M_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BECH32M_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BECH32M_TOKEN.sub(_bech32m_replace, text)
