"""مولّد تلقائياً — مكتبة iflow_mcp_cursortouch_android_mcp لـ APL.

مكتبة android_mcp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية android_mcp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IFLOW_MCP_CURSORTOUCH_ANDROID_MCP_FUNCS = {
    "اندرويد_مكب_تري_سيرفيك_تري": "android_mcp.tree.service.Tree",
    "اندرويد_مكب_تري_سيرفيك_تري_انوتاتيد_سكرينشوت": "android_mcp.tree.service.Tree.annotated_screenshot",
    "اندرويد_مكب_تري_سيرفيك_تري_جلب_حالة": "android_mcp.tree.service.Tree.get_state",
    "اندرويد_مكب_تري_سيرفيك_تري_جلب_يليمينت_اسم": "android_mcp.tree.service.Tree.get_element_name",
    "اندرويد_مكب_تري_سيرفيك_تري_جلب_يليمينت_تري": "android_mcp.tree.service.Tree.get_element_tree",
    "اندرويد_مكب_تري_سيرفيك_تري_جلب_ينتيراكتيف_يليمينتس": "android_mcp.tree.service.Tree.get_interactive_elements",
    "اندرويد_مكب_تري_سيرفيك_تري_هل_ينتيراكتيف": "android_mcp.tree.service.Tree.is_interactive",
    "اندرويد_مكب_تري_عروض_باوندينج_بوكس": "android_mcp.tree.views.BoundingBox",
    "اندرويد_مكب_تري_عروض_باوندينج_بوكس_إلى_نص": "android_mcp.tree.views.BoundingBox.to_string",
    "اندرويد_مكب_تري_عروض_تري_حالة": "android_mcp.tree.views.TreeState",
    "اندرويد_مكب_تري_عروض_تري_حالة_إلى_نص": "android_mcp.tree.views.TreeState.to_string",
    "اندرويد_مكب_تري_عروض_سينتير_كورد": "android_mcp.tree.views.CenterCord",
    "اندرويد_مكب_تري_عروض_سينتير_كورد_إلى_نص": "android_mcp.tree.views.CenterCord.to_string",
    "اندرويد_مكب_تري_عروض_يليمينت_نود": "android_mcp.tree.views.ElementNode",
    "اندرويد_مكب_تري_وتيلس_جلب_سينتير_كورديناتيس": "android_mcp.tree.utils.get_center_cordinates",
    "اندرويد_مكب_تري_وتيلس_يكستراكت_كورديناتيس": "android_mcp.tree.utils.extract_cordinates",
    "اندرويد_مكب_موبيل_سيرفيك_موبيل": "android_mcp.mobile.service.Mobile",
    "اندرويد_مكب_موبيل_سيرفيك_موبيل_اس_أساس_64": "android_mcp.mobile.service.Mobile.as_base64",
    "اندرويد_مكب_موبيل_سيرفيك_موبيل_جلب_حالة": "android_mcp.mobile.service.Mobile.get_state",
    "اندرويد_مكب_موبيل_سيرفيك_موبيل_جلب_ديفيك": "android_mcp.mobile.service.Mobile.get_device",
    "اندرويد_مكب_موبيل_سيرفيك_موبيل_جلب_سكرينشوت": "android_mcp.mobile.service.Mobile.get_screenshot",
    "اندرويد_مكب_موبيل_سيرفيك_موبيل_سكرينشوت_ين_بايتات": "android_mcp.mobile.service.Mobile.screenshot_in_bytes",
    "اندرويد_مكب_موبيل_سيرفيك_موبيل_كوانتيزيد_سكرينشوت": "android_mcp.mobile.service.Mobile.quantized_screenshot",
    "اندرويد_مكب_موبيل_عروض_اب": "android_mcp.mobile.views.App",
    "اندرويد_مكب_موبيل_عروض_موبيل_حالة": "android_mcp.mobile.views.MobileState",
}

IFLOW_MCP_CURSORTOUCH_ANDROID_MCP_CONSTS = {
    "اندرويد_مكب_تري_سيرفيك_TYPE_تشيكينج": "android_mcp.tree.service.TYPE_CHECKING",
}

IMPORT_MODULES = ['android_mcp', 'android_mcp.mobile.service', 'android_mcp.mobile.views', 'android_mcp.tree.service', 'android_mcp.tree.utils', 'android_mcp.tree.views']
IMPORT_CHECK = r"(?<![\w.])(?:android_mcp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IFLOW_MCP_CURSORTOUCH_ANDROID_MCP_HELP = [
    "# iflow_mcp_cursortouch_android_mcp - مكتبة android_mcp للغة APL",
]

_IFLOW_MCP_CURSORTOUCH_ANDROID_MCP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _iflow_mcp_cursortouch_android_mcp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IFLOW_MCP_CURSORTOUCH_ANDROID_MCP_CONSTS:
        return IFLOW_MCP_CURSORTOUCH_ANDROID_MCP_CONSTS[word]
    if word in IFLOW_MCP_CURSORTOUCH_ANDROID_MCP_FUNCS:
        return IFLOW_MCP_CURSORTOUCH_ANDROID_MCP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IFLOW_MCP_CURSORTOUCH_ANDROID_MCP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IFLOW_MCP_CURSORTOUCH_ANDROID_MCP_TOKEN.sub(_iflow_mcp_cursortouch_android_mcp_replace, text)
