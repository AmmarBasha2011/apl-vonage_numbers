"""مولّد تلقائياً — مكتبة vonage_numbers لـ APL.

مكتبة vonage_numbers للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية vonage_numbers، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VONAGE_NUMBERS_FUNCS = {
    "فوناج_أرقام_رقم_ماناجيمينت_أرقام": "vonage_numbers.number_management.Numbers",
    "فوناج_أرقام_رقم_ماناجيمينت_أرقام_بوي_رقم": "vonage_numbers.number_management.Numbers.buy_number",
    "فوناج_أرقام_رقم_ماناجيمينت_أرقام_حدّث_رقم": "vonage_numbers.number_management.Numbers.update_number",
    "فوناج_أرقام_رقم_ماناجيمينت_أرقام_سيرتش_افيلابل_أرقام": "vonage_numbers.number_management.Numbers.search_available_numbers",
    "فوناج_أرقام_رقم_ماناجيمينت_أرقام_قائمة_ونيد_أرقام": "vonage_numbers.number_management.Numbers.list_owned_numbers",
    "فوناج_أرقام_رقم_ماناجيمينت_أرقام_كانسيل_رقم": "vonage_numbers.number_management.Numbers.cancel_number",
    "فوناج_أرقام_ريسبونسيس_أرقام_ستاتوس": "vonage_numbers.responses.NumbersStatus",
    "فوناج_أرقام_ريسبونسيس_افيلابل_رقم": "vonage_numbers.responses.AvailableNumber",
    "فوناج_أرقام_ريسبونسيس_ونيد_رقم": "vonage_numbers.responses.OwnedNumber",
    "فوناج_أرقام_ريكويستس_حدّث_رقم_بارامس": "vonage_numbers.requests.UpdateNumberParams",
    "فوناج_أرقام_ريكويستس_حدّث_رقم_بارامس_تشيك_فويك_كالباكس": "vonage_numbers.requests.UpdateNumberParams.check_voice_callbacks",
    "فوناج_أرقام_ريكويستس_رقم_بارامس": "vonage_numbers.requests.NumberParams",
    "فوناج_أرقام_ريكويستس_سيرتش_افيلابل_أرقام_صفّي": "vonage_numbers.requests.SearchAvailableNumbersFilter",
    "فوناج_أرقام_ريكويستس_قائمة_أرقام_صفّي": "vonage_numbers.requests.ListNumbersFilter",
    "فوناج_أرقام_ريكويستس_قائمة_أرقام_صفّي_تشيك_سيرتش_باتيرن_يف_باتيرن": "vonage_numbers.requests.ListNumbersFilter.check_search_pattern_if_pattern",
    "فوناج_أرقام_ريكويستس_قائمة_ونيد_أرقام_صفّي": "vonage_numbers.requests.ListOwnedNumbersFilter",
    "فوناج_أرقام_يرورس_أرقام_خطأ": "vonage_numbers.errors.NumbersError",
    "فوناج_أرقام_ينومس_رقم_فيتوريس": "vonage_numbers.enums.NumberFeatures",
    "فوناج_أرقام_ينومس_رقم_نوع": "vonage_numbers.enums.NumberType",
    "فوناج_أرقام_ينومس_فويك_رد_نداء_نوع": "vonage_numbers.enums.VoiceCallbackType",
}

VONAGE_NUMBERS_CONSTS = {
    "فوناج_أرقام_ينومس_رقم_فيتوريس_MMS": "vonage_numbers.enums.NumberFeatures.MMS",
    "فوناج_أرقام_ينومس_رقم_فيتوريس_SMS": "vonage_numbers.enums.NumberFeatures.SMS",
    "فوناج_أرقام_ينومس_رقم_فيتوريس_SMS_MMS": "vonage_numbers.enums.NumberFeatures.SMS_MMS",
    "فوناج_أرقام_ينومس_رقم_فيتوريس_SMS_VOICE": "vonage_numbers.enums.NumberFeatures.SMS_VOICE",
    "فوناج_أرقام_ينومس_رقم_فيتوريس_SMS_VOICE_MMS": "vonage_numbers.enums.NumberFeatures.SMS_VOICE_MMS",
    "فوناج_أرقام_ينومس_رقم_فيتوريس_VOICE": "vonage_numbers.enums.NumberFeatures.VOICE",
    "فوناج_أرقام_ينومس_رقم_فيتوريس_VOICE_MMS": "vonage_numbers.enums.NumberFeatures.VOICE_MMS",
    "فوناج_أرقام_ينومس_رقم_نوع_لاندلين": "vonage_numbers.enums.NumberType.LANDLINE",
    "فوناج_أرقام_ينومس_رقم_نوع_لاندلين_TOLL_FREE": "vonage_numbers.enums.NumberType.LANDLINE_TOLL_FREE",
    "فوناج_أرقام_ينومس_رقم_نوع_موبيل_LVN": "vonage_numbers.enums.NumberType.MOBILE_LVN",
    "فوناج_أرقام_ينومس_فويك_رد_نداء_نوع_SIP": "vonage_numbers.enums.VoiceCallbackType.SIP",
    "فوناج_أرقام_ينومس_فويك_رد_نداء_نوع_TEL": "vonage_numbers.enums.VoiceCallbackType.TEL",
}

IMPORT_MODULES = ['vonage_numbers', 'vonage_numbers.enums', 'vonage_numbers.errors', 'vonage_numbers.number_management', 'vonage_numbers.requests', 'vonage_numbers.responses']
IMPORT_CHECK = r"(?<![\w.])(?:vonage_numbers)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VONAGE_NUMBERS_HELP = [
    "# vonage_numbers - مكتبة vonage_numbers للغة APL",
]

_VONAGE_NUMBERS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _vonage_numbers_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VONAGE_NUMBERS_CONSTS:
        return VONAGE_NUMBERS_CONSTS[word]
    if word in VONAGE_NUMBERS_FUNCS:
        return VONAGE_NUMBERS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VONAGE_NUMBERS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VONAGE_NUMBERS_TOKEN.sub(_vonage_numbers_replace, text)
