"""مولّد تلقائياً — مكتبة wfdb لـ APL.

مكتبة wfdb — مكتبة wfdb للغة APL للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية wfdb، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WFDB_FUNCS = {
    "وفدب_بروسيسينج_باسيك_جلب_صفّي_جين": "wfdb.processing.basic.get_filter_gain",
    "وفدب_بروسيسينج_باسيك_ريسامبل_ان": "wfdb.processing.basic.resample_ann",
    "وفدب_بروسيسينج_باسيك_ريسامبل_سيج": "wfdb.processing.basic.resample_sig",
    "وفدب_بروسيسينج_باسيك_ريسامبل_سينجليتشان": "wfdb.processing.basic.resample_singlechan",
    "وفدب_بروسيسينج_باسيك_ريسامبل_مولتيتشان": "wfdb.processing.basic.resample_multichan",
    "وفدب_بروسيسينج_باسيك_سموث": "wfdb.processing.basic.smooth",
    "وفدب_بروسيسينج_باسيك_نورماليز": "wfdb.processing.basic.normalize",
    "وفدب_بروسيسينج_باسيك_نورماليز_باوند": "wfdb.processing.basic.normalize_bound",
    "وفدب_بروسيسينج_بيكس_جد_بيكس": "wfdb.processing.peaks.find_peaks",
    "وفدب_بروسيسينج_بيكس_جد_لوكال_بيكس": "wfdb.processing.peaks.find_local_peaks",
    "وفدب_بروسيسينج_بيكس_شيفت_بيكس": "wfdb.processing.peaks.shift_peaks",
    "وفدب_بروسيسينج_بيكس_كوريكت_بيكس": "wfdb.processing.peaks.correct_peaks",
    "وفدب_بروسيسينج_صفّي_سيجافج": "wfdb.processing.filter.sigavg",
    "وفدب_بروسيسينج_قرس_GQRS": "wfdb.processing.qrs.GQRS",
    "وفدب_بروسيسينج_قرس_GQRS_بوتان": "wfdb.processing.qrs.GQRS.putann",
    "وفدب_بروسيسينج_قرس_GQRS_جقرس": "wfdb.processing.qrs.GQRS.gqrs",
    "وفدب_بروسيسينج_قرس_GQRS_ديتيكت": "wfdb.processing.qrs.GQRS.detect",
    "وفدب_بروسيسينج_قرس_GQRS_ريويند_جقرس": "wfdb.processing.qrs.GQRS.rewind_gqrs",
    "وفدب_بروسيسينج_قرس_GQRS_سم": "wfdb.processing.qrs.GQRS.sm",
    "وفدب_بروسيسينج_قرس_GQRS_سمف_بوت": "wfdb.processing.qrs.GQRS.smv_put",
    "وفدب_بروسيسينج_قرس_GQRS_سمف_عند": "wfdb.processing.qrs.GQRS.smv_at",
    "وفدب_بروسيسينج_قرس_GQRS_عند": "wfdb.processing.qrs.GQRS.at",
    "وفدب_بروسيسينج_قرس_GQRS_قف": "wfdb.processing.qrs.GQRS.qf",
    "وفدب_بروسيسينج_قرس_GQRS_قف_بوت": "wfdb.processing.qrs.GQRS.qfv_put",
    "وفدب_بروسيسينج_قرس_GQRS_قف_عند": "wfdb.processing.qrs.GQRS.qfv_at",
    "وفدب_بروسيسينج_قرس_XQRS": "wfdb.processing.qrs.XQRS",
    "وفدب_بروسيسينج_قرس_XQRS_ديتيكت": "wfdb.processing.qrs.XQRS.detect",
    "وفدب_بروسيسينج_قرس_جقرس_ديتيكت": "wfdb.processing.qrs.gqrs_detect",
    "وفدب_بروسيسينج_قرس_ريكير": "wfdb.processing.qrs.ricker",
    "وفدب_بروسيسينج_قرس_كسقرس_ديتيكت": "wfdb.processing.qrs.xqrs_detect",
    "وفدب_بروسيسينج_قرس_وقت_إلى_عينة_رقم": "wfdb.processing.qrs.time_to_sample_number",
    "وفدب_بروسيسينج_هر_ان_2_دوري": "wfdb.processing.hr.ann2rr",
    "وفدب_بروسيسينج_هر_دوري_2_ان": "wfdb.processing.hr.rr2ann",
    "وفدب_بروسيسينج_هر_كالك_دوري": "wfdb.processing.hr.calc_rr",
    "وفدب_بروسيسينج_هر_كالك_متوسط_هر": "wfdb.processing.hr.calc_mean_hr",
    "وفدب_بروسيسينج_هر_كومبوت_هر": "wfdb.processing.hr.compute_hr",
    "وفدب_بروسيسينج_يفالوات_بينتشمارك_ميتدب": "wfdb.processing.evaluate.benchmark_mitdb",
    "وفدب_بروسيسينج_يفالوات_بينتشمارك_ميتدب_ريكورد": "wfdb.processing.evaluate.benchmark_mitdb_record",
    "وفدب_بروسيسينج_يفالوات_كومبار_انوتاتيونس": "wfdb.processing.evaluate.compare_annotations",
    "وفدب_بروسيسينج_يفالوات_كومباريتور": "wfdb.processing.evaluate.Comparitor",
    "وفدب_بروسيسينج_يفالوات_كومباريتور_برينت_سوماري": "wfdb.processing.evaluate.Comparitor.print_summary",
    "وفدب_بروسيسينج_يفالوات_كومباريتور_بلوت": "wfdb.processing.evaluate.Comparitor.plot",
    "وفدب_بروسيسينج_يفالوات_كومباريتور_كومبار": "wfdb.processing.evaluate.Comparitor.compare",
    "وفدب_بلوت_بلوت_بلوت_عناصر": "wfdb.plot.plot.plot_items",
    "وفدب_بلوت_بلوت_بلوت_كل_ريكوردس": "wfdb.plot.plot.plot_all_records",
    "وفدب_بلوت_بلوت_بلوت_وفدب": "wfdb.plot.plot.plot_wfdb",
    "وفدب_يو_انوتاتيون_انوتاتيون": "wfdb.io.annotation.Annotation",
    "وفدب_يو_انوتاتيون_انوتاتيون_إنشاء_لابيل_طبّق": "wfdb.io.annotation.Annotation.create_label_map",
    "وفدب_يو_انوتاتيون_انوتاتيون_ابلي_مدى": "wfdb.io.annotation.Annotation.apply_range",
    "وفدب_يو_انوتاتيون_انوتاتيون_تشيك_فيلد": "wfdb.io.annotation.Annotation.check_field",
    "وفدب_يو_انوتاتيون_انوتاتيون_تشيك_فيلد_كوهيسيون": "wfdb.io.annotation.Annotation.check_field_cohesion",
    "وفدب_يو_انوتاتيون_انوتاتيون_تشيك_فيلدس": "wfdb.io.annotation.Annotation.check_fields",
    "وفدب_يو_انوتاتيون_انوتاتيون_جلب_افيلابل_لابيل_ستوريس": "wfdb.io.annotation.Annotation.get_available_label_stores",
    "وفدب_يو_انوتاتيون_انوتاتيون_جلب_كوستوم_لابيل_اتريبوت": "wfdb.io.annotation.Annotation.get_custom_label_attribute",
    "وفدب_يو_انوتاتيون_انوتاتيون_جلب_كونتينيد_لابيلس": "wfdb.io.annotation.Annotation.get_contained_labels",
    "وفدب_يو_انوتاتيون_انوتاتيون_جلب_لابيل_فيلدس": "wfdb.io.annotation.Annotation.get_label_fields",
    "وفدب_يو_انوتاتيون_انوتاتيون_جلب_ونديفينيد_لابيل_ستوريس": "wfdb.io.annotation.Annotation.get_undefined_label_stores",
    "وفدب_يو_انوتاتيون_انوتاتيون_رم_اتريبوتيس": "wfdb.io.annotation.Annotation.rm_attributes",
    "وفدب_يو_انوتاتيون_انوتاتيون_ستاندارديز_كوستوم_لابيلس": "wfdb.io.annotation.Annotation.standardize_custom_labels",
    "وفدب_يو_انوتاتيون_انوتاتيون_سيم_إلى_اوكس": "wfdb.io.annotation.Annotation.sym_to_aux",
    "وفدب_يو_انوتاتيون_انوتاتيون_ضبط_لابيل_يليمينتس": "wfdb.io.annotation.Annotation.set_label_elements",
    "وفدب_يو_انوتاتيون_انوتاتيون_كالك_فس_بايتات": "wfdb.io.annotation.Annotation.calc_fs_bytes",
    "وفدب_يو_انوتاتيون_انوتاتيون_كالك_كل_بايتات": "wfdb.io.annotation.Annotation.calc_cl_bytes",
    "وفدب_يو_انوتاتيون_انوتاتيون_كالك_كور_بايتات": "wfdb.io.annotation.Annotation.calc_core_bytes",
    "وفدب_يو_انوتاتيون_انوتاتيون_كلاس": "wfdb.io.annotation.AnnotationClass",
    "وفدب_يو_انوتاتيون_انوتاتيون_كومباكت_فيلدس": "wfdb.io.annotation.Annotation.compact_fields",
    "وفدب_يو_انوتاتيون_انوتاتيون_كونفيرت_لابيل_اتريبوت": "wfdb.io.annotation.Annotation.convert_label_attribute",
    "وفدب_يو_انوتاتيون_انوتاتيون_لابيل": "wfdb.io.annotation.AnnotationLabel",
    "وفدب_يو_انوتاتيون_انوتاتيون_ور_ان_ملف": "wfdb.io.annotation.Annotation.wr_ann_file",
    "وفدب_يو_انوتاتيون_انوتاتيون_وران": "wfdb.io.annotation.Annotation.wrann",
    "وفدب_يو_انوتاتيون_بروك_ان_بايتات": "wfdb.io.annotation.proc_ann_bytes",
    "وفدب_يو_انوتاتيون_بروك_كور_فيلدس": "wfdb.io.annotation.proc_core_fields",
    "وفدب_يو_انوتاتيون_بروك_يكسترا_فيلد": "wfdb.io.annotation.proc_extra_field",
    "وفدب_يو_انوتاتيون_تشيك_اقرأ_ينبوتس": "wfdb.io.annotation.check_read_inputs",
    "وفدب_يو_انوتاتيون_جلب_سبيسيال_يندس": "wfdb.io.annotation.get_special_inds",
    "وفدب_يو_انوتاتيون_حدّث_يكسترا_فيلدس": "wfdb.io.annotation.update_extra_fields",
    "وفدب_يو_انوتاتيون_حمّل_بيت_أزواج": "wfdb.io.annotation.load_byte_pairs",
    "وفدب_يو_انوتاتيون_ردان": "wfdb.io.annotation.rdann",
    "وفدب_يو_انوتاتيون_رم_آخر": "wfdb.io.annotation.rm_last",
    "وفدب_يو_انوتاتيون_رم_يمبتي_ينديسيس": "wfdb.io.annotation.rm_empty_indices",
    "وفدب_يو_انوتاتيون_شو_ان_كلاسيس": "wfdb.io.annotation.show_ann_classes",
    "وفدب_يو_انوتاتيون_شو_ان_لابيلس": "wfdb.io.annotation.show_ann_labels",
    "وفدب_يو_انوتاتيون_فورمات_ان_فروم_دف": "wfdb.io.annotation.format_ann_from_df",
    "وفدب_يو_انوتاتيون_فيلد_2_بايتات": "wfdb.io.annotation.field2bytes",
    "وفدب_يو_انوتاتيون_كوستوم_تريبليت_بايتات": "wfdb.io.annotation.custom_triplet_bytes",
    "وفدب_يو_انوتاتيون_كومباكت_كاري_فيلد": "wfdb.io.annotation.compact_carry_field",
    "وفدب_يو_انوتاتيون_لابيل_تريبليتس_إلى_دف": "wfdb.io.annotation.label_triplets_to_df",
    "وفدب_يو_انوتاتيون_ليستس_إلى_صحيح_اريس": "wfdb.io.annotation.lists_to_int_arrays",
    "وفدب_يو_انوتاتيون_مرجان": "wfdb.io.annotation.mrgann",
    "وفدب_يو_انوتاتيون_وران": "wfdb.io.annotation.wrann",
    "وفدب_يو_انوتاتيون_يسبلانك": "wfdb.io.annotation.isblank",
    "وفدب_يو_انوتاتيون_ينتيربريت_ديفينتيون_انوتاتيونس": "wfdb.io.annotation.interpret_defintion_annotations",
    "وفدب_يو_داتاساورك_أضف_بيانات_ساورك": "wfdb.io.datasource.add_data_source",
    "وفدب_يو_داتاساورك_احذف_بيانات_ساورك": "wfdb.io.datasource.remove_data_source",
    "وفدب_يو_داتاساورك_بيانات_ساورك": "wfdb.io.datasource.DataSource",
    "وفدب_يو_داتاساورك_بيانات_ساورك_نوع": "wfdb.io.datasource.DataSourceType",
    "وفدب_يو_داتاساورك_ريسيت_بيانات_ساورسيس": "wfdb.io.datasource.reset_data_sources",
    "وفدب_يو_داتاساورك_شو_بيانات_ساورسيس": "wfdb.io.datasource.show_data_sources",
    "وفدب_يو_دونلود_إعداد": "wfdb.io.download.Config",
    "وفدب_يو_دونلود_جلب_انوتاتورس": "wfdb.io.download.get_annotators",
    "وفدب_يو_دونلود_جلب_دبس": "wfdb.io.download.get_dbs",
    "وفدب_يو_دونلود_جلب_ريكورد_قائمة": "wfdb.io.download.get_record_list",
    "وفدب_يو_دونلود_جلب_فيرسيون": "wfdb.io.download.get_version",
    "وفدب_يو_دونلود_دل_بن_ملف": "wfdb.io.download.dl_pn_file",
    "وفدب_يو_دونلود_دل_فول_ملف": "wfdb.io.download.dl_full_file",
    "وفدب_يو_دونلود_دل_فيليس": "wfdb.io.download.dl_files",
    "وفدب_يو_دونلود_ضبط_دب_فهرس_ورل": "wfdb.io.download.set_db_index_url",
    "وفدب_يو_دونلود_ماك_لوكال_ديرس": "wfdb.io.download.make_local_dirs",
    "وفدب_يو_ريكورد_أساس_ريكورد": "wfdb.io.record.BaseRecord",
    "وفدب_يو_ريكورد_أساس_ريكورد_تشيك_اقرأ_ينبوتس": "wfdb.io.record.BaseRecord.check_read_inputs",
    "وفدب_يو_ريكورد_أساس_ريكورد_تشيك_فيلد": "wfdb.io.record.BaseRecord.check_field",
    "وفدب_يو_ريكورد_أساس_ريكورد_جلب_ابسولوت_وقت": "wfdb.io.record.BaseRecord.get_absolute_time",
    "وفدب_يو_ريكورد_أساس_ريكورد_جلب_فرام_رقم": "wfdb.io.record.BaseRecord.get_frame_number",
    "وفدب_يو_ريكورد_أساس_ريكورد_جلب_منقضي_وقت": "wfdb.io.record.BaseRecord.get_elapsed_time",
    "وفدب_يو_ريكورد_تشيك_نب_اري": "wfdb.io.record.check_np_array",
    "وفدب_يو_ريكورد_دل_داتاباس": "wfdb.io.record.dl_database",
    "وفدب_يو_ريكورد_ردريكورد": "wfdb.io.record.rdrecord",
    "وفدب_يو_ريكورد_ردسامب": "wfdb.io.record.rdsamp",
    "وفدب_يو_ريكورد_ردهيدير": "wfdb.io.record.rdheader",
    "وفدب_يو_ريكورد_ريكورد": "wfdb.io.record.Record",
    "وفدب_يو_ريكورد_ريكورد_إلى_داتافرام": "wfdb.io.record.Record.to_dataframe",
    "وفدب_يو_ريكورد_ريكورد_ورسامب": "wfdb.io.record.Record.wrsamp",
    "وفدب_يو_ريكورد_سامبفريق": "wfdb.io.record.sampfreq",
    "وفدب_يو_ريكورد_سيجنام": "wfdb.io.record.signame",
    "وفدب_يو_ريكورد_مولتي_ريكورد": "wfdb.io.record.MultiRecord",
    "وفدب_يو_ريكورد_مولتي_ريكورد_مولتي_إلى_سينجل": "wfdb.io.record.MultiRecord.multi_to_single",
    "وفدب_يو_ريكورد_مولتي_ريكورد_ورسامب": "wfdb.io.record.MultiRecord.wrsamp",
    "وفدب_يو_ريكورد_ورسامب": "wfdb.io.record.wrsamp",
    "وفدب_يو_ريكورد_وفدبتيم": "wfdb.io.record.wfdbtime",
    "وفدب_يو_ريكورد_وفدبديسك": "wfdb.io.record.wfdbdesc",
    "وفدب_يو_كونفيرت_تف_ردتف": "wfdb.io.convert.tff.rdtff",
    "وفدب_يو_كونفيرت_كسف_كسف_2_ان": "wfdb.io.convert.csv.csv2ann",
    "وفدب_يو_كونفيرت_كسف_كسف_إلى_وفدب": "wfdb.io.convert.csv.csv_to_wfdb",
    "وفدب_يو_كونفيرت_ماتلاب_وفدب_إلى_مات": "wfdb.io.convert.matlab.wfdb_to_mat",
    "وفدب_يو_كونفيرت_واف_اقرأ_واف": "wfdb.io.convert.wav.read_wav",
    "وفدب_يو_كونفيرت_واف_وفدب_إلى_واف": "wfdb.io.convert.wav.wfdb_to_wav",
    "وفدب_يو_كونفيرت_يدف_اقرأ_يدف": "wfdb.io.convert.edf.read_edf",
    "وفدب_يو_كونفيرت_يدف_رديدفان": "wfdb.io.convert.edf.rdedfann",
    "وفدب_يو_كونفيرت_يدف_وفدب_إلى_يدف": "wfdb.io.convert.edf.wfdb_to_edf",
    "وفدب_يو_هيدير_بارس_هيدير_كونتينت": "wfdb.io.header.parse_header_content",
    "وفدب_يو_هيدير_هيدير_سينتاكس_خطأ": "wfdb.io.header.HeaderSyntaxError",
    "وفدب_يو_هيدير_وفدب_ستربتيم": "wfdb.io.header.wfdb_strptime",
    "وفدب_يو_وتيل_أسطر_إلى_ملف": "wfdb.io.util.lines_to_file",
    "وفدب_يو_وتيل_دونراوند": "wfdb.io.util.downround",
    "وفدب_يو_وتيل_فرومفيل": "wfdb.io.util.fromfile",
    "وفدب_يو_وتيل_هل_مونوتونيك": "wfdb.io.util.is_monotonic",
    "وفدب_يو_وتيل_وبراوند": "wfdb.io.util.upround",
    "وفدب_يو_وتيل_وفيرلابينج_رانجيس": "wfdb.io.util.overlapping_ranges",
}

WFDB_CONSTS = {
    "وفدب_يو_دونلود_PN_INDEX_URL": "wfdb.io.download.PN_INDEX_URL",
    "وفدب_يو_دونلود_PN_كونتينت_URL": "wfdb.io.download.PN_CONTENT_URL",
}

IMPORT_MODULES = ['wfdb', 'wfdb.io.annotation', 'wfdb.io.convert.csv', 'wfdb.io.convert.edf', 'wfdb.io.convert.matlab', 'wfdb.io.convert.tff', 'wfdb.io.convert.wav', 'wfdb.io.datasource', 'wfdb.io.download', 'wfdb.io.header', 'wfdb.io.record', 'wfdb.io.util', 'wfdb.plot.plot', 'wfdb.processing.basic', 'wfdb.processing.evaluate', 'wfdb.processing.filter', 'wfdb.processing.hr', 'wfdb.processing.peaks', 'wfdb.processing.qrs']
IMPORT_CHECK = r"(?<![\w.])(?:wfdb)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WFDB_HELP = [
    "# wfdb - مكتبة wfdb — مكتبة wfdb للغة APL للغة APL",
]

_WFDB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _wfdb_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WFDB_CONSTS:
        return WFDB_CONSTS[word]
    if word in WFDB_FUNCS:
        return WFDB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WFDB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WFDB_TOKEN.sub(_wfdb_replace, text)
