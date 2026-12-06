"""مولّد تلقائياً — مكتبة hecdss لـ APL.

مكتبة hecdss للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية hecdss، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HECDSS_FUNCS = {
    "هيكدس_اري_كونتينير_اري_كونتينير": "hecdss.array_container.ArrayContainer",
    "هيكدس_اري_كونتينير_اري_كونتينير_إنشاء_اري_كونتينير": "hecdss.array_container.ArrayContainer.create_array_container",
    "هيكدس_بيريد_بيانات_بيريد_بيانات": "hecdss.paired_data.PairedData",
    "هيكدس_بيريد_بيانات_بيريد_بيانات_إلى_كسف": "hecdss.paired_data.PairedData.to_csv",
    "هيكدس_بيريد_بيانات_بيريد_بيانات_إنشاء": "hecdss.paired_data.PairedData.create",
    "هيكدس_بيريد_بيانات_بيريد_بيانات_اقرأ_كسف": "hecdss.paired_data.PairedData.read_csv",
    "هيكدس_بيريد_بيانات_بيريد_بيانات_كورف_عدد": "hecdss.paired_data.PairedData.curve_count",
    "هيكدس_جريديد_بيانات_جريديد_بيانات": "hecdss.gridded_data.GriddedData",
    "هيكدس_جريديد_بيانات_جريديد_بيانات_إنشاء": "hecdss.gridded_data.GriddedData.create",
    "هيكدس_جريديد_بيانات_جريديد_بيانات_حدّث_جريد_معلومات": "hecdss.gridded_data.GriddedData.update_grid_info",
    "هيكدس_جريديد_بيانات_جريديد_بيانات_مدى_حد_تابل": "hecdss.gridded_data.GriddedData.range_limit_table",
    "هيكدس_داتيكونفيرتير_تاريخ_كونفيرتير": "hecdss.dateconverter.DateConverter",
    "هيكدس_داتيكونفيرتير_تاريخ_كونفيرتير_تاريخ_تيميس_فروم_جوليان_اري": "hecdss.dateconverter.DateConverter.date_times_from_julian_array",
    "هيكدس_داتيكونفيرتير_تاريخ_كونفيرتير_تاريخ_وقت_فروم_جوليان_ثانية": "hecdss.dateconverter.DateConverter.date_time_from_julian_second",
    "هيكدس_داتيكونفيرتير_تاريخ_كونفيرتير_تاريخ_ووقت_فروم_دس_تاريخ_ووقت_نص": "hecdss.dateconverter.DateConverter.datetime_from_dss_datetime_string",
    "هيكدس_داتيكونفيرتير_تاريخ_كونفيرتير_جوليان_اري_فروم_تاريخ_تيميس": "hecdss.dateconverter.DateConverter.julian_array_from_date_times",
    "هيكدس_داتيكونفيرتير_تاريخ_كونفيرتير_دس_تاريخ_ووقت_سترينجس_فروم_تاريخ_ووقت": "hecdss.dateconverter.DateConverter.dss_datetime_strings_from_datetime",
    "هيكدس_داتيكونفيرتير_تاريخ_كونفيرتير_سيك_إلى_ينتيرفال_نص": "hecdss.dateconverter.DateConverter.sec_to_intervalString",
    "هيكدس_داتيكونفيرتير_تاريخ_كونفيرتير_ينتيرفال_نص_إلى_سيك": "hecdss.dateconverter.DateConverter.intervalString_to_sec",
    "هيكدس_دس_كسف_بيريد_بيانات_إلى_كسف": "hecdss.dss_csv.paired_data_to_csv",
    "هيكدس_دس_كسف_بيريد_بيانات_اقرأ_كسف": "hecdss.dss_csv.paired_data_read_csv",
    "هيكدس_دس_كسف_تيميسيريس_إلى_كسف": "hecdss.dss_csv.timeseries_to_csv",
    "هيكدس_دس_كسف_تيميسيريس_اقرأ_كسف": "hecdss.dss_csv.timeseries_read_csv",
    "هيكدس_دس_نوع_دس_نوع": "hecdss.dss_type.DssType",
    "هيكدس_دسباث_دس_مسار": "hecdss.dsspath.DssPath",
    "هيكدس_دسباث_دس_مسار_برينت": "hecdss.dsspath.DssPath.print",
    "هيكدس_دسباث_دس_مسار_مسار_إلى_قاموس": "hecdss.dsspath.DssPath.path_to_dict",
    "هيكدس_دسباث_دس_مسار_مسار_لوكاتيون_معلومات": "hecdss.dsspath.DssPath.path_location_info",
    "هيكدس_دسباث_دس_مسار_مسار_ويثاوت_تاريخ": "hecdss.dsspath.DssPath.path_without_date",
    "هيكدس_دسباث_دس_مسار_هل_وقت_سيريس": "hecdss.dsspath.DssPath.is_time_series",
    "هيكدس_دونلود_هيكدس_دونلود_اند_فك_الضم": "hecdss.download_hecdss.download_and_unzip",
    "هيكدس_ريجولار_تيميسيريس_ريجولار_وقت_سيريس": "hecdss.regular_timeseries.RegularTimeSeries",
    "هيكدس_ريجولار_تيميسيريس_ريجولار_وقت_سيريس_أضف_بيانات_بوينت": "hecdss.regular_timeseries.RegularTimeSeries.add_data_point",
    "هيكدس_ريجولار_تيميسيريس_ريجولار_وقت_سيريس_إلى_كسف": "hecdss.regular_timeseries.RegularTimeSeries.to_csv",
    "هيكدس_ريجولار_تيميسيريس_ريجولار_وقت_سيريس_إنشاء": "hecdss.regular_timeseries.RegularTimeSeries.create",
    "هيكدس_ريجولار_تيميسيريس_ريجولار_وقت_سيريس_اقرأ_كسف": "hecdss.regular_timeseries.RegularTimeSeries.read_csv",
    "هيكدس_ريجولار_تيميسيريس_ريجولار_وقت_سيريس_برينت_إلى_كونسول": "hecdss.regular_timeseries.RegularTimeSeries.print_to_console",
    "هيكدس_ريجولار_تيميسيريس_ريجولار_وقت_سيريس_جلب_داتيس": "hecdss.regular_timeseries.RegularTimeSeries.get_dates",
    "هيكدس_ريجولار_تيميسيريس_ريجولار_وقت_سيريس_جلب_طول": "hecdss.regular_timeseries.RegularTimeSeries.get_length",
    "هيكدس_ريجولار_تيميسيريس_ريجولار_وقت_سيريس_جلب_قيم": "hecdss.regular_timeseries.RegularTimeSeries.get_values",
    "هيكدس_ريجولار_تيميسيريس_ريجولار_وقت_سيريس_جلب_قيمة_عند": "hecdss.regular_timeseries.RegularTimeSeries.get_value_at",
    "هيكدس_ريكورد_نوع_ريكورد_نوع": "hecdss.record_type.RecordType",
    "هيكدس_ريكورد_نوع_ريكورد_نوع_ريكورد_نوع_فروم_صحيح": "hecdss.record_type.RecordType.RecordTypeFromInt",
    "هيكدس_كاتالوج_كاتالوج": "hecdss.catalog.Catalog",
    "هيكدس_كاتالوج_كاتالوج_برينت": "hecdss.catalog.Catalog.print",
    "هيكدس_كاتالوج_كاتالوج_جلب_ريكورد_نوع": "hecdss.catalog.Catalog.get_record_type",
    "هيكدس_كومس_وتيليتي_كومس_وتيليتي": "hecdss.cwms_utility.CwmsUtility",
    "هيكدس_كومس_وتيليتي_كومس_وتيليتي_باثنام_إلى_كومس_تسيد": "hecdss.cwms_utility.CwmsUtility.pathname_to_cwms_tsid",
    "هيكدس_كومس_وتيليتي_كومس_وتيليتي_جلب_كومس_باراميتير_نوع": "hecdss.cwms_utility.CwmsUtility.get_cwms_parameter_type",
    "هيكدس_كومس_وتيليتي_كومس_وتيليتي_دس_بيانات_نوع_فروم_كومس_تسيد": "hecdss.cwms_utility.CwmsUtility.dss_data_type_from_cwms_tsid",
    "هيكدس_كومس_وتيليتي_كومس_وتيليتي_ريجولار_وقت_سيريس_إلى_جسون": "hecdss.cwms_utility.CwmsUtility.regular_time_series_to_json",
    "هيكدس_كومس_وتيليتي_كومس_وتيليتي_كومس_إلى_ريجولار_تيميسيريس": "hecdss.cwms_utility.CwmsUtility.cwms_to_regular_timeseries",
    "هيكدس_كومس_وتيليتي_كومس_وتيليتي_كومس_تس_يد_إلى_دس_مسار": "hecdss.cwms_utility.CwmsUtility.cwms_ts_id_to_dss_path",
    "هيكدس_لوكاتيون_معلومات_لوكاتيون_معلومات": "hecdss.location_info.LocationInfo",
    "هيكدس_لوكاتيون_معلومات_لوكاتيون_معلومات_إنشاء": "hecdss.location_info.LocationInfo.create",
    "هيكدس_نص_نص": "hecdss.text.Text",
    "هيكدس_نص_نص_إنشاء": "hecdss.text.Text.create",
    "هيكدس_هيكدس_هيك_دس": "hecdss.hecdss.HecDss",
    "هيكدس_هيكدس_هيك_دس_أغلق": "hecdss.hecdss.HecDss.close",
    "هيكدس_هيكدس_هيك_دس_احذف": "hecdss.hecdss.HecDss.delete",
    "هيكدس_هيكدس_هيك_دس_اكتب_بريكومبريسيد_جريد": "hecdss.hecdss.HecDss.writePrecompressedGrid",
    "هيكدس_هيكدس_هيك_دس_بوت": "hecdss.hecdss.HecDss.put",
    "هيكدس_هيكدس_هيك_دس_جلب": "hecdss.hecdss.HecDss.get",
    "هيكدس_هيكدس_هيك_دس_جلب_ريكورد_نوع": "hecdss.hecdss.HecDss.get_record_type",
    "هيكدس_هيكدس_هيك_دس_جلب_كاتالوج": "hecdss.hecdss.HecDss.get_catalog",
    "هيكدس_هيكدس_هيك_دس_ريكورد_عدد": "hecdss.hecdss.HecDss.record_count",
    "هيكدس_هيكدس_هيك_دس_ضبط_جلوبال_ديبوج_ليفيل": "hecdss.hecdss.HecDss.set_global_debug_level",
    "هيكدس_هيكدس_هيك_دس_ضبط_ديبوج_ليفيل": "hecdss.hecdss.HecDss.set_debug_level",
    "هيكدس_يريجولار_تيميسيريس_يريجولار_وقت_سيريس": "hecdss.irregular_timeseries.IrregularTimeSeries",
    "هيكدس_يريجولار_تيميسيريس_يريجولار_وقت_سيريس_أضف_بيانات_بوينت": "hecdss.irregular_timeseries.IrregularTimeSeries.add_data_point",
    "هيكدس_يريجولار_تيميسيريس_يريجولار_وقت_سيريس_إلى_كسف": "hecdss.irregular_timeseries.IrregularTimeSeries.to_csv",
    "هيكدس_يريجولار_تيميسيريس_يريجولار_وقت_سيريس_إنشاء": "hecdss.irregular_timeseries.IrregularTimeSeries.create",
    "هيكدس_يريجولار_تيميسيريس_يريجولار_وقت_سيريس_اقرأ_كسف": "hecdss.irregular_timeseries.IrregularTimeSeries.read_csv",
    "هيكدس_يريجولار_تيميسيريس_يريجولار_وقت_سيريس_برينت_إلى_كونسول": "hecdss.irregular_timeseries.IrregularTimeSeries.print_to_console",
    "هيكدس_يريجولار_تيميسيريس_يريجولار_وقت_سيريس_جلب_داتيس": "hecdss.irregular_timeseries.IrregularTimeSeries.get_dates",
    "هيكدس_يريجولار_تيميسيريس_يريجولار_وقت_سيريس_جلب_طول": "hecdss.irregular_timeseries.IrregularTimeSeries.get_length",
    "هيكدس_يريجولار_تيميسيريس_يريجولار_وقت_سيريس_جلب_قيم": "hecdss.irregular_timeseries.IrregularTimeSeries.get_values",
    "هيكدس_يريجولار_تيميسيريس_يريجولار_وقت_سيريس_جلب_قيمة_عند": "hecdss.irregular_timeseries.IrregularTimeSeries.get_value_at",
}

HECDSS_CONSTS = {
    "هيكدس_جريديد_بيانات_NULL_INT": "hecdss.gridded_data.NULL_INT",
    "هيكدس_دس_كسف_ROUND_بريسيسيون": "hecdss.dss_csv.ROUND_PRECISION",
    "هيكدس_هيكدس_DSS_ونديفينيد_VALUE": "hecdss.hecdss.DSS_UNDEFINED_VALUE",
    "هيكدس_هيكدس_MAX_NOTE_طول": "hecdss.hecdss.MAX_NOTE_LENGTH",
}

IMPORT_MODULES = ['hecdss', 'hecdss.array_container', 'hecdss.catalog', 'hecdss.cwms_utility', 'hecdss.dateconverter', 'hecdss.download_hecdss', 'hecdss.dss_csv', 'hecdss.dss_type', 'hecdss.dsspath', 'hecdss.gridded_data', 'hecdss.hecdss', 'hecdss.irregular_timeseries', 'hecdss.location_info', 'hecdss.paired_data', 'hecdss.record_type', 'hecdss.regular_timeseries', 'hecdss.text']
IMPORT_CHECK = r"(?<![\w.])(?:hecdss)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HECDSS_HELP = [
    "# hecdss - مكتبة hecdss للغة APL",
]

_HECDSS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hecdss_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HECDSS_CONSTS:
        return HECDSS_CONSTS[word]
    if word in HECDSS_FUNCS:
        return HECDSS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HECDSS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HECDSS_TOKEN.sub(_hecdss_replace, text)
