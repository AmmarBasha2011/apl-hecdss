Last updated: 2026-12-06

# مكتبة hecdss للغة APL

مكتبة hecdss للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `hecdss`.

## التثبيت

```
عمار مكتبة تحميل hecdss
```

أو من داخل مشروعك:

```apl
استورد hecdss
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `hecdss`، فلازم تكون متسطبة:

```
pip install hecdss
```

## الكلمات اللي بتضيفها

**82 عنصراً عربياً** (الدوال: 78، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `هيكدس_اري_كونتينير_اري_كونتينير` | `hecdss.array_container.ArrayContainer` | دالة |
| `هيكدس_اري_كونتينير_اري_كونتينير_إنشاء_اري_كونتينير` | `hecdss.array_container.ArrayContainer.create_array_container` | دالة |
| `هيكدس_بيريد_بيانات_بيريد_بيانات` | `hecdss.paired_data.PairedData` | دالة |
| `هيكدس_بيريد_بيانات_بيريد_بيانات_إلى_كسف` | `hecdss.paired_data.PairedData.to_csv` | دالة |
| `هيكدس_بيريد_بيانات_بيريد_بيانات_إنشاء` | `hecdss.paired_data.PairedData.create` | دالة |
| `هيكدس_بيريد_بيانات_بيريد_بيانات_اقرأ_كسف` | `hecdss.paired_data.PairedData.read_csv` | دالة |
| `هيكدس_بيريد_بيانات_بيريد_بيانات_كورف_عدد` | `hecdss.paired_data.PairedData.curve_count` | دالة |
| `هيكدس_جريديد_بيانات_جريديد_بيانات` | `hecdss.gridded_data.GriddedData` | دالة |
| `هيكدس_جريديد_بيانات_جريديد_بيانات_إنشاء` | `hecdss.gridded_data.GriddedData.create` | دالة |
| `هيكدس_جريديد_بيانات_جريديد_بيانات_حدّث_جريد_معلومات` | `hecdss.gridded_data.GriddedData.update_grid_info` | دالة |
| `هيكدس_جريديد_بيانات_جريديد_بيانات_مدى_حد_تابل` | `hecdss.gridded_data.GriddedData.range_limit_table` | دالة |
| `هيكدس_داتيكونفيرتير_تاريخ_كونفيرتير` | `hecdss.dateconverter.DateConverter` | دالة |
| `هيكدس_داتيكونفيرتير_تاريخ_كونفيرتير_تاريخ_تيميس_فروم_جوليان_اري` | `hecdss.dateconverter.DateConverter.date_times_from_julian_array` | دالة |
| `هيكدس_داتيكونفيرتير_تاريخ_كونفيرتير_تاريخ_وقت_فروم_جوليان_ثانية` | `hecdss.dateconverter.DateConverter.date_time_from_julian_second` | دالة |
| `هيكدس_داتيكونفيرتير_تاريخ_كونفيرتير_تاريخ_ووقت_فروم_دس_تاريخ_ووقت_نص` | `hecdss.dateconverter.DateConverter.datetime_from_dss_datetime_string` | دالة |
| `هيكدس_داتيكونفيرتير_تاريخ_كونفيرتير_جوليان_اري_فروم_تاريخ_تيميس` | `hecdss.dateconverter.DateConverter.julian_array_from_date_times` | دالة |
| `هيكدس_داتيكونفيرتير_تاريخ_كونفيرتير_دس_تاريخ_ووقت_سترينجس_فروم_تاريخ_ووقت` | `hecdss.dateconverter.DateConverter.dss_datetime_strings_from_datetime` | دالة |
| `هيكدس_داتيكونفيرتير_تاريخ_كونفيرتير_سيك_إلى_ينتيرفال_نص` | `hecdss.dateconverter.DateConverter.sec_to_intervalString` | دالة |
| `هيكدس_داتيكونفيرتير_تاريخ_كونفيرتير_ينتيرفال_نص_إلى_سيك` | `hecdss.dateconverter.DateConverter.intervalString_to_sec` | دالة |
| `هيكدس_دس_كسف_بيريد_بيانات_إلى_كسف` | `hecdss.dss_csv.paired_data_to_csv` | دالة |
| `هيكدس_دس_كسف_بيريد_بيانات_اقرأ_كسف` | `hecdss.dss_csv.paired_data_read_csv` | دالة |
| `هيكدس_دس_كسف_تيميسيريس_إلى_كسف` | `hecdss.dss_csv.timeseries_to_csv` | دالة |
| `هيكدس_دس_كسف_تيميسيريس_اقرأ_كسف` | `hecdss.dss_csv.timeseries_read_csv` | دالة |
| `هيكدس_دس_نوع_دس_نوع` | `hecdss.dss_type.DssType` | دالة |
| `هيكدس_دسباث_دس_مسار` | `hecdss.dsspath.DssPath` | دالة |
| `هيكدس_دسباث_دس_مسار_برينت` | `hecdss.dsspath.DssPath.print` | دالة |
| `هيكدس_دسباث_دس_مسار_مسار_إلى_قاموس` | `hecdss.dsspath.DssPath.path_to_dict` | دالة |
| `هيكدس_دسباث_دس_مسار_مسار_لوكاتيون_معلومات` | `hecdss.dsspath.DssPath.path_location_info` | دالة |
| `هيكدس_دسباث_دس_مسار_مسار_ويثاوت_تاريخ` | `hecdss.dsspath.DssPath.path_without_date` | دالة |
| `هيكدس_دسباث_دس_مسار_هل_وقت_سيريس` | `hecdss.dsspath.DssPath.is_time_series` | دالة |
| `هيكدس_دونلود_هيكدس_دونلود_اند_فك_الضم` | `hecdss.download_hecdss.download_and_unzip` | دالة |
| `هيكدس_ريجولار_تيميسيريس_ريجولار_وقت_سيريس` | `hecdss.regular_timeseries.RegularTimeSeries` | دالة |
| `هيكدس_ريجولار_تيميسيريس_ريجولار_وقت_سيريس_أضف_بيانات_بوينت` | `hecdss.regular_timeseries.RegularTimeSeries.add_data_point` | دالة |
| `هيكدس_ريجولار_تيميسيريس_ريجولار_وقت_سيريس_إلى_كسف` | `hecdss.regular_timeseries.RegularTimeSeries.to_csv` | دالة |
| `هيكدس_ريجولار_تيميسيريس_ريجولار_وقت_سيريس_إنشاء` | `hecdss.regular_timeseries.RegularTimeSeries.create` | دالة |
| `هيكدس_ريجولار_تيميسيريس_ريجولار_وقت_سيريس_اقرأ_كسف` | `hecdss.regular_timeseries.RegularTimeSeries.read_csv` | دالة |
| `هيكدس_ريجولار_تيميسيريس_ريجولار_وقت_سيريس_برينت_إلى_كونسول` | `hecdss.regular_timeseries.RegularTimeSeries.print_to_console` | دالة |
| `هيكدس_ريجولار_تيميسيريس_ريجولار_وقت_سيريس_جلب_داتيس` | `hecdss.regular_timeseries.RegularTimeSeries.get_dates` | دالة |
| `هيكدس_ريجولار_تيميسيريس_ريجولار_وقت_سيريس_جلب_طول` | `hecdss.regular_timeseries.RegularTimeSeries.get_length` | دالة |
| `هيكدس_ريجولار_تيميسيريس_ريجولار_وقت_سيريس_جلب_قيم` | `hecdss.regular_timeseries.RegularTimeSeries.get_values` | دالة |
| `هيكدس_ريجولار_تيميسيريس_ريجولار_وقت_سيريس_جلب_قيمة_عند` | `hecdss.regular_timeseries.RegularTimeSeries.get_value_at` | دالة |
| `هيكدس_ريكورد_نوع_ريكورد_نوع` | `hecdss.record_type.RecordType` | دالة |
| `هيكدس_ريكورد_نوع_ريكورد_نوع_ريكورد_نوع_فروم_صحيح` | `hecdss.record_type.RecordType.RecordTypeFromInt` | دالة |
| `هيكدس_كاتالوج_كاتالوج` | `hecdss.catalog.Catalog` | دالة |
| `هيكدس_كاتالوج_كاتالوج_برينت` | `hecdss.catalog.Catalog.print` | دالة |
| `هيكدس_كاتالوج_كاتالوج_جلب_ريكورد_نوع` | `hecdss.catalog.Catalog.get_record_type` | دالة |
| `هيكدس_كومس_وتيليتي_كومس_وتيليتي` | `hecdss.cwms_utility.CwmsUtility` | دالة |
| `هيكدس_كومس_وتيليتي_كومس_وتيليتي_باثنام_إلى_كومس_تسيد` | `hecdss.cwms_utility.CwmsUtility.pathname_to_cwms_tsid` | دالة |
| `هيكدس_كومس_وتيليتي_كومس_وتيليتي_جلب_كومس_باراميتير_نوع` | `hecdss.cwms_utility.CwmsUtility.get_cwms_parameter_type` | دالة |
| `هيكدس_كومس_وتيليتي_كومس_وتيليتي_دس_بيانات_نوع_فروم_كومس_تسيد` | `hecdss.cwms_utility.CwmsUtility.dss_data_type_from_cwms_tsid` | دالة |
| `هيكدس_كومس_وتيليتي_كومس_وتيليتي_ريجولار_وقت_سيريس_إلى_جسون` | `hecdss.cwms_utility.CwmsUtility.regular_time_series_to_json` | دالة |
| `هيكدس_كومس_وتيليتي_كومس_وتيليتي_كومس_إلى_ريجولار_تيميسيريس` | `hecdss.cwms_utility.CwmsUtility.cwms_to_regular_timeseries` | دالة |
| `هيكدس_كومس_وتيليتي_كومس_وتيليتي_كومس_تس_يد_إلى_دس_مسار` | `hecdss.cwms_utility.CwmsUtility.cwms_ts_id_to_dss_path` | دالة |
| `هيكدس_لوكاتيون_معلومات_لوكاتيون_معلومات` | `hecdss.location_info.LocationInfo` | دالة |
| `هيكدس_لوكاتيون_معلومات_لوكاتيون_معلومات_إنشاء` | `hecdss.location_info.LocationInfo.create` | دالة |
| `هيكدس_نص_نص` | `hecdss.text.Text` | دالة |
| `هيكدس_نص_نص_إنشاء` | `hecdss.text.Text.create` | دالة |
| `هيكدس_هيكدس_هيك_دس` | `hecdss.hecdss.HecDss` | دالة |
| `هيكدس_هيكدس_هيك_دس_أغلق` | `hecdss.hecdss.HecDss.close` | دالة |
| `هيكدس_هيكدس_هيك_دس_احذف` | `hecdss.hecdss.HecDss.delete` | دالة |
| `هيكدس_هيكدس_هيك_دس_اكتب_بريكومبريسيد_جريد` | `hecdss.hecdss.HecDss.writePrecompressedGrid` | دالة |
| `هيكدس_هيكدس_هيك_دس_بوت` | `hecdss.hecdss.HecDss.put` | دالة |
| `هيكدس_هيكدس_هيك_دس_جلب` | `hecdss.hecdss.HecDss.get` | دالة |
| `هيكدس_هيكدس_هيك_دس_جلب_ريكورد_نوع` | `hecdss.hecdss.HecDss.get_record_type` | دالة |
| `هيكدس_هيكدس_هيك_دس_جلب_كاتالوج` | `hecdss.hecdss.HecDss.get_catalog` | دالة |
| `هيكدس_هيكدس_هيك_دس_ريكورد_عدد` | `hecdss.hecdss.HecDss.record_count` | دالة |
| `هيكدس_هيكدس_هيك_دس_ضبط_جلوبال_ديبوج_ليفيل` | `hecdss.hecdss.HecDss.set_global_debug_level` | دالة |
| `هيكدس_هيكدس_هيك_دس_ضبط_ديبوج_ليفيل` | `hecdss.hecdss.HecDss.set_debug_level` | دالة |
| `هيكدس_يريجولار_تيميسيريس_يريجولار_وقت_سيريس` | `hecdss.irregular_timeseries.IrregularTimeSeries` | دالة |
| `هيكدس_يريجولار_تيميسيريس_يريجولار_وقت_سيريس_أضف_بيانات_بوينت` | `hecdss.irregular_timeseries.IrregularTimeSeries.add_data_point` | دالة |
| `هيكدس_يريجولار_تيميسيريس_يريجولار_وقت_سيريس_إلى_كسف` | `hecdss.irregular_timeseries.IrregularTimeSeries.to_csv` | دالة |
| `هيكدس_يريجولار_تيميسيريس_يريجولار_وقت_سيريس_إنشاء` | `hecdss.irregular_timeseries.IrregularTimeSeries.create` | دالة |
| `هيكدس_يريجولار_تيميسيريس_يريجولار_وقت_سيريس_اقرأ_كسف` | `hecdss.irregular_timeseries.IrregularTimeSeries.read_csv` | دالة |
| `هيكدس_يريجولار_تيميسيريس_يريجولار_وقت_سيريس_برينت_إلى_كونسول` | `hecdss.irregular_timeseries.IrregularTimeSeries.print_to_console` | دالة |
| `هيكدس_يريجولار_تيميسيريس_يريجولار_وقت_سيريس_جلب_داتيس` | `hecdss.irregular_timeseries.IrregularTimeSeries.get_dates` | دالة |
| `هيكدس_يريجولار_تيميسيريس_يريجولار_وقت_سيريس_جلب_طول` | `hecdss.irregular_timeseries.IrregularTimeSeries.get_length` | دالة |
| `هيكدس_يريجولار_تيميسيريس_يريجولار_وقت_سيريس_جلب_قيم` | `hecdss.irregular_timeseries.IrregularTimeSeries.get_values` | دالة |
| `هيكدس_يريجولار_تيميسيريس_يريجولار_وقت_سيريس_جلب_قيمة_عند` | `hecdss.irregular_timeseries.IrregularTimeSeries.get_value_at` | دالة |
| `هيكدس_جريديد_بيانات_NULL_INT` | `hecdss.gridded_data.NULL_INT` | ثابت |
| `هيكدس_دس_كسف_ROUND_بريسيسيون` | `hecdss.dss_csv.ROUND_PRECISION` | ثابت |
| `هيكدس_هيكدس_DSS_ونديفينيد_VALUE` | `hecdss.hecdss.DSS_UNDEFINED_VALUE` | ثابت |
| `هيكدس_هيكدس_MAX_NOTE_طول` | `hecdss.hecdss.MAX_NOTE_LENGTH` | ثابت |
