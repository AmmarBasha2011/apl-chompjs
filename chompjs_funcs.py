"""مولّد تلقائياً — مكتبة chompjs لـ APL.

مكتبة chompjs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية chompjs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CHOMPJS_FUNCS = {
    "تشومبجس_تشومبجس_بارس_جس_وبجيكت": "chompjs.chompjs.parse_js_object",
    "تشومبجس_تشومبجس_بارس_جس_وبجيكتس": "chompjs.chompjs.parse_js_objects",
    "تشومبجس_تيست_بارسير_باراميتريز_تيست": "chompjs.test_parser.parametrize_test",
    "تشومبجس_تيست_بارسير_تيست_بارس_جسون_وبجيكتس": "chompjs.test_parser.TestParseJsonObjects",
    "تشومبجس_تيست_بارسير_تيست_بارس_جسون_وبجيكتس_تيست_بارس_جسون_وبجيكتس": "chompjs.test_parser.TestParseJsonObjects.test_parse_json_objects",
    "تشومبجس_تيست_بارسير_تيست_بارس_جسون_وبجيكتس_تيست_بارس_جسون_وبجيكتس_ويثاوت_يمبتي": "chompjs.test_parser.TestParseJsonObjects.test_parse_json_objects_without_empty",
    "تشومبجس_تيست_بارسير_تيست_بارسير": "chompjs.test_parser.TestParser",
    "تشومبجس_تيست_بارسير_تيست_بارسير_تيست_بارس_ستاندارد_قيم": "chompjs.test_parser.TestParser.test_parse_standard_values",
    "تشومبجس_تيست_بارسير_تيست_بارسير_تيست_بارس_سترانج_قيم": "chompjs.test_parser.TestParser.test_parse_strange_values",
    "تشومبجس_تيست_بارسير_تيست_بارسير_تيست_بارس_قائمة": "chompjs.test_parser.TestParser.test_parse_list",
    "تشومبجس_تيست_بارسير_تيست_بارسير_تيست_بارس_ميكسيد": "chompjs.test_parser.TestParser.test_parse_mixed",
    "تشومبجس_تيست_بارسير_تيست_بارسير_تيست_بارس_نان": "chompjs.test_parser.TestParser.test_parse_nan",
    "تشومبجس_تيست_بارسير_تيست_بارسير_تيست_بارس_وبجيكت": "chompjs.test_parser.TestParser.test_parse_object",
    "تشومبجس_تيست_بارسير_تيست_بارسير_تيست_جسونلينيس": "chompjs.test_parser.TestParser.test_jsonlines",
    "تشومبجس_تيست_بارسير_تيست_بارسير_تيست_سترانج_ينبوت": "chompjs.test_parser.TestParser.test_strange_input",
    "تشومبجس_تيست_بارسير_تيست_بارسير_تيست_عشري_نوميريك_قيم": "chompjs.test_parser.TestParser.test_float_numeric_values",
    "تشومبجس_تيست_بارسير_تيست_بارسير_تيست_كومينتس": "chompjs.test_parser.TestParser.test_comments",
    "تشومبجس_تيست_بارسير_تيست_بارسير_تيست_ينتيجير_نوميريك_قيم": "chompjs.test_parser.TestParser.test_integer_numeric_values",
    "تشومبجس_تيست_بارسير_تيست_بارسير_يكسيبتيونس": "chompjs.test_parser.TestParserExceptions",
    "تشومبجس_تيست_بارسير_تيست_بارسير_يكسيبتيونس_تيست_خطأ_ميساجيس": "chompjs.test_parser.TestParserExceptions.test_error_messages",
    "تشومبجس_تيست_بارسير_تيست_بارسير_يكسيبتيونس_تيست_مالفورميد_ينبوت": "chompjs.test_parser.TestParserExceptions.test_malformed_input",
    "تشومبجس_تيست_بارسير_تيست_بارسير_يكسيبتيونس_تيست_يكسيبتيونس": "chompjs.test_parser.TestParserExceptions.test_exceptions",
    "تشومبجس_تيست_بارسير_تيست_خيارات": "chompjs.test_parser.TestOptions",
    "تشومبجس_تيست_بارسير_تيست_خيارات_تيست_جسون_نون_صارم": "chompjs.test_parser.TestOptions.test_json_non_strict",
    "تشومبجس_تيست_بارسير_تيست_خيارات_تيست_لودير": "chompjs.test_parser.TestOptions.test_loader",
    "تشومبجس_تيست_بارسير_تيست_خيارات_تيست_ونيكود_يسكاب": "chompjs.test_parser.TestOptions.test_unicode_escape",
}

CHOMPJS_CONSTS = {
    "تشومبجس_تشومبجس_TYPE_تشيكينج": "chompjs.chompjs.TYPE_CHECKING",
}

IMPORT_MODULES = ['chompjs', 'chompjs.chompjs', 'chompjs.test_parser']
IMPORT_CHECK = r"(?<![\w.])(?:chompjs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CHOMPJS_HELP = [
    "# chompjs - مكتبة chompjs للغة APL",
]

_CHOMPJS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _chompjs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CHOMPJS_CONSTS:
        return CHOMPJS_CONSTS[word]
    if word in CHOMPJS_FUNCS:
        return CHOMPJS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CHOMPJS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CHOMPJS_TOKEN.sub(_chompjs_replace, text)
