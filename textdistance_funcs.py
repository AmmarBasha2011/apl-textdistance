"""مكتبة textdistance للغة APL — كلمات عربية كاملة حول حزمة Python: textdistance.

قياس التشابه والمسافة بين النصوص بخوارزميات جاهزة.

كل كلمة عربية هنا بتتقابل مع مسار Python كامل، والمكتبة مابتلمسش نواة اللغة.
"""

import re

TEXTDISTANCE_FUNCS = {
    "مسافة_هامينج": "textdistance.hamming",
    "مسافة_ليفنشتاين": "textdistance.levenshtein",
    "مسافة_داميراو": "textdistance.damerau_levenshtein",
    "نسبة_جارو": "textdistance.jaro",
    "نسبة_جارو_وينكلر": "textdistance.jaro_winkler",
    "أطول_تسلسل_مشترك": "textdistance.lcsseq",
    "أطول_سلسلة_مشتركة": "textdistance.lcsstr",
    "نسبة_جاكارد": "textdistance.jaccard",
    "نسبة_سورنسن": "textdistance.sorensen",
    "نسبة_كوساين": "textdistance.cosine",
    "نسبة_التداخل": "textdistance.overlap",
    "نسبة_تانيموتو": "textdistance.tanimoto",
    "نسبة_تفرسكي": "textdistance.tversky",
    "مسافة_مونج_إلكان": "textdistance.monge_elkan",
    "مسافة_نيدلمان": "textdistance.needleman_wunsch",
    "مسافة_سميث_ووترمان": "textdistance.smith_waterman",
    "مسافة_جوتوه": "textdistance.gotoh",
    "نسبة_راتكليف": "textdistance.ratcliff_obershelp",
    "بادئة_مشتركة": "textdistance.prefix",
    "لاحقة_مشتركة": "textdistance.postfix",
    "تطابق_الهوية": "textdistance.identity",
    "مصفوفة_تشابه": "textdistance.matrix",
    "مسافة_إديتكس": "textdistance.editex",
    "نسبة_ستركمب": "textdistance.strcmp95",
    "نسبة_الحقيبة": "textdistance.bag",
    "مسافة_مليبنس": "textdistance.mlipns",
    "مسافة_إم_آر_إيه": "textdistance.mra",
    "طول_النص": "textdistance.length",
    "نسبة_النرد": "textdistance.dice",
    "نسبة_سورنسن_دايس": "textdistance.sorensen_dice",
    "ضغط_زدليب": "textdistance.zlib_ncd",
    "ضغط_بي_زد2": "textdistance.bz2_ncd",
    "ضغط_الزما": "textdistance.lzma_ncd",
    "ضغط_آر_إل_إي": "textdistance.rle_ncd",
    "ضغط_بي_دبليو_تي": "textdistance.bwtrle_ncd",
    "إنتروبيا_النص": "textdistance.entropy_ncd",
    "جذر_إن_سي_دي": "textdistance.sqrt_ncd",
    "إن_سي_دي_حسابي": "textdistance.arith_ncd",
    "ثنائيات_النص": "textdistance.find_ngrams",
}

TEXTDISTANCE_PATTERN = r"(?<![\w.\u0600-\u06FF])(" + "|".join(sorted(map(re.escape, TEXTDISTANCE_FUNCS.keys()), key=len, reverse=True)) + r")\s*\("

IMPORT_MODULES = ['textdistance']
IMPORT_CHECK = r"(?<![\w.])(?:textdistance)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TEXTDISTANCE_HELP = [
    "اطبع(مسافة_ليفنشتاين(\"كتاب\", \"كتابة\"))",
    "اطبع(نسبة_جارو_وينكلر(\"محمد\", \"أحمد\"))",
]
