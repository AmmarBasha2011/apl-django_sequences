# مكتبة django_sequences للغة APL

مكتبة sequences للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `sequences`.

## التثبيت

```
عمار مكتبة تحميل django_sequences
```

أو من داخل مشروعك:

```apl
استورد sequences
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `sequences`، فلازم تكون متسطبة:

```
pip install django-sequences
```

## الكلمات اللي بتضيفها

**16 عنصراً عربياً** (الدوال: 12، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيكوينسيس_ابس_سيكوينسيس_إعداد` | `sequences.apps.SequencesConfig` | دالة |
| `سيكوينسيس_احذف` | `sequences.delete` | دالة |
| `سيكوينسيس_تسلسل` | `sequences.Sequence` | دالة |
| `سيكوينسيس_تسلسل_احذف` | `sequences.Sequence.delete` | دالة |
| `سيكوينسيس_تسلسل_جلب_آخر_قيمة` | `sequences.Sequence.get_last_value` | دالة |
| `سيكوينسيس_تسلسل_جلب_التالي_قيم` | `sequences.Sequence.get_next_values` | دالة |
| `سيكوينسيس_تسلسل_جلب_التالي_قيمة` | `sequences.Sequence.get_next_value` | دالة |
| `سيكوينسيس_جلب_آخر_قيمة` | `sequences.get_last_value` | دالة |
| `سيكوينسيس_جلب_التالي_قيم` | `sequences.get_next_values` | دالة |
| `سيكوينسيس_جلب_التالي_قيمة` | `sequences.get_next_value` | دالة |
| `سيكوينسيس_ميجراتيونس_0001_ينيتيال_ميجراتيون` | `sequences.migrations.0001_initial.Migration` | دالة |
| `سيكوينسيس_ميجراتيونس_0002_التير_تسلسل_آخر_ميجراتيون` | `sequences.migrations.0002_alter_sequence_last.Migration` | دالة |
| `سيكوينسيس_MYSQL_وبسيرت` | `sequences.MYSQL_UPSERT` | ثابت |
| `سيكوينسيس_احذف_2` | `sequences.DELETE` | ثابت |
| `سيكوينسيس_بوستجريسقل_وبسيرت` | `sequences.POSTGRESQL_UPSERT` | ثابت |
| `سيكوينسيس_سيليكت` | `sequences.SELECT` | ثابت |
