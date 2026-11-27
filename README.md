# مكتبة textdistance — تشابه النصوص للغة APL

قياس التشابه والمسافة بين النصوص بخوارزميات جاهزة.

## التثبيت

```
عمار مكتبة تحميل textdistance
```

الحزمة الحقيقية اللي المكتبة بتلفها: `textdistance`، واسمها في الإعدادات `package`، فبتنزّل بالاسمين: اسم المكتبة واسم الحزمة.

المكتبة محتاجة حزمة Python دي متسطبة:

```
pip install textdistance
```

مكتبات APL تانية محتاجة: مفيش.

## الاستخدام

```apl
اطبع(مسافة_ليفنشتاين("كتاب", "كتابة"))
اطبع(نسبة_جارو_وينكلر("محمد", "أحمد"))
```

## الكلمات اللي بتضيفها

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مسافة_هامينج` | `textdistance.hamming` | دالة |
| `مسافة_ليفنشتاين` | `textdistance.levenshtein` | دالة |
| `مسافة_داميراو` | `textdistance.damerau_levenshtein` | دالة |
| `نسبة_جارو` | `textdistance.jaro` | دالة |
| `نسبة_جارو_وينكلر` | `textdistance.jaro_winkler` | دالة |
| `أطول_تسلسل_مشترك` | `textdistance.lcsseq` | دالة |
| `أطول_سلسلة_مشتركة` | `textdistance.lcsstr` | دالة |
| `نسبة_جاكارد` | `textdistance.jaccard` | دالة |
| `نسبة_سورنسن` | `textdistance.sorensen` | دالة |
| `نسبة_كوساين` | `textdistance.cosine` | دالة |
| `نسبة_التداخل` | `textdistance.overlap` | دالة |
| `نسبة_تانيموتو` | `textdistance.tanimoto` | دالة |
| `نسبة_تفرسكي` | `textdistance.tversky` | دالة |
| `مسافة_مونج_إلكان` | `textdistance.monge_elkan` | دالة |
| `مسافة_نيدلمان` | `textdistance.needleman_wunsch` | دالة |
| `مسافة_سميث_ووترمان` | `textdistance.smith_waterman` | دالة |
| `مسافة_جوتوه` | `textdistance.gotoh` | دالة |
| `نسبة_راتكليف` | `textdistance.ratcliff_obershelp` | دالة |
| `بادئة_مشتركة` | `textdistance.prefix` | دالة |
| `لاحقة_مشتركة` | `textdistance.postfix` | دالة |
| `تطابق_الهوية` | `textdistance.identity` | دالة |
| `مصفوفة_تشابه` | `textdistance.matrix` | دالة |
| `مسافة_إديتكس` | `textdistance.editex` | دالة |
| `نسبة_ستركمب` | `textdistance.strcmp95` | دالة |
| `نسبة_الحقيبة` | `textdistance.bag` | دالة |
| `مسافة_مليبنس` | `textdistance.mlipns` | دالة |
| `مسافة_إم_آر_إيه` | `textdistance.mra` | دالة |
| `طول_النص` | `textdistance.length` | دالة |
| `نسبة_النرد` | `textdistance.dice` | دالة |
| `نسبة_سورنسن_دايس` | `textdistance.sorensen_dice` | دالة |
| `ضغط_زدليب` | `textdistance.zlib_ncd` | دالة |
| `ضغط_بي_زد2` | `textdistance.bz2_ncd` | دالة |
| `ضغط_الزما` | `textdistance.lzma_ncd` | دالة |
| `ضغط_آر_إل_إي` | `textdistance.rle_ncd` | دالة |
| `ضغط_بي_دبليو_تي` | `textdistance.bwtrle_ncd` | دالة |
| `إنتروبيا_النص` | `textdistance.entropy_ncd` | دالة |
| `جذر_إن_سي_دي` | `textdistance.sqrt_ncd` | دالة |
| `إن_سي_دي_حسابي` | `textdistance.arith_ncd` | دالة |
| `ثنائيات_النص` | `textdistance.find_ngrams` | دالة |

## الملفات

- `apl-library.json` — إعدادات المكتبة: الاسم، الحزمة الحقيقية، الاعتمادات، وملف الدخول.
- `textdistance_funcs.py` — الكلمات العربية وجداولها.
- `LICENSE` — رخصة PSF-2.0 زي APL وبايثون.

## الرخصة

كود الربط والكلمات العربية هنا ملك APL ومترخّص PSF-2.0، زي APL وبايثون.

المكتبة بتستدعي `textdistance`، والحقوق هناك لأصحابها وبرخصتهم الأصلية. الملف ده واجهة عربية حواليها، مش بديل عنها.
