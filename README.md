# مكتبة fastecdsa للغة APL

مكتبة fastecdsa للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `fastecdsa`.

## التثبيت

```
عمار مكتبة تحميل fastecdsa
```

أو من داخل مشروعك:

```apl
استورد fastecdsa
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `fastecdsa`، فلازم تكون متسطبة:

```
pip install fastecdsa
```

## الكلمات اللي بتضيفها

**84 عنصراً عربياً** (الدوال: 63، الثوابت: 21).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فاستيكدسا_بينتشمارك_سيجن_اند_فيريفي` | `fastecdsa.benchmark.sign_and_verify` | دالة |
| `فاستيكدسا_بينتشمارك_سيجن_اند_فيريفي_يد_25519` | `fastecdsa.benchmark.sign_and_verify_ed25519` | دالة |
| `فاستيكدسا_بينتشمارك_سيجن_اند_فيريفي_يد_448` | `fastecdsa.benchmark.sign_and_verify_ed448` | دالة |
| `فاستيكدسا_بينتشمارك_شغّل` | `fastecdsa.benchmark.run` | دالة |
| `فاستيكدسا_روست_يد_25519_فاست_فيريفي` | `fastecdsa.rust.ed25519_fast_verify` | دالة |
| `فاستيكدسا_روست_يد_448_فاست_فيريفي` | `fastecdsa.rust.ed448_fast_verify` | دالة |
| `فاستيكدسا_كورف_جلب_كورف_حسب_ويد` | `fastecdsa.curve.get_curve_by_oid` | دالة |
| `فاستيكدسا_مفاتيح_جلب_بوبليك_مفاتيح_فروم_سيج` | `fastecdsa.keys.get_public_keys_from_sig` | دالة |
| `فاستيكدسا_مفاتيح_جلب_بوبليك_مفتاح` | `fastecdsa.keys.get_public_key` | دالة |
| `فاستيكدسا_مفاتيح_جين_بريفات_مفتاح` | `fastecdsa.keys.gen_private_key` | دالة |
| `فاستيكدسا_مفاتيح_جين_كيبير` | `fastecdsa.keys.gen_keypair` | دالة |
| `فاستيكدسا_مفاتيح_جين_يد_25519_كيبير` | `fastecdsa.keys.gen_ed25519_keypair` | دالة |
| `فاستيكدسا_مفاتيح_جين_يد_448_كيبير` | `fastecdsa.keys.gen_ed448_keypair` | دالة |
| `فاستيكدسا_مفاتيح_يكسبورت_بريفات_مفتاح` | `fastecdsa.keys.export_private_key` | دالة |
| `فاستيكدسا_مفاتيح_يكسبورت_بوبليك_مفتاح` | `fastecdsa.keys.export_public_key` | دالة |
| `فاستيكدسا_مفاتيح_يمبورت_بريفات_مفتاح` | `fastecdsa.keys.import_private_key` | دالة |
| `فاستيكدسا_مفاتيح_يمبورت_بوبليك_مفتاح` | `fastecdsa.keys.import_public_key` | دالة |
| `فاستيكدسا_وتيل_رفك6979` | `fastecdsa.util.RFC6979` | دالة |
| `فاستيكدسا_وتيل_رفك6979_جين_نونك` | `fastecdsa.util.RFC6979.gen_nonce` | دالة |
| `فاستيكدسا_وتيل_مود_سقرت` | `fastecdsa.util.mod_sqrt` | دالة |
| `فاستيكدسا_يدسا_سيجن_يد_25519` | `fastecdsa.eddsa.sign_ed25519` | دالة |
| `فاستيكدسا_يدسا_سيجن_يد_448` | `fastecdsa.eddsa.sign_ed448` | دالة |
| `فاستيكدسا_يدسا_فيريفي_يد_25519` | `fastecdsa.eddsa.verify_ed25519` | دالة |
| `فاستيكدسا_يدسا_فيريفي_يد_448` | `fastecdsa.eddsa.verify_ed448` | دالة |
| `فاستيكدسا_يكدسا_سيجن` | `fastecdsa.ecdsa.sign` | دالة |
| `فاستيكدسا_يكدسا_فيريفي` | `fastecdsa.ecdsa.verify` | دالة |
| `فاستيكدسا_يكدسا_يكدسا_خطأ` | `fastecdsa.ecdsa.EcdsaError` | دالة |
| `فاستيكدسا_ينكودينج_اسن_1_ASN_1_ينكودينج_خطأ` | `fastecdsa.encoding.asn1.ASN1EncodingError` | دالة |
| `فاستيكدسا_ينكودينج_اسن_1_اسن_1_بريفات_مفتاح` | `fastecdsa.encoding.asn1.asn1_private_key` | دالة |
| `فاستيكدسا_ينكودينج_اسن_1_اسن_1_بوبليك_مفتاح` | `fastecdsa.encoding.asn1.asn1_public_key` | دالة |
| `فاستيكدسا_ينكودينج_اسن_1_اسن_1_ستروكتور` | `fastecdsa.encoding.asn1.asn1_structure` | دالة |
| `فاستيكدسا_ينكودينج_اسن_1_اسن_1_ويد` | `fastecdsa.encoding.asn1.asn1_oid` | دالة |
| `فاستيكدسا_ينكودينج_اسن_1_اسن_1_يكبوبليكي` | `fastecdsa.encoding.asn1.asn1_ecpublickey` | دالة |
| `فاستيكدسا_ينكودينج_اسن_1_اسن_1_يكفيرسيون` | `fastecdsa.encoding.asn1.asn1_ecversion` | دالة |
| `فاستيكدسا_ينكودينج_اسن_1_بارس_اسن_1_صحيح` | `fastecdsa.encoding.asn1.parse_asn1_int` | دالة |
| `فاستيكدسا_ينكودينج_اسن_1_بارس_اسن_1_طول` | `fastecdsa.encoding.asn1.parse_asn1_length` | دالة |
| `فاستيكدسا_ينكودينج_بيم_PEM_ينكودير` | `fastecdsa.encoding.pem.PEMEncoder` | دالة |
| `فاستيكدسا_ينكودينج_بيم_PEM_ينكودير_خطأ` | `fastecdsa.encoding.pem.PEMEncoderError` | دالة |
| `فاستيكدسا_ينكودينج_بيم_PEM_ينكودير_ديكود_بريفات_مفتاح` | `fastecdsa.encoding.pem.PEMEncoder.decode_private_key` | دالة |
| `فاستيكدسا_ينكودينج_بيم_PEM_ينكودير_ديكود_بوبليك_مفتاح` | `fastecdsa.encoding.pem.PEMEncoder.decode_public_key` | دالة |
| `فاستيكدسا_ينكودينج_بيم_PEM_ينكودير_ينكود_بريفات_مفتاح` | `fastecdsa.encoding.pem.PEMEncoder.encode_private_key` | دالة |
| `فاستيكدسا_ينكودينج_بيم_PEM_ينكودير_ينكود_بوبليك_مفتاح` | `fastecdsa.encoding.pem.PEMEncoder.encode_public_key` | دالة |
| `فاستيكدسا_ينكودينج_دير_DER_ينكودير` | `fastecdsa.encoding.der.DEREncoder` | دالة |
| `فاستيكدسا_ينكودينج_دير_DER_ينكودير_ديكود_سيجناتور` | `fastecdsa.encoding.der.DEREncoder.decode_signature` | دالة |
| `فاستيكدسا_ينكودينج_دير_DER_ينكودير_ينكود_سيجناتور` | `fastecdsa.encoding.der.DEREncoder.encode_signature` | دالة |
| `فاستيكدسا_ينكودينج_دير_ينفاليد_دير_سيجناتور` | `fastecdsa.encoding.der.InvalidDerSignature` | دالة |
| `فاستيكدسا_ينكودينج_سيج_ينكودير` | `fastecdsa.encoding.SigEncoder` | دالة |
| `فاستيكدسا_ينكودينج_سيج_ينكودير_ديكود_سيجناتور` | `fastecdsa.encoding.SigEncoder.decode_signature` | دالة |
| `فاستيكدسا_ينكودينج_سيج_ينكودير_ينكود_سيجناتور` | `fastecdsa.encoding.SigEncoder.encode_signature` | دالة |
| `فاستيكدسا_ينكودينج_سيك_1_SEC_1_ينكودير` | `fastecdsa.encoding.sec1.SEC1Encoder` | دالة |
| `فاستيكدسا_ينكودينج_سيك_1_SEC_1_ينكودير_ديكود_بريفات_مفتاح` | `fastecdsa.encoding.sec1.SEC1Encoder.decode_private_key` | دالة |
| `فاستيكدسا_ينكودينج_سيك_1_SEC_1_ينكودير_ديكود_بوبليك_مفتاح` | `fastecdsa.encoding.sec1.SEC1Encoder.decode_public_key` | دالة |
| `فاستيكدسا_ينكودينج_سيك_1_SEC_1_ينكودير_ينكود_بريفات_مفتاح` | `fastecdsa.encoding.sec1.SEC1Encoder.encode_private_key` | دالة |
| `فاستيكدسا_ينكودينج_سيك_1_SEC_1_ينكودير_ينكود_بوبليك_مفتاح` | `fastecdsa.encoding.sec1.SEC1Encoder.encode_public_key` | دالة |
| `فاستيكدسا_ينكودينج_سيك_1_ينفاليد_SEC_1_بوبليك_مفتاح` | `fastecdsa.encoding.sec1.InvalidSEC1PublicKey` | دالة |
| `فاستيكدسا_ينكودينج_مفتاح_ينكودير` | `fastecdsa.encoding.KeyEncoder` | دالة |
| `فاستيكدسا_ينكودينج_مفتاح_ينكودير_ديكود_بريفات_مفتاح` | `fastecdsa.encoding.KeyEncoder.decode_private_key` | دالة |
| `فاستيكدسا_ينكودينج_مفتاح_ينكودير_ديكود_بوبليك_مفتاح` | `fastecdsa.encoding.KeyEncoder.decode_public_key` | دالة |
| `فاستيكدسا_ينكودينج_مفتاح_ينكودير_ينكود_بريفات_مفتاح` | `fastecdsa.encoding.KeyEncoder.encode_private_key` | دالة |
| `فاستيكدسا_ينكودينج_مفتاح_ينكودير_ينكود_بوبليك_مفتاح` | `fastecdsa.encoding.KeyEncoder.encode_public_key` | دالة |
| `فاستيكدسا_ينكودينج_وتيل_بايتات_إلى_صحيح` | `fastecdsa.encoding.util.bytes_to_int` | دالة |
| `فاستيكدسا_ينكودينج_وتيل_صحيح_إلى_بايتات` | `fastecdsa.encoding.util.int_to_bytes` | دالة |
| `فاستيكدسا_ينكودينج_وتيل_صحيح_بيتيلين` | `fastecdsa.encoding.util.int_bytelen` | دالة |
| `فاستيكدسا_يدسا_Q448` | `fastecdsa.eddsa.Q448` | ثابت |
| `فاستيكدسا_يدسا_ق2519` | `fastecdsa.eddsa.Q25519` | ثابت |
| `فاستيكدسا_ينكودينج_اسن_1_BIT_نص` | `fastecdsa.encoding.asn1.BIT_STRING` | ثابت |
| `فاستيكدسا_ينكودينج_اسن_1_OCTET_نص` | `fastecdsa.encoding.asn1.OCTET_STRING` | ثابت |
| `فاستيكدسا_ينكودينج_اسن_1_باراميتيرس` | `fastecdsa.encoding.asn1.PARAMETERS` | ثابت |
| `فاستيكدسا_ينكودينج_اسن_1_بوبليك_KEY` | `fastecdsa.encoding.asn1.PUBLIC_KEY` | ثابت |
| `فاستيكدسا_ينكودينج_اسن_1_تسلسل` | `fastecdsa.encoding.asn1.SEQUENCE` | ثابت |
| `فاستيكدسا_ينكودينج_اسن_1_وبجيكت_يدينتيفير` | `fastecdsa.encoding.asn1.OBJECT_IDENTIFIER` | ثابت |
| `فاستيكدسا_ينكودينج_اسن_1_ينتيجير` | `fastecdsa.encoding.asn1.INTEGER` | ثابت |
| `فاستيكدسا_ينكودينج_بيم_BIT_نص` | `fastecdsa.encoding.pem.BIT_STRING` | ثابت |
| `فاستيكدسا_ينكودينج_بيم_OCTET_نص` | `fastecdsa.encoding.pem.OCTET_STRING` | ثابت |
| `فاستيكدسا_ينكودينج_بيم_PEM_ينكودير_EC_بريفات_فوتير` | `fastecdsa.encoding.pem.PEMEncoder.EC_PRIVATE_FOOTER` | ثابت |
| `فاستيكدسا_ينكودينج_بيم_PEM_ينكودير_EC_بريفات_هيدير` | `fastecdsa.encoding.pem.PEMEncoder.EC_PRIVATE_HEADER` | ثابت |
| `فاستيكدسا_ينكودينج_بيم_PEM_ينكودير_EC_بوبليك_فوتير` | `fastecdsa.encoding.pem.PEMEncoder.EC_PUBLIC_FOOTER` | ثابت |
| `فاستيكدسا_ينكودينج_بيم_PEM_ينكودير_EC_بوبليك_هيدير` | `fastecdsa.encoding.pem.PEMEncoder.EC_PUBLIC_HEADER` | ثابت |
| `فاستيكدسا_ينكودينج_بيم_باراميتيرس` | `fastecdsa.encoding.pem.PARAMETERS` | ثابت |
| `فاستيكدسا_ينكودينج_بيم_بوبليك_KEY` | `fastecdsa.encoding.pem.PUBLIC_KEY` | ثابت |
| `فاستيكدسا_ينكودينج_بيم_تسلسل` | `fastecdsa.encoding.pem.SEQUENCE` | ثابت |
| `فاستيكدسا_ينكودينج_بيم_وبجيكت_يدينتيفير` | `fastecdsa.encoding.pem.OBJECT_IDENTIFIER` | ثابت |
| `فاستيكدسا_ينكودينج_دير_تسلسل` | `fastecdsa.encoding.der.SEQUENCE` | ثابت |
| `فاستيكدسا_ينكودينج_دير_ينتيجير` | `fastecdsa.encoding.der.INTEGER` | ثابت |
