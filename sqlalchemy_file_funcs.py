"""مولّد تلقائياً — مكتبة sqlalchemy_file لـ APL.

مكتبة sqlalchemy_file للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sqlalchemy_file، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SQLALCHEMY_FILE_FUNCS = {
    "سقلالتشيمي_ملف_أساس_أساس_ملف": "sqlalchemy_file.base.BaseFile",
    "سقلالتشيمي_ملف_أنواع_ملف_فيلد": "sqlalchemy_file.types.FileField",
    "سقلالتشيمي_ملف_أنواع_ملف_فيلد_بروسيس_بيند_بارام": "sqlalchemy_file.types.FileField.process_bind_param",
    "سقلالتشيمي_ملف_أنواع_ملف_فيلد_بروسيس_نتيجة_قيمة": "sqlalchemy_file.types.FileField.process_result_value",
    "سقلالتشيمي_ملف_أنواع_ملف_فيلد_سيسيون_تراكير": "sqlalchemy_file.types.FileFieldSessionTracker",
    "سقلالتشيمي_ملف_أنواع_ملف_فيلد_سيسيون_تراكير_أضف_جديد_فيليس_إلى_سيسيون": "sqlalchemy_file.types.FileFieldSessionTracker.add_new_files_to_session",
    "سقلالتشيمي_ملف_أنواع_ملف_فيلد_سيسيون_تراكير_أضف_ولد_فيليس_إلى_سيسيون": "sqlalchemy_file.types.FileFieldSessionTracker.add_old_files_to_session",
    "سقلالتشيمي_ملف_أنواع_ملف_فيلد_سيسيون_تراكير_احذف_فيليس": "sqlalchemy_file.types.FileFieldSessionTracker.delete_files",
    "سقلالتشيمي_ملف_أنواع_ملف_فيلد_سيسيون_تراكير_امسح_سيسيون": "sqlalchemy_file.types.FileFieldSessionTracker.clear_session",
    "سقلالتشيمي_ملف_أنواع_ملف_فيلد_سيسيون_تراكير_بريبار_ملف_اتر": "sqlalchemy_file.types.FileFieldSessionTracker.prepare_file_attr",
    "سقلالتشيمي_ملف_أنواع_ملف_فيلد_سيسيون_تراكير_سيتوب": "sqlalchemy_file.types.FileFieldSessionTracker.setup",
    "سقلالتشيمي_ملف_أنواع_ملف_فيلد_سيسيون_تراكير_يكستراكت_فيليس_فروم_هيستوري": "sqlalchemy_file.types.FileFieldSessionTracker.extract_files_from_history",
    "سقلالتشيمي_ملف_أنواع_يماج_فيلد": "sqlalchemy_file.types.ImageField",
    "سقلالتشيمي_ملف_بروسيسورس_بروسيسور": "sqlalchemy_file.processors.Processor",
    "سقلالتشيمي_ملف_بروسيسورس_بروسيسور_بروسيس": "sqlalchemy_file.processors.Processor.process",
    "سقلالتشيمي_ملف_بروسيسورس_ثومبنيل_جينيراتور": "sqlalchemy_file.processors.ThumbnailGenerator",
    "سقلالتشيمي_ملف_بروسيسورس_ثومبنيل_جينيراتور_بروسيس": "sqlalchemy_file.processors.ThumbnailGenerator.process",
    "سقلالتشيمي_ملف_ستوراج_ستوراج_ماناجير": "sqlalchemy_file.storage.StorageManager",
    "سقلالتشيمي_ملف_ستوراج_ستوراج_ماناجير_أضف_ستوراج": "sqlalchemy_file.storage.StorageManager.add_storage",
    "سقلالتشيمي_ملف_ستوراج_ستوراج_ماناجير_احذف_ملف": "sqlalchemy_file.storage.StorageManager.delete_file",
    "سقلالتشيمي_ملف_ستوراج_ستوراج_ماناجير_جلب": "sqlalchemy_file.storage.StorageManager.get",
    "سقلالتشيمي_ملف_ستوراج_ستوراج_ماناجير_جلب_افتراضي": "sqlalchemy_file.storage.StorageManager.get_default",
    "سقلالتشيمي_ملف_ستوراج_ستوراج_ماناجير_جلب_ملف": "sqlalchemy_file.storage.StorageManager.get_file",
    "سقلالتشيمي_ملف_ستوراج_ستوراج_ماناجير_ساف_ملف": "sqlalchemy_file.storage.StorageManager.save_file",
    "سقلالتشيمي_ملف_ستوراج_ستوراج_ماناجير_ضبط_افتراضي": "sqlalchemy_file.storage.StorageManager.set_default",
    "سقلالتشيمي_ملف_ستوريد_ملف_ستوريد_ملف": "sqlalchemy_file.stored_file.StoredFile",
    "سقلالتشيمي_ملف_ستوريد_ملف_ستوريد_ملف_أغلق": "sqlalchemy_file.stored_file.StoredFile.close",
    "سقلالتشيمي_ملف_ستوريد_ملف_ستوريد_ملف_اقرأ": "sqlalchemy_file.stored_file.StoredFile.read",
    "سقلالتشيمي_ملف_ستوريد_ملف_ستوريد_ملف_جلب_كدن_ورل": "sqlalchemy_file.stored_file.StoredFile.get_cdn_url",
    "سقلالتشيمي_ملف_ستوريد_ملف_ستوريد_ملف_ريدابل": "sqlalchemy_file.stored_file.StoredFile.readable",
    "سقلالتشيمي_ملف_ستوريد_ملف_ستوريد_ملف_سيكابل": "sqlalchemy_file.stored_file.StoredFile.seekable",
    "سقلالتشيمي_ملف_ستوريد_ملف_ستوريد_ملف_وريتابل": "sqlalchemy_file.stored_file.StoredFile.writable",
    "سقلالتشيمي_ملف_فاليداتورس_حجم_فاليداتور": "sqlalchemy_file.validators.SizeValidator",
    "سقلالتشيمي_ملف_فاليداتورس_حجم_فاليداتور_بروسيس": "sqlalchemy_file.validators.SizeValidator.process",
    "سقلالتشيمي_ملف_فاليداتورس_فاليداتور": "sqlalchemy_file.validators.Validator",
    "سقلالتشيمي_ملف_فاليداتورس_فاليداتور_بروسيس": "sqlalchemy_file.validators.Validator.process",
    "سقلالتشيمي_ملف_فاليداتورس_كونتينت_نوع_فاليداتور": "sqlalchemy_file.validators.ContentTypeValidator",
    "سقلالتشيمي_ملف_فاليداتورس_كونتينت_نوع_فاليداتور_بروسيس": "sqlalchemy_file.validators.ContentTypeValidator.process",
    "سقلالتشيمي_ملف_فاليداتورس_يماج_فاليداتور": "sqlalchemy_file.validators.ImageValidator",
    "سقلالتشيمي_ملف_فاليداتورس_يماج_فاليداتور_بروسيس": "sqlalchemy_file.validators.ImageValidator.process",
    "سقلالتشيمي_ملف_ملف_ملف": "sqlalchemy_file.file.File",
    "سقلالتشيمي_ملف_ملف_ملف_ابلي_بروسيسورس": "sqlalchemy_file.file.File.apply_processors",
    "سقلالتشيمي_ملف_ملف_ملف_ابلي_فاليداتورس": "sqlalchemy_file.file.File.apply_validators",
    "سقلالتشيمي_ملف_ملف_ملف_ديكود": "sqlalchemy_file.file.File.decode",
    "سقلالتشيمي_ملف_ملف_ملف_ساف_إلى_ستوراج": "sqlalchemy_file.file.File.save_to_storage",
    "سقلالتشيمي_ملف_ملف_ملف_ستور_كونتينت": "sqlalchemy_file.file.File.store_content",
    "سقلالتشيمي_ملف_ملف_ملف_ينكود": "sqlalchemy_file.file.File.encode",
    "سقلالتشيمي_ملف_موتابل_قائمة_موتابل_قائمة": "sqlalchemy_file.mutable_list.MutableList",
    "سقلالتشيمي_ملف_موتابل_قائمة_موتابل_قائمة_أدرج": "sqlalchemy_file.mutable_list.MutableList.insert",
    "سقلالتشيمي_ملف_موتابل_قائمة_موتابل_قائمة_ألحق": "sqlalchemy_file.mutable_list.MutableList.append",
    "سقلالتشيمي_ملف_موتابل_قائمة_موتابل_قائمة_احذف": "sqlalchemy_file.mutable_list.MutableList.remove",
    "سقلالتشيمي_ملف_موتابل_قائمة_موتابل_قائمة_اسحب": "sqlalchemy_file.mutable_list.MutableList.pop",
    "سقلالتشيمي_ملف_موتابل_قائمة_موتابل_قائمة_اعكس": "sqlalchemy_file.mutable_list.MutableList.reverse",
    "سقلالتشيمي_ملف_موتابل_قائمة_موتابل_قائمة_امسح": "sqlalchemy_file.mutable_list.MutableList.clear",
    "سقلالتشيمي_ملف_موتابل_قائمة_موتابل_قائمة_رتّب": "sqlalchemy_file.mutable_list.MutableList.sort",
    "سقلالتشيمي_ملف_موتابل_قائمة_موتابل_قائمة_كويرك": "sqlalchemy_file.mutable_list.MutableList.coerce",
    "سقلالتشيمي_ملف_موتابل_قائمة_موتابل_قائمة_مدّد": "sqlalchemy_file.mutable_list.MutableList.extend",
    "سقلالتشيمي_ملف_هيلبيرس_جلب_فيلينام_فروم_فيليوب": "sqlalchemy_file.helpers.get_filename_from_fileob",
    "سقلالتشيمي_ملف_هيلبيرس_جلب_كونتينت_حجم_فروم_فيليوبج": "sqlalchemy_file.helpers.get_content_size_from_fileobj",
    "سقلالتشيمي_ملف_هيلبيرس_جلب_كونتينت_فروم_ملف_وبج": "sqlalchemy_file.helpers.get_content_from_file_obj",
    "سقلالتشيمي_ملف_هيلبيرس_جلب_كونتينت_نوع_فروم_فيليوبج": "sqlalchemy_file.helpers.get_content_type_from_fileobj",
    "سقلالتشيمي_ملف_هيلبيرس_جلب_ميتاداتا_ملف_وبج": "sqlalchemy_file.helpers.get_metadata_file_obj",
    "سقلالتشيمي_ملف_هيلبيرس_فلاتماب": "sqlalchemy_file.helpers.flatmap",
    "سقلالتشيمي_ملف_هيلبيرس_كونفيرت_حجم": "sqlalchemy_file.helpers.convert_size",
    "سقلالتشيمي_ملف_يكسيبتيونس_اسبيكت_راتيو_فاليداتيون_خطأ": "sqlalchemy_file.exceptions.AspectRatioValidationError",
    "سقلالتشيمي_ملف_يكسيبتيونس_حجم_فاليداتيون_خطأ": "sqlalchemy_file.exceptions.SizeValidationError",
    "سقلالتشيمي_ملف_يكسيبتيونس_ديمينسيون_فاليداتيون_خطأ": "sqlalchemy_file.exceptions.DimensionValidationError",
    "سقلالتشيمي_ملف_يكسيبتيونس_فاليداتيون_خطأ": "sqlalchemy_file.exceptions.ValidationError",
    "سقلالتشيمي_ملف_يكسيبتيونس_كونتينت_نوع_فاليداتيون_خطأ": "sqlalchemy_file.exceptions.ContentTypeValidationError",
    "سقلالتشيمي_ملف_يكسيبتيونس_ينفاليد_يماج_خطأ": "sqlalchemy_file.exceptions.InvalidImageError",
}

SQLALCHEMY_FILE_CONSTS = {
    "سقلالتشيمي_ملف_بروسيسورس_TYPE_تشيكينج": "sqlalchemy_file.processors.TYPE_CHECKING",
    "سقلالتشيمي_ملف_بروسيسورس_ينميموري_حجم_ملف": "sqlalchemy_file.processors.INMEMORY_FILESIZE",
    "سقلالتشيمي_ملف_ستوراج_LOCAL_ستوراج_دريفير_NAME": "sqlalchemy_file.storage.LOCAL_STORAGE_DRIVER_NAME",
    "سقلالتشيمي_ملف_ستوريد_ملف_LOCAL_ستوراج_دريفير_NAME": "sqlalchemy_file.stored_file.LOCAL_STORAGE_DRIVER_NAME",
    "سقلالتشيمي_ملف_فاليداتورس_TYPE_تشيكينج": "sqlalchemy_file.validators.TYPE_CHECKING",
    "سقلالتشيمي_ملف_هيلبيرس_LOCAL_ستوراج_دريفير_NAME": "sqlalchemy_file.helpers.LOCAL_STORAGE_DRIVER_NAME",
    "سقلالتشيمي_ملف_هيلبيرس_ينميموري_حجم_ملف": "sqlalchemy_file.helpers.INMEMORY_FILESIZE",
}

IMPORT_MODULES = ['sqlalchemy_file', 'sqlalchemy_file.base', 'sqlalchemy_file.exceptions', 'sqlalchemy_file.file', 'sqlalchemy_file.helpers', 'sqlalchemy_file.mutable_list', 'sqlalchemy_file.processors', 'sqlalchemy_file.storage', 'sqlalchemy_file.stored_file', 'sqlalchemy_file.types', 'sqlalchemy_file.validators']
IMPORT_CHECK = r"(?<![\w.])(?:sqlalchemy_file)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SQLALCHEMY_FILE_HELP = [
    "# sqlalchemy_file - مكتبة sqlalchemy_file للغة APL",
]

_SQLALCHEMY_FILE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sqlalchemy_file_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SQLALCHEMY_FILE_CONSTS:
        return SQLALCHEMY_FILE_CONSTS[word]
    if word in SQLALCHEMY_FILE_FUNCS:
        return SQLALCHEMY_FILE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SQLALCHEMY_FILE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SQLALCHEMY_FILE_TOKEN.sub(_sqlalchemy_file_replace, text)
