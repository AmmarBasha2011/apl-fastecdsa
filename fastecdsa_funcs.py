"""مولّد تلقائياً — مكتبة fastecdsa لـ APL.

مكتبة fastecdsa للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fastecdsa، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FASTECDSA_FUNCS = {
    "فاستيكدسا_بينتشمارك_سيجن_اند_فيريفي": "fastecdsa.benchmark.sign_and_verify",
    "فاستيكدسا_بينتشمارك_سيجن_اند_فيريفي_يد_25519": "fastecdsa.benchmark.sign_and_verify_ed25519",
    "فاستيكدسا_بينتشمارك_سيجن_اند_فيريفي_يد_448": "fastecdsa.benchmark.sign_and_verify_ed448",
    "فاستيكدسا_بينتشمارك_شغّل": "fastecdsa.benchmark.run",
    "فاستيكدسا_روست_يد_25519_فاست_فيريفي": "fastecdsa.rust.ed25519_fast_verify",
    "فاستيكدسا_روست_يد_448_فاست_فيريفي": "fastecdsa.rust.ed448_fast_verify",
    "فاستيكدسا_كورف_جلب_كورف_حسب_ويد": "fastecdsa.curve.get_curve_by_oid",
    "فاستيكدسا_مفاتيح_جلب_بوبليك_مفاتيح_فروم_سيج": "fastecdsa.keys.get_public_keys_from_sig",
    "فاستيكدسا_مفاتيح_جلب_بوبليك_مفتاح": "fastecdsa.keys.get_public_key",
    "فاستيكدسا_مفاتيح_جين_بريفات_مفتاح": "fastecdsa.keys.gen_private_key",
    "فاستيكدسا_مفاتيح_جين_كيبير": "fastecdsa.keys.gen_keypair",
    "فاستيكدسا_مفاتيح_جين_يد_25519_كيبير": "fastecdsa.keys.gen_ed25519_keypair",
    "فاستيكدسا_مفاتيح_جين_يد_448_كيبير": "fastecdsa.keys.gen_ed448_keypair",
    "فاستيكدسا_مفاتيح_يكسبورت_بريفات_مفتاح": "fastecdsa.keys.export_private_key",
    "فاستيكدسا_مفاتيح_يكسبورت_بوبليك_مفتاح": "fastecdsa.keys.export_public_key",
    "فاستيكدسا_مفاتيح_يمبورت_بريفات_مفتاح": "fastecdsa.keys.import_private_key",
    "فاستيكدسا_مفاتيح_يمبورت_بوبليك_مفتاح": "fastecdsa.keys.import_public_key",
    "فاستيكدسا_وتيل_رفك6979": "fastecdsa.util.RFC6979",
    "فاستيكدسا_وتيل_رفك6979_جين_نونك": "fastecdsa.util.RFC6979.gen_nonce",
    "فاستيكدسا_وتيل_مود_سقرت": "fastecdsa.util.mod_sqrt",
    "فاستيكدسا_يدسا_سيجن_يد_25519": "fastecdsa.eddsa.sign_ed25519",
    "فاستيكدسا_يدسا_سيجن_يد_448": "fastecdsa.eddsa.sign_ed448",
    "فاستيكدسا_يدسا_فيريفي_يد_25519": "fastecdsa.eddsa.verify_ed25519",
    "فاستيكدسا_يدسا_فيريفي_يد_448": "fastecdsa.eddsa.verify_ed448",
    "فاستيكدسا_يكدسا_سيجن": "fastecdsa.ecdsa.sign",
    "فاستيكدسا_يكدسا_فيريفي": "fastecdsa.ecdsa.verify",
    "فاستيكدسا_يكدسا_يكدسا_خطأ": "fastecdsa.ecdsa.EcdsaError",
    "فاستيكدسا_ينكودينج_اسن_1_ASN_1_ينكودينج_خطأ": "fastecdsa.encoding.asn1.ASN1EncodingError",
    "فاستيكدسا_ينكودينج_اسن_1_اسن_1_بريفات_مفتاح": "fastecdsa.encoding.asn1.asn1_private_key",
    "فاستيكدسا_ينكودينج_اسن_1_اسن_1_بوبليك_مفتاح": "fastecdsa.encoding.asn1.asn1_public_key",
    "فاستيكدسا_ينكودينج_اسن_1_اسن_1_ستروكتور": "fastecdsa.encoding.asn1.asn1_structure",
    "فاستيكدسا_ينكودينج_اسن_1_اسن_1_ويد": "fastecdsa.encoding.asn1.asn1_oid",
    "فاستيكدسا_ينكودينج_اسن_1_اسن_1_يكبوبليكي": "fastecdsa.encoding.asn1.asn1_ecpublickey",
    "فاستيكدسا_ينكودينج_اسن_1_اسن_1_يكفيرسيون": "fastecdsa.encoding.asn1.asn1_ecversion",
    "فاستيكدسا_ينكودينج_اسن_1_بارس_اسن_1_صحيح": "fastecdsa.encoding.asn1.parse_asn1_int",
    "فاستيكدسا_ينكودينج_اسن_1_بارس_اسن_1_طول": "fastecdsa.encoding.asn1.parse_asn1_length",
    "فاستيكدسا_ينكودينج_بيم_PEM_ينكودير": "fastecdsa.encoding.pem.PEMEncoder",
    "فاستيكدسا_ينكودينج_بيم_PEM_ينكودير_خطأ": "fastecdsa.encoding.pem.PEMEncoderError",
    "فاستيكدسا_ينكودينج_بيم_PEM_ينكودير_ديكود_بريفات_مفتاح": "fastecdsa.encoding.pem.PEMEncoder.decode_private_key",
    "فاستيكدسا_ينكودينج_بيم_PEM_ينكودير_ديكود_بوبليك_مفتاح": "fastecdsa.encoding.pem.PEMEncoder.decode_public_key",
    "فاستيكدسا_ينكودينج_بيم_PEM_ينكودير_ينكود_بريفات_مفتاح": "fastecdsa.encoding.pem.PEMEncoder.encode_private_key",
    "فاستيكدسا_ينكودينج_بيم_PEM_ينكودير_ينكود_بوبليك_مفتاح": "fastecdsa.encoding.pem.PEMEncoder.encode_public_key",
    "فاستيكدسا_ينكودينج_دير_DER_ينكودير": "fastecdsa.encoding.der.DEREncoder",
    "فاستيكدسا_ينكودينج_دير_DER_ينكودير_ديكود_سيجناتور": "fastecdsa.encoding.der.DEREncoder.decode_signature",
    "فاستيكدسا_ينكودينج_دير_DER_ينكودير_ينكود_سيجناتور": "fastecdsa.encoding.der.DEREncoder.encode_signature",
    "فاستيكدسا_ينكودينج_دير_ينفاليد_دير_سيجناتور": "fastecdsa.encoding.der.InvalidDerSignature",
    "فاستيكدسا_ينكودينج_سيج_ينكودير": "fastecdsa.encoding.SigEncoder",
    "فاستيكدسا_ينكودينج_سيج_ينكودير_ديكود_سيجناتور": "fastecdsa.encoding.SigEncoder.decode_signature",
    "فاستيكدسا_ينكودينج_سيج_ينكودير_ينكود_سيجناتور": "fastecdsa.encoding.SigEncoder.encode_signature",
    "فاستيكدسا_ينكودينج_سيك_1_SEC_1_ينكودير": "fastecdsa.encoding.sec1.SEC1Encoder",
    "فاستيكدسا_ينكودينج_سيك_1_SEC_1_ينكودير_ديكود_بريفات_مفتاح": "fastecdsa.encoding.sec1.SEC1Encoder.decode_private_key",
    "فاستيكدسا_ينكودينج_سيك_1_SEC_1_ينكودير_ديكود_بوبليك_مفتاح": "fastecdsa.encoding.sec1.SEC1Encoder.decode_public_key",
    "فاستيكدسا_ينكودينج_سيك_1_SEC_1_ينكودير_ينكود_بريفات_مفتاح": "fastecdsa.encoding.sec1.SEC1Encoder.encode_private_key",
    "فاستيكدسا_ينكودينج_سيك_1_SEC_1_ينكودير_ينكود_بوبليك_مفتاح": "fastecdsa.encoding.sec1.SEC1Encoder.encode_public_key",
    "فاستيكدسا_ينكودينج_سيك_1_ينفاليد_SEC_1_بوبليك_مفتاح": "fastecdsa.encoding.sec1.InvalidSEC1PublicKey",
    "فاستيكدسا_ينكودينج_مفتاح_ينكودير": "fastecdsa.encoding.KeyEncoder",
    "فاستيكدسا_ينكودينج_مفتاح_ينكودير_ديكود_بريفات_مفتاح": "fastecdsa.encoding.KeyEncoder.decode_private_key",
    "فاستيكدسا_ينكودينج_مفتاح_ينكودير_ديكود_بوبليك_مفتاح": "fastecdsa.encoding.KeyEncoder.decode_public_key",
    "فاستيكدسا_ينكودينج_مفتاح_ينكودير_ينكود_بريفات_مفتاح": "fastecdsa.encoding.KeyEncoder.encode_private_key",
    "فاستيكدسا_ينكودينج_مفتاح_ينكودير_ينكود_بوبليك_مفتاح": "fastecdsa.encoding.KeyEncoder.encode_public_key",
    "فاستيكدسا_ينكودينج_وتيل_بايتات_إلى_صحيح": "fastecdsa.encoding.util.bytes_to_int",
    "فاستيكدسا_ينكودينج_وتيل_صحيح_إلى_بايتات": "fastecdsa.encoding.util.int_to_bytes",
    "فاستيكدسا_ينكودينج_وتيل_صحيح_بيتيلين": "fastecdsa.encoding.util.int_bytelen",
}

FASTECDSA_CONSTS = {
    "فاستيكدسا_يدسا_Q448": "fastecdsa.eddsa.Q448",
    "فاستيكدسا_يدسا_ق2519": "fastecdsa.eddsa.Q25519",
    "فاستيكدسا_ينكودينج_اسن_1_BIT_نص": "fastecdsa.encoding.asn1.BIT_STRING",
    "فاستيكدسا_ينكودينج_اسن_1_OCTET_نص": "fastecdsa.encoding.asn1.OCTET_STRING",
    "فاستيكدسا_ينكودينج_اسن_1_باراميتيرس": "fastecdsa.encoding.asn1.PARAMETERS",
    "فاستيكدسا_ينكودينج_اسن_1_بوبليك_KEY": "fastecdsa.encoding.asn1.PUBLIC_KEY",
    "فاستيكدسا_ينكودينج_اسن_1_تسلسل": "fastecdsa.encoding.asn1.SEQUENCE",
    "فاستيكدسا_ينكودينج_اسن_1_وبجيكت_يدينتيفير": "fastecdsa.encoding.asn1.OBJECT_IDENTIFIER",
    "فاستيكدسا_ينكودينج_اسن_1_ينتيجير": "fastecdsa.encoding.asn1.INTEGER",
    "فاستيكدسا_ينكودينج_بيم_BIT_نص": "fastecdsa.encoding.pem.BIT_STRING",
    "فاستيكدسا_ينكودينج_بيم_OCTET_نص": "fastecdsa.encoding.pem.OCTET_STRING",
    "فاستيكدسا_ينكودينج_بيم_PEM_ينكودير_EC_بريفات_فوتير": "fastecdsa.encoding.pem.PEMEncoder.EC_PRIVATE_FOOTER",
    "فاستيكدسا_ينكودينج_بيم_PEM_ينكودير_EC_بريفات_هيدير": "fastecdsa.encoding.pem.PEMEncoder.EC_PRIVATE_HEADER",
    "فاستيكدسا_ينكودينج_بيم_PEM_ينكودير_EC_بوبليك_فوتير": "fastecdsa.encoding.pem.PEMEncoder.EC_PUBLIC_FOOTER",
    "فاستيكدسا_ينكودينج_بيم_PEM_ينكودير_EC_بوبليك_هيدير": "fastecdsa.encoding.pem.PEMEncoder.EC_PUBLIC_HEADER",
    "فاستيكدسا_ينكودينج_بيم_باراميتيرس": "fastecdsa.encoding.pem.PARAMETERS",
    "فاستيكدسا_ينكودينج_بيم_بوبليك_KEY": "fastecdsa.encoding.pem.PUBLIC_KEY",
    "فاستيكدسا_ينكودينج_بيم_تسلسل": "fastecdsa.encoding.pem.SEQUENCE",
    "فاستيكدسا_ينكودينج_بيم_وبجيكت_يدينتيفير": "fastecdsa.encoding.pem.OBJECT_IDENTIFIER",
    "فاستيكدسا_ينكودينج_دير_تسلسل": "fastecdsa.encoding.der.SEQUENCE",
    "فاستيكدسا_ينكودينج_دير_ينتيجير": "fastecdsa.encoding.der.INTEGER",
}

IMPORT_MODULES = ['fastecdsa', 'fastecdsa.benchmark', 'fastecdsa.curve', 'fastecdsa.ecdsa', 'fastecdsa.eddsa', 'fastecdsa.encoding', 'fastecdsa.encoding.asn1', 'fastecdsa.encoding.der', 'fastecdsa.encoding.pem', 'fastecdsa.encoding.sec1', 'fastecdsa.encoding.util', 'fastecdsa.keys', 'fastecdsa.rust', 'fastecdsa.util']
IMPORT_CHECK = r"(?<![\w.])(?:fastecdsa)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FASTECDSA_HELP = [
    "# fastecdsa - مكتبة fastecdsa للغة APL",
]

_FASTECDSA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fastecdsa_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FASTECDSA_CONSTS:
        return FASTECDSA_CONSTS[word]
    if word in FASTECDSA_FUNCS:
        return FASTECDSA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FASTECDSA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FASTECDSA_TOKEN.sub(_fastecdsa_replace, text)
