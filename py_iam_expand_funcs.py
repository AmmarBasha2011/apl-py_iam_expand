"""مولّد تلقائياً — مكتبة py_iam_expand لـ APL.

مكتبة py_iam_expand للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية py_iam_expand، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PY_IAM_EXPAND_FUNCS = {
    "بي_يام_يكسباند_اكتيونس_يكسباند_اكتيونس": "py_iam_expand.actions.expand_actions",
    "بي_يام_يكسباند_اكتيونس_ينفاليد_اكتيون_باتيرن_خطأ": "py_iam_expand.actions.InvalidActionPatternError",
    "بي_يام_يكسباند_اكتيونس_ينفاليد_اكتيون_هاندلينج": "py_iam_expand.actions.InvalidActionHandling",
    "بي_يام_يكسباند_اكتيونس_ينفيرت_اكتيونس": "py_iam_expand.actions.invert_actions",
    "بي_يام_يكسباند_بوليسي_يكسباند_بوليسي_اكتيونس": "py_iam_expand.policy.expand_policy_actions",
    "بي_يام_يكسباند_كلي_مين": "py_iam_expand.cli.main",
    "بي_يام_يكسباند_وتيلس_جلب_فيرسيون": "py_iam_expand.utils.get_version",
}

PY_IAM_EXPAND_CONSTS = {
}

IMPORT_MODULES = ['py_iam_expand', 'py_iam_expand.actions', 'py_iam_expand.cli', 'py_iam_expand.policy', 'py_iam_expand.utils']
IMPORT_CHECK = r"(?<![\w.])(?:py_iam_expand)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PY_IAM_EXPAND_HELP = [
    "# py_iam_expand - مكتبة py_iam_expand للغة APL",
]

_PY_IAM_EXPAND_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _py_iam_expand_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PY_IAM_EXPAND_CONSTS:
        return PY_IAM_EXPAND_CONSTS[word]
    if word in PY_IAM_EXPAND_FUNCS:
        return PY_IAM_EXPAND_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PY_IAM_EXPAND_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PY_IAM_EXPAND_TOKEN.sub(_py_iam_expand_replace, text)
