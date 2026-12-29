Last updated: 2026-12-07

# مكتبة newick للغة APL

مكتبة newick للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `newick`.

## التثبيت

```
عمار مكتبة تحميل newick
```

أو من داخل مشروعك:

```apl
استورد newick
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `newick`، فلازم تكون متسطبة:

```
pip install newick
```

## الكلمات اللي بتضيفها

**36 عنصراً عربياً** (الدوال: 34، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `نيويك_اقرأ` | `newick.read` | دالة |
| `نيويك_اكتب` | `newick.write` | دالة |
| `نيويك_تشيك_نص` | `newick.check_string` | دالة |
| `نيويك_توكين` | `newick.Token` | دالة |
| `نيويك_توكين_نوع` | `newick.TokenType` | دالة |
| `نيويك_حمّل` | `newick.load` | دالة |
| `نيويك_دومبس` | `newick.dumps` | دالة |
| `نيويك_طول_بارسير` | `newick.length_parser` | دالة |
| `نيويك_طول_فورماتير` | `newick.length_formatter` | دالة |
| `نيويك_فرّغ` | `newick.dump` | دالة |
| `نيويك_لودس` | `newick.loads` | دالة |
| `نيويك_نود` | `newick.Node` | دالة |
| `نيويك_نود_أضف_ديسيندانت` | `newick.Node.add_descendant` | دالة |
| `نيويك_نود_إنشاء` | `newick.Node.create` | دالة |
| `نيويك_نود_احذف_ريدوندانت_نوديس` | `newick.Node.remove_redundant_nodes` | دالة |
| `نيويك_نود_احذف_ليف_ناميس` | `newick.Node.remove_leaf_names` | دالة |
| `نيويك_نود_احذف_لينجثس` | `newick.Node.remove_lengths` | دالة |
| `نيويك_نود_احذف_ناميس` | `newick.Node.remove_names` | دالة |
| `نيويك_نود_احذف_ينتيرنال_ناميس` | `newick.Node.remove_internal_names` | دالة |
| `نيويك_نود_اسي_ارت` | `newick.Node.ascii_art` | دالة |
| `نيويك_نود_برون` | `newick.Node.prune` | دالة |
| `نيويك_نود_برون_حسب_ناميس` | `newick.Node.prune_by_names` | دالة |
| `نيويك_نود_جلب_ليف_ناميس` | `newick.Node.get_leaf_names` | دالة |
| `نيويك_نود_جلب_ليفيس` | `newick.Node.get_leaves` | دالة |
| `نيويك_نود_جلب_نود` | `newick.Node.get_node` | دالة |
| `نيويك_نود_ريسولف_بوليتوميس` | `newick.Node.resolve_polytomies` | دالة |
| `نيويك_نود_رينام` | `newick.Node.rename` | دالة |
| `نيويك_نود_ستريب_كومينتس` | `newick.Node.strip_comments` | دالة |
| `نيويك_نود_فيسيت` | `newick.Node.visit` | دالة |
| `نيويك_نود_والك` | `newick.Node.walk` | دالة |
| `نيويك_نيويك_نص` | `newick.NewickString` | دالة |
| `نيويك_نيويك_نص_إلى_نود` | `newick.NewickString.to_node` | دالة |
| `نيويك_نيويك_نص_تكرار_ديسيندانتس` | `newick.NewickString.iter_descendants` | دالة |
| `نيويك_نيويك_نص_تكرار_سوبتريس` | `newick.NewickString.iter_subtrees` | دالة |
| `نيويك_QUOTE` | `newick.QUOTE` | ثابت |
| `نيويك_وهيتيسباك` | `newick.WHITESPACE` | ثابت |
