"""مولّد تلقائياً — مكتبة abstract_bots لـ APL.

مكتبة abstract_bots للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية abstract_bots، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ABSTRACT_BOTS_FUNCS = {
    "مكتبة_بريك_فونكتيونس_2_برينت_توكين_امت": "abstract_bots.price_functions2.print_token_amt",
    "مكتبة_بريك_فونكتيونس_2_جلب_بريسيس": "abstract_bots.price_functions2.get_prices",
    "مكتبة_بريك_فونكتيونس_2_جلب_بريك_يف_افاليابل": "abstract_bots.price_functions2.get_price_if_avaliable",
    "مكتبة_بريك_فونكتيونس_2_جلب_بلوك_وقت": "abstract_bots.price_functions2.get_block_time",
    "مكتبة_بريك_فونكتيونس_2_جلب_بلوك_وقت_بيانات": "abstract_bots.price_functions2.get_block_time_data",
    "مكتبة_بريك_فونكتيونس_2_جلب_توكين": "abstract_bots.price_functions2.get_token",
    "مكتبة_بريك_فونكتيونس_2_جلب_سوبلي_فروم_راو": "abstract_bots.price_functions2.get_supply_from_raw",
    "مكتبة_بريك_فونكتيونس_2_جلب_سيجناتور_بريك": "abstract_bots.price_functions2.get_signature_price",
    "مكتبة_بريك_فونكتيونس_2_جلب_مينت": "abstract_bots.price_functions2.get_mint",
    "مكتبة_بريك_فونكتيونس_2_جلب_ناميس": "abstract_bots.price_functions2.get_names",
    "مكتبة_بريك_فونكتيونس_2_جلب_وسد_بريك": "abstract_bots.price_functions2.get_usd_price",
    "مكتبة_بريك_فونكتيونس_2_هل_ويثين_مدى": "abstract_bots.price_functions2.is_within_range",
    "مكتبة_بوت_فونكتيونس_أسّي": "abstract_bots.bot_functions.exponential",
    "مكتبة_بوت_فونكتيونس_أضف_يت": "abstract_bots.bot_functions.add_it",
    "مكتبة_بوت_فونكتيونس_جلب_إنشاء_بيانات": "abstract_bots.bot_functions.get_create_data",
    "مكتبة_بوت_فونكتيونس_جلب_ارجس_سيند_ارجس": "abstract_bots.bot_functions.get_args_send_args",
    "مكتبة_بوت_فونكتيونس_جلب_اماونت_قاموس": "abstract_bots.bot_functions.get_amount_dict",
    "مكتبة_بوت_فونكتيونس_جلب_بيانات": "abstract_bots.bot_functions.get_data",
    "مكتبة_بوت_فونكتيونس_جلب_بيرسينتاج": "abstract_bots.bot_functions.get_percentage",
    "مكتبة_بوت_فونكتيونس_جلب_سيميتريك_فرق": "abstract_bots.bot_functions.get_symetric_difference",
    "مكتبة_بوت_فونكتيونس_جلب_كل_مفاتيح": "abstract_bots.bot_functions.get_all_keys",
    "مكتبة_بوت_فونكتيونس_حمّل_جسون_بيانات": "abstract_bots.bot_functions.load_json_data",
    "مكتبة_بوت_فونكتيونس_ديفيد_يت": "abstract_bots.bot_functions.divide_it",
    "مكتبة_بوت_فونكتيونس_ريتورن_0": "abstract_bots.bot_functions.return_0",
    "مكتبة_بوت_فونكتيونس_ساف_جسون_لودس": "abstract_bots.bot_functions.safe_json_loads",
    "مكتبة_بوت_فونكتيونس_ساف_جلب": "abstract_bots.bot_functions.safe_get",
    "مكتبة_بوت_فونكتيونس_ساف_ساف_ملف": "abstract_bots.bot_functions.safe_save_file",
    "مكتبة_بوت_فونكتيونس_ساف_قائمة": "abstract_bots.bot_functions.safe_list",
    "مكتبة_بوت_فونكتيونس_سيرياليز_كل_ادريسيس": "abstract_bots.bot_functions.serialize_all_addresses",
    "مكتبة_بوت_فونكتيونس_سيكور_احذف": "abstract_bots.bot_functions.secure_delete",
    "مكتبة_بوت_فونكتيونس_قائمة_ضبط": "abstract_bots.bot_functions.list_set",
    "مكتبة_بوت_فونكتيونس_ماك_ديريكتوري": "abstract_bots.bot_functions.make_directory",
    "مكتبة_بوت_فونكتيونس_موف_ملف": "abstract_bots.bot_functions.move_file",
    "مكتبة_بوت_فونكتيونس_مولتيبلي_يت": "abstract_bots.bot_functions.multiply_it",
    "مكتبة_بوت_فونكتيونس_نص_لوير": "abstract_bots.bot_functions.str_lower",
    "مكتبة_بوت_فونكتيونس_نورماليز_ادريس": "abstract_bots.bot_functions.normalize_address",
    "مكتبة_بوت_فونكتيونس_نورماليز_كل_ادريسيس": "abstract_bots.bot_functions.normalize_all_addresses",
    "مكتبة_بوت_فونكتيونس_هل_رقم": "abstract_bots.bot_functions.is_number",
    "مكتبة_بوت_فونكتيونس_يف_سينجل_وبج": "abstract_bots.bot_functions.if_single_obj",
    "مكتبة_بوت_فونكتيونس_يكسب_يت": "abstract_bots.bot_functions.exp_it",
    "مكتبة_تكسن_فونكتيونس_إنشاء_توكين_تكسنس": "abstract_bots.txn_functions.create_token_txns",
    "مكتبة_تكسن_فونكتيونس_بارس_بول_بيانات": "abstract_bots.txn_functions.parse_pool_data",
    "مكتبة_تكسن_فونكتيونس_جلب_اكاونت_مفاتيح": "abstract_bots.txn_functions.get_account_keys",
    "مكتبة_تكسن_فونكتيونس_جلب_اكت_فهرس": "abstract_bots.txn_functions.get_acct_index",
    "مكتبة_تكسن_فونكتيونس_جلب_اماونت_قاموس": "abstract_bots.txn_functions.get_amount_dict",
    "مكتبة_تكسن_فونكتيونس_جلب_سولانا_بالانسيس": "abstract_bots.txn_functions.get_solana_balances",
    "مكتبة_تكسن_فونكتيونس_جلب_كل_تكسنس": "abstract_bots.txn_functions.get_all_txns",
    "مكتبة_تكسن_فونكتيونس_سيرتش_فور_اكاونت_فهرس": "abstract_bots.txn_functions.search_for_account_index",
    "مكتبة_تكسن_فونكتيونس_كالكولات_تشانج": "abstract_bots.txn_functions.calculate_change",
    "مكتبة_مجرد_بوتس_أسّي": "abstract_bots.abstract_bots.exponential",
    "مكتبة_مجرد_بوتس_أضف_يت": "abstract_bots.abstract_bots.add_it",
    "مكتبة_مجرد_بوتس_جلب_إنشاء_بيانات": "abstract_bots.abstract_bots.get_create_data",
    "مكتبة_مجرد_بوتس_جلب_ارجس_سيند_ارجس": "abstract_bots.abstract_bots.get_args_send_args",
    "مكتبة_مجرد_بوتس_جلب_اماونت_قاموس": "abstract_bots.abstract_bots.get_amount_dict",
    "مكتبة_مجرد_بوتس_جلب_بيانات": "abstract_bots.abstract_bots.get_data",
    "مكتبة_مجرد_بوتس_جلب_بيرسينتاج": "abstract_bots.abstract_bots.get_percentage",
    "مكتبة_مجرد_بوتس_جلب_سيميتريك_فرق": "abstract_bots.abstract_bots.get_symetric_difference",
    "مكتبة_مجرد_بوتس_جلب_كل_مفاتيح": "abstract_bots.abstract_bots.get_all_keys",
    "مكتبة_مجرد_بوتس_حمّل_جسون_بيانات": "abstract_bots.abstract_bots.load_json_data",
    "مكتبة_مجرد_بوتس_ديفيد_يت": "abstract_bots.abstract_bots.divide_it",
    "مكتبة_مجرد_بوتس_ريتورن_0": "abstract_bots.abstract_bots.return_0",
    "مكتبة_مجرد_بوتس_ساف_جسون_لودس": "abstract_bots.abstract_bots.safe_json_loads",
    "مكتبة_مجرد_بوتس_ساف_جلب": "abstract_bots.abstract_bots.safe_get",
    "مكتبة_مجرد_بوتس_ساف_قائمة": "abstract_bots.abstract_bots.safe_list",
    "مكتبة_مجرد_بوتس_سيرياليز_كل_ادريسيس": "abstract_bots.abstract_bots.serialize_all_addresses",
    "مكتبة_مجرد_بوتس_سيكور_احذف": "abstract_bots.abstract_bots.secure_delete",
    "مكتبة_مجرد_بوتس_قائمة_ضبط": "abstract_bots.abstract_bots.list_set",
    "مكتبة_مجرد_بوتس_ماك_ديريكتوري": "abstract_bots.abstract_bots.make_directory",
    "مكتبة_مجرد_بوتس_موف_ملف": "abstract_bots.abstract_bots.move_file",
    "مكتبة_مجرد_بوتس_مولتيبلي_يت": "abstract_bots.abstract_bots.multiply_it",
    "مكتبة_مجرد_بوتس_نص_لوير": "abstract_bots.abstract_bots.str_lower",
    "مكتبة_مجرد_بوتس_نورماليز_ادريس": "abstract_bots.abstract_bots.normalize_address",
    "مكتبة_مجرد_بوتس_نورماليز_كل_ادريسيس": "abstract_bots.abstract_bots.normalize_all_addresses",
    "مكتبة_مجرد_بوتس_هل_رقم": "abstract_bots.abstract_bots.is_number",
    "مكتبة_مجرد_بوتس_يف_سينجل_وبج": "abstract_bots.abstract_bots.if_single_obj",
    "مكتبة_مجرد_بوتس_يكسب_يت": "abstract_bots.abstract_bots.exp_it",
    "مكتبة_مجرد_ترانساكتيونس_تكسن_ماناجير": "abstract_bots.abstract_transactions.txnManager",
    "مكتبة_مجرد_ترانساكتيونس_تكسن_ماناجير_إنشاء_توكين_تكسنس": "abstract_bots.abstract_transactions.txnManager.create_token_txns",
    "مكتبة_مجرد_ترانساكتيونس_تكسن_ماناجير_جلب_اماونت_قاموس": "abstract_bots.abstract_transactions.txnManager.get_amount_dict",
    "مكتبة_مجرد_ترانساكتيونس_تكسن_ماناجير_جلب_بر_توكين_امنت_قاموس": "abstract_bots.abstract_transactions.txnManager.get_preToken_amnt_dict",
    "مكتبة_مجرد_ترانساكتيونس_تكسن_ماناجير_جلب_بوست_توكين_امنت_قاموس": "abstract_bots.abstract_transactions.txnManager.get_postToken_amnt_dict",
    "مكتبة_مجرد_ترانساكتيونس_تكسن_ماناجير_جلب_فروم_بر_توكين_فهرس": "abstract_bots.abstract_transactions.txnManager.get_from_preToken_index",
    "مكتبة_مجرد_ترانساكتيونس_تكسن_ماناجير_جلب_فروم_بوست_توكين_فهرس": "abstract_bots.abstract_transactions.txnManager.get_from_postToken_index",
    "مكتبة_مجرد_ترانساكتيونس_تكسن_ماناجير_فيسواليز_تكسنس": "abstract_bots.abstract_transactions.txnManager.visualize_txns",
    "مكتبة_مجرد_ترانساكتيونس_جلب_توكين_تكسن_بيانات": "abstract_bots.abstract_transactions.get_token_txn_data",
    "مكتبة_مجرد_ترانساكتيونس_ديسبلي_تكسن_بيانات": "abstract_bots.abstract_transactions.display_txn_data",
    "مكتبة_مجرد_كيبير_حمّل_فروم_بريفات_مفتاح": "abstract_bots.abstract_keypair.load_from_private_key",
    "مكتبة_مجرد_كيبير_حمّل_كيبير_فروم_ملف": "abstract_bots.abstract_keypair.load_keypair_from_file",
}

ABSTRACT_BOTS_CONSTS = {
}

IMPORT_MODULES = ['abstract_bots', 'abstract_bots.abstract_bots', 'abstract_bots.abstract_keypair', 'abstract_bots.abstract_transactions', 'abstract_bots.bot_functions', 'abstract_bots.price_functions2', 'abstract_bots.txn_functions']
IMPORT_CHECK = r"(?<![\w.])(?:abstract_bots)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ABSTRACT_BOTS_HELP = [
    "# abstract_bots - مكتبة abstract_bots للغة APL",
]

_ABSTRACT_BOTS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _abstract_bots_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ABSTRACT_BOTS_CONSTS:
        return ABSTRACT_BOTS_CONSTS[word]
    if word in ABSTRACT_BOTS_FUNCS:
        return ABSTRACT_BOTS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ABSTRACT_BOTS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ABSTRACT_BOTS_TOKEN.sub(_abstract_bots_replace, text)
