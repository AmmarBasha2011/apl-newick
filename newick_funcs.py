"""مولّد تلقائياً — مكتبة newick لـ APL.

مكتبة newick للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية newick، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NEWICK_FUNCS = {
    "نيويك_اقرأ": "newick.read",
    "نيويك_اكتب": "newick.write",
    "نيويك_تشيك_نص": "newick.check_string",
    "نيويك_توكين": "newick.Token",
    "نيويك_توكين_نوع": "newick.TokenType",
    "نيويك_حمّل": "newick.load",
    "نيويك_دومبس": "newick.dumps",
    "نيويك_طول_بارسير": "newick.length_parser",
    "نيويك_طول_فورماتير": "newick.length_formatter",
    "نيويك_فرّغ": "newick.dump",
    "نيويك_لودس": "newick.loads",
    "نيويك_نود": "newick.Node",
    "نيويك_نود_أضف_ديسيندانت": "newick.Node.add_descendant",
    "نيويك_نود_إنشاء": "newick.Node.create",
    "نيويك_نود_احذف_ريدوندانت_نوديس": "newick.Node.remove_redundant_nodes",
    "نيويك_نود_احذف_ليف_ناميس": "newick.Node.remove_leaf_names",
    "نيويك_نود_احذف_لينجثس": "newick.Node.remove_lengths",
    "نيويك_نود_احذف_ناميس": "newick.Node.remove_names",
    "نيويك_نود_احذف_ينتيرنال_ناميس": "newick.Node.remove_internal_names",
    "نيويك_نود_اسي_ارت": "newick.Node.ascii_art",
    "نيويك_نود_برون": "newick.Node.prune",
    "نيويك_نود_برون_حسب_ناميس": "newick.Node.prune_by_names",
    "نيويك_نود_جلب_ليف_ناميس": "newick.Node.get_leaf_names",
    "نيويك_نود_جلب_ليفيس": "newick.Node.get_leaves",
    "نيويك_نود_جلب_نود": "newick.Node.get_node",
    "نيويك_نود_ريسولف_بوليتوميس": "newick.Node.resolve_polytomies",
    "نيويك_نود_رينام": "newick.Node.rename",
    "نيويك_نود_ستريب_كومينتس": "newick.Node.strip_comments",
    "نيويك_نود_فيسيت": "newick.Node.visit",
    "نيويك_نود_والك": "newick.Node.walk",
    "نيويك_نيويك_نص": "newick.NewickString",
    "نيويك_نيويك_نص_إلى_نود": "newick.NewickString.to_node",
    "نيويك_نيويك_نص_تكرار_ديسيندانتس": "newick.NewickString.iter_descendants",
    "نيويك_نيويك_نص_تكرار_سوبتريس": "newick.NewickString.iter_subtrees",
}

NEWICK_CONSTS = {
    "نيويك_QUOTE": "newick.QUOTE",
    "نيويك_وهيتيسباك": "newick.WHITESPACE",
}

IMPORT_MODULES = ['newick']
IMPORT_CHECK = r"(?<![\w.])(?:newick)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NEWICK_HELP = [
    "# newick - مكتبة newick للغة APL",
]

_NEWICK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _newick_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NEWICK_CONSTS:
        return NEWICK_CONSTS[word]
    if word in NEWICK_FUNCS:
        return NEWICK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NEWICK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NEWICK_TOKEN.sub(_newick_replace, text)
