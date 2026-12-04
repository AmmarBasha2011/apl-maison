"""مولّد تلقائياً — مكتبة maison لـ APL.

مكتبة maison للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية maison، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MAISON_FUNCS = {
    "ميسون_إعداد_بارسير_إعداد_بارسير": "maison.config_parser.ConfigParser",
    "ميسون_إعداد_بارسير_إعداد_بارسير_بارس_إعداد": "maison.config_parser.ConfigParser.parse_config",
    "ميسون_إعداد_بارسير_إعداد_بارسير_ريجيستير_بارسير": "maison.config_parser.ConfigParser.register_parser",
    "ميسون_إعداد_بارسير_بارسير": "maison.config_parser.Parser",
    "ميسون_إعداد_بارسير_بارسير_بارس_إعداد": "maison.config_parser.Parser.parse_config",
    "ميسون_إعداد_فاليداتور_فاليداتور": "maison.config_validator.Validator",
    "ميسون_إعداد_فاليداتور_فاليداتور_فاليدات": "maison.config_validator.Validator.validate",
    "ميسون_إعداد_وسير_إعداد": "maison.config.UserConfig",
    "ميسون_إعداد_وسير_إعداد_فاليدات": "maison.config.UserConfig.validate",
    "ميسون_بارسيرس_بيبروجيكت_بيبروجيكت_بارسير": "maison.parsers.pyproject.PyprojectParser",
    "ميسون_بارسيرس_تومل_تومل_بارسير": "maison.parsers.toml.TomlParser",
    "ميسون_بارسيرس_تومل_تومل_بارسير_بارس_إعداد": "maison.parsers.toml.TomlParser.parse_config",
    "ميسون_بارسيرس_يني_يني_بارسير": "maison.parsers.ini.IniParser",
    "ميسون_بارسيرس_يني_يني_بارسير_بارس_إعداد": "maison.parsers.ini.IniParser.parse_config",
    "ميسون_بروتوكولس_إعداد_بارسير": "maison.protocols.ConfigParser",
    "ميسون_بروتوكولس_إعداد_بارسير_بارس_إعداد": "maison.protocols.ConfigParser.parse_config",
    "ميسون_بروتوكولس_فاليداتور": "maison.protocols.Validator",
    "ميسون_بروتوكولس_فاليداتور_فاليدات": "maison.protocols.Validator.validate",
    "ميسون_بروتوكولس_فيليسيستيم": "maison.protocols.Filesystem",
    "ميسون_بروتوكولس_فيليسيستيم_افتح_ملف": "maison.protocols.Filesystem.open_file",
    "ميسون_بروتوكولس_فيليسيستيم_جلب_ملف_مسار": "maison.protocols.Filesystem.get_file_path",
    "ميسون_بروتوكولس_هل_ستشيما": "maison.protocols.IsSchema",
    "ميسون_بروتوكولس_هل_ستشيما_موديل_فرّغ": "maison.protocols.IsSchema.model_dump",
    "ميسون_ديسك_فيليسيستيم_ديسك_فيليسيستيم": "maison.disk_filesystem.DiskFilesystem",
    "ميسون_ديسك_فيليسيستيم_ديسك_فيليسيستيم_افتح_ملف": "maison.disk_filesystem.DiskFilesystem.open_file",
    "ميسون_ديسك_فيليسيستيم_ديسك_فيليسيستيم_جلب_ملف_مسار": "maison.disk_filesystem.DiskFilesystem.get_file_path",
    "ميسون_سيرفيك_إعداد_سيرفيك": "maison.service.ConfigService",
    "ميسون_سيرفيك_إعداد_سيرفيك_جد_كونفيجس": "maison.service.ConfigService.find_configs",
    "ميسون_سيرفيك_إعداد_سيرفيك_جلب_إعداد_قيم": "maison.service.ConfigService.get_config_values",
    "ميسون_سيرفيك_إعداد_سيرفيك_فاليدات_إعداد": "maison.service.ConfigService.validate_config",
    "ميسون_وتيلس_ديب_ميرج": "maison.utils.deep_merge",
    "ميسون_يرورس_باد_تومل_خطأ": "maison.errors.BadTomlError",
    "ميسون_يرورس_نو_ستشيما_خطأ": "maison.errors.NoSchemaError",
    "ميسون_يرورس_ونسوبورتيد_إعداد_خطأ": "maison.errors.UnsupportedConfigError",
}

MAISON_CONSTS = {
}

IMPORT_MODULES = ['maison', 'maison.config', 'maison.config_parser', 'maison.config_validator', 'maison.disk_filesystem', 'maison.errors', 'maison.parsers.ini', 'maison.parsers.pyproject', 'maison.parsers.toml', 'maison.protocols', 'maison.service', 'maison.utils']
IMPORT_CHECK = r"(?<![\w.])(?:maison)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MAISON_HELP = [
    "# maison - مكتبة maison للغة APL",
]

_MAISON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _maison_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MAISON_CONSTS:
        return MAISON_CONSTS[word]
    if word in MAISON_FUNCS:
        return MAISON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MAISON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MAISON_TOKEN.sub(_maison_replace, text)
