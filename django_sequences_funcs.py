"""مولّد تلقائياً — مكتبة django_sequences لـ APL.

مكتبة sequences للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sequences، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_SEQUENCES_FUNCS = {
    "سيكوينسيس_ابس_سيكوينسيس_إعداد": "sequences.apps.SequencesConfig",
    "سيكوينسيس_احذف": "sequences.delete",
    "سيكوينسيس_تسلسل": "sequences.Sequence",
    "سيكوينسيس_تسلسل_احذف": "sequences.Sequence.delete",
    "سيكوينسيس_تسلسل_جلب_آخر_قيمة": "sequences.Sequence.get_last_value",
    "سيكوينسيس_تسلسل_جلب_التالي_قيم": "sequences.Sequence.get_next_values",
    "سيكوينسيس_تسلسل_جلب_التالي_قيمة": "sequences.Sequence.get_next_value",
    "سيكوينسيس_جلب_آخر_قيمة": "sequences.get_last_value",
    "سيكوينسيس_جلب_التالي_قيم": "sequences.get_next_values",
    "سيكوينسيس_جلب_التالي_قيمة": "sequences.get_next_value",
    "سيكوينسيس_ميجراتيونس_0001_ينيتيال_ميجراتيون": "sequences.migrations.0001_initial.Migration",
    "سيكوينسيس_ميجراتيونس_0002_التير_تسلسل_آخر_ميجراتيون": "sequences.migrations.0002_alter_sequence_last.Migration",
}

DJANGO_SEQUENCES_CONSTS = {
    "سيكوينسيس_MYSQL_وبسيرت": "sequences.MYSQL_UPSERT",
    "سيكوينسيس_احذف_2": "sequences.DELETE",
    "سيكوينسيس_بوستجريسقل_وبسيرت": "sequences.POSTGRESQL_UPSERT",
    "سيكوينسيس_سيليكت": "sequences.SELECT",
}

IMPORT_MODULES = ['sequences', 'sequences.apps', 'sequences.migrations.0001_initial', 'sequences.migrations.0002_alter_sequence_last']
IMPORT_CHECK = r"(?<![\w.])(?:sequences)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_SEQUENCES_HELP = [
    "# django_sequences - مكتبة sequences للغة APL",
]

_DJANGO_SEQUENCES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_sequences_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_SEQUENCES_CONSTS:
        return DJANGO_SEQUENCES_CONSTS[word]
    if word in DJANGO_SEQUENCES_FUNCS:
        return DJANGO_SEQUENCES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_SEQUENCES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_SEQUENCES_TOKEN.sub(_django_sequences_replace, text)
