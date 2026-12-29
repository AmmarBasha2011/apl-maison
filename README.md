Last updated: 2026-12-04

# مكتبة maison للغة APL

مكتبة maison للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `maison`.

## التثبيت

```
عمار مكتبة تحميل maison
```

أو من داخل مشروعك:

```apl
استورد maison
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `maison`، فلازم تكون متسطبة:

```
pip install maison
```

## الكلمات اللي بتضيفها

**34 عنصراً عربياً** (الدوال: 34، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ميسون_إعداد_بارسير_إعداد_بارسير` | `maison.config_parser.ConfigParser` | دالة |
| `ميسون_إعداد_بارسير_إعداد_بارسير_بارس_إعداد` | `maison.config_parser.ConfigParser.parse_config` | دالة |
| `ميسون_إعداد_بارسير_إعداد_بارسير_ريجيستير_بارسير` | `maison.config_parser.ConfigParser.register_parser` | دالة |
| `ميسون_إعداد_بارسير_بارسير` | `maison.config_parser.Parser` | دالة |
| `ميسون_إعداد_بارسير_بارسير_بارس_إعداد` | `maison.config_parser.Parser.parse_config` | دالة |
| `ميسون_إعداد_فاليداتور_فاليداتور` | `maison.config_validator.Validator` | دالة |
| `ميسون_إعداد_فاليداتور_فاليداتور_فاليدات` | `maison.config_validator.Validator.validate` | دالة |
| `ميسون_إعداد_وسير_إعداد` | `maison.config.UserConfig` | دالة |
| `ميسون_إعداد_وسير_إعداد_فاليدات` | `maison.config.UserConfig.validate` | دالة |
| `ميسون_بارسيرس_بيبروجيكت_بيبروجيكت_بارسير` | `maison.parsers.pyproject.PyprojectParser` | دالة |
| `ميسون_بارسيرس_تومل_تومل_بارسير` | `maison.parsers.toml.TomlParser` | دالة |
| `ميسون_بارسيرس_تومل_تومل_بارسير_بارس_إعداد` | `maison.parsers.toml.TomlParser.parse_config` | دالة |
| `ميسون_بارسيرس_يني_يني_بارسير` | `maison.parsers.ini.IniParser` | دالة |
| `ميسون_بارسيرس_يني_يني_بارسير_بارس_إعداد` | `maison.parsers.ini.IniParser.parse_config` | دالة |
| `ميسون_بروتوكولس_إعداد_بارسير` | `maison.protocols.ConfigParser` | دالة |
| `ميسون_بروتوكولس_إعداد_بارسير_بارس_إعداد` | `maison.protocols.ConfigParser.parse_config` | دالة |
| `ميسون_بروتوكولس_فاليداتور` | `maison.protocols.Validator` | دالة |
| `ميسون_بروتوكولس_فاليداتور_فاليدات` | `maison.protocols.Validator.validate` | دالة |
| `ميسون_بروتوكولس_فيليسيستيم` | `maison.protocols.Filesystem` | دالة |
| `ميسون_بروتوكولس_فيليسيستيم_افتح_ملف` | `maison.protocols.Filesystem.open_file` | دالة |
| `ميسون_بروتوكولس_فيليسيستيم_جلب_ملف_مسار` | `maison.protocols.Filesystem.get_file_path` | دالة |
| `ميسون_بروتوكولس_هل_ستشيما` | `maison.protocols.IsSchema` | دالة |
| `ميسون_بروتوكولس_هل_ستشيما_موديل_فرّغ` | `maison.protocols.IsSchema.model_dump` | دالة |
| `ميسون_ديسك_فيليسيستيم_ديسك_فيليسيستيم` | `maison.disk_filesystem.DiskFilesystem` | دالة |
| `ميسون_ديسك_فيليسيستيم_ديسك_فيليسيستيم_افتح_ملف` | `maison.disk_filesystem.DiskFilesystem.open_file` | دالة |
| `ميسون_ديسك_فيليسيستيم_ديسك_فيليسيستيم_جلب_ملف_مسار` | `maison.disk_filesystem.DiskFilesystem.get_file_path` | دالة |
| `ميسون_سيرفيك_إعداد_سيرفيك` | `maison.service.ConfigService` | دالة |
| `ميسون_سيرفيك_إعداد_سيرفيك_جد_كونفيجس` | `maison.service.ConfigService.find_configs` | دالة |
| `ميسون_سيرفيك_إعداد_سيرفيك_جلب_إعداد_قيم` | `maison.service.ConfigService.get_config_values` | دالة |
| `ميسون_سيرفيك_إعداد_سيرفيك_فاليدات_إعداد` | `maison.service.ConfigService.validate_config` | دالة |
| `ميسون_وتيلس_ديب_ميرج` | `maison.utils.deep_merge` | دالة |
| `ميسون_يرورس_باد_تومل_خطأ` | `maison.errors.BadTomlError` | دالة |
| `ميسون_يرورس_نو_ستشيما_خطأ` | `maison.errors.NoSchemaError` | دالة |
| `ميسون_يرورس_ونسوبورتيد_إعداد_خطأ` | `maison.errors.UnsupportedConfigError` | دالة |
