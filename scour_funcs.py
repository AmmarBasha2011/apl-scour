"""مولّد تلقائياً — مكتبة scour لـ APL.

مكتبة scour للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية scour، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SCOUR_FUNCS = {
    "سكاور_سفج_ترانسفورم_SVG_ترانسفورماتيون_بارسير": "scour.svg_transform.SVGTransformationParser",
    "سكاور_سفج_ترانسفورم_SVG_ترانسفورماتيون_بارسير_بارس": "scour.svg_transform.SVGTransformationParser.parse",
    "سكاور_سفج_ترانسفورم_SVG_ترانسفورماتيون_بارسير_رول_1_رقم": "scour.svg_transform.SVGTransformationParser.rule_1number",
    "سكاور_سفج_ترانسفورم_SVG_ترانسفورماتيون_بارسير_رول_1_ور_2_أرقام": "scour.svg_transform.SVGTransformationParser.rule_1or2numbers",
    "سكاور_سفج_ترانسفورم_SVG_ترانسفورماتيون_بارسير_رول_1_ور_3_أرقام": "scour.svg_transform.SVGTransformationParser.rule_1or3numbers",
    "سكاور_سفج_ترانسفورم_SVG_ترانسفورماتيون_بارسير_رول_6_أرقام": "scour.svg_transform.SVGTransformationParser.rule_6numbers",
    "سكاور_سفج_ترانسفورم_SVG_ترانسفورماتيون_بارسير_رول_رقم": "scour.svg_transform.SVGTransformationParser.rule_number",
    "سكاور_سفج_ترانسفورم_SVG_ترانسفورماتيون_بارسير_رول_سفج_ترانسفورم": "scour.svg_transform.SVGTransformationParser.rule_svg_transform",
    "سكاور_سفج_ترانسفورم_SVG_ترانسفورماتيون_بارسير_رول_وبتيونال_رقم": "scour.svg_transform.SVGTransformationParser.rule_optional_number",
    "سكاور_سفج_ترانسفورم_ليكسير": "scour.svg_transform.Lexer",
    "سكاور_سفج_ترانسفورم_ليكسير_ليكس": "scour.svg_transform.Lexer.lex",
    "سكاور_سفج_ريجيكس_SVG_مسار_بارسير": "scour.svg_regex.SVGPathParser",
    "سكاور_سفج_ريجيكس_SVG_مسار_بارسير_بارس": "scour.svg_regex.SVGPathParser.parse",
    "سكاور_سفج_ريجيكس_SVG_مسار_بارسير_رول_سفج_مسار": "scour.svg_regex.SVGPathParser.rule_svg_path",
    "سكاور_سفج_ريجيكس_SVG_مسار_بارسير_رول_كلوسيباث": "scour.svg_regex.SVGPathParser.rule_closepath",
    "سكاور_سفج_ريجيكس_SVG_مسار_بارسير_رول_كوردينات": "scour.svg_regex.SVGPathParser.rule_coordinate",
    "سكاور_سفج_ريجيكس_SVG_مسار_بارسير_رول_كوردينات_زوج": "scour.svg_regex.SVGPathParser.rule_coordinate_pair",
    "سكاور_سفج_ريجيكس_SVG_مسار_بارسير_رول_كورفيتو_1": "scour.svg_regex.SVGPathParser.rule_curveto1",
    "سكاور_سفج_ريجيكس_SVG_مسار_بارسير_رول_كورفيتو_2": "scour.svg_regex.SVGPathParser.rule_curveto2",
    "سكاور_سفج_ريجيكس_SVG_مسار_بارسير_رول_كورفيتو_3": "scour.svg_regex.SVGPathParser.rule_curveto3",
    "سكاور_سفج_ريجيكس_SVG_مسار_بارسير_رول_موفيتو_ور_لينيتو": "scour.svg_regex.SVGPathParser.rule_moveto_or_lineto",
    "سكاور_سفج_ريجيكس_SVG_مسار_بارسير_رول_ورثوجونال_لينيتو": "scour.svg_regex.SVGPathParser.rule_orthogonal_lineto",
    "سكاور_سفج_ريجيكس_SVG_مسار_بارسير_رول_يليبتيكال_ارك": "scour.svg_regex.SVGPathParser.rule_elliptical_arc",
    "سكاور_سفج_ريجيكس_ليكسير": "scour.svg_regex.Lexer",
    "سكاور_سفج_ريجيكس_ليكسير_ليكس": "scour.svg_regex.Lexer.lex",
    "سكاور_سكاور_SVG_طول": "scour.scour.SVGLength",
    "سكاور_سكاور_أعلام": "scour.scour.flags",
    "سكاور_سكاور_إنشاء_جراوبس_فور_كومون_اتريبوتيس": "scour.scour.createGroupsForCommonAttributes",
    "سكاور_سكاور_اتريبوتيس_ورديريد_فور_اوتبوت": "scour.scour.attributes_ordered_for_output",
    "سكاور_سكاور_احذف_افتراضي_اتريبوت_قيم": "scour.scour.removeDefaultAttributeValues",
    "سكاور_سكاور_احذف_افتراضي_اتريبوت_قيمة": "scour.scour.removeDefaultAttributeValue",
    "سكاور_سكاور_احذف_دوبليكات_جرادينت_ستوبس": "scour.scour.removeDuplicateGradientStops",
    "سكاور_سكاور_احذف_دوبليكات_جرادينتس": "scour.scour.removeDuplicateGradients",
    "سكاور_سكاور_احذف_ديسكريبتيف_يليمينتس": "scour.scour.removeDescriptiveElements",
    "سكاور_سكاور_احذف_كومينتس": "scour.scour.removeComments",
    "سكاور_سكاور_احذف_ناميسباسيد_اتريبوتيس": "scour.scour.removeNamespacedAttributes",
    "سكاور_سكاور_احذف_ناميسباسيد_يليمينتس": "scour.scour.removeNamespacedElements",
    "سكاور_سكاور_احذف_نيستيد_جراوبس": "scour.scour.removeNestedGroups",
    "سكاور_سكاور_احذف_ونريفيرينسيد_I_دس": "scour.scour.removeUnreferencedIDs",
    "سكاور_سكاور_احذف_ونريفيرينسيد_يليمينتس": "scour.scour.removeUnreferencedElements",
    "سكاور_سكاور_احذف_ونوسيد_اتريبوتيس_عند_بارينت": "scour.scour.removeUnusedAttributesOnParent",
    "سكاور_سكاور_احذف_ونوسيد_ديفس": "scour.scour.removeUnusedDefs",
    "سكاور_سكاور_اطوِ_سينجلي_ريفيرينسيد_جرادينتس": "scour.scour.collapseSinglyReferencedGradients",
    "سكاور_سكاور_افتراضي_اتريبوت": "scour.scour.DefaultAttribute",
    "سكاور_سكاور_بارس_ارجس": "scour.scour.parse_args",
    "سكاور_سكاور_بارس_قائمة_من_بوينتس": "scour.scour.parseListOfPoints",
    "سكاور_سكاور_بدء": "scour.scour.start",
    "سكاور_سكاور_بروبيرلي_حجم_دوك": "scour.scour.properlySizeDoc",
    "سكاور_سكاور_بروتيكتيد_يدس": "scour.scour.protected_ids",
    "سكاور_سكاور_تشوس_كوت_تشاراكتير": "scour.scour.choose_quote_character",
    "سكاور_سكاور_تينت": "scour.scour.taint",
    "سكاور_سكاور_جد_ريفيرينسيد_يليمينتس": "scour.scour.findReferencedElements",
    "سكاور_سكاور_جد_ريفيرينسينج_بروبيرتي": "scour.scour.findReferencingProperty",
    "سكاور_سكاور_جد_يليمينتس_ويث_يد": "scour.scour.findElementsWithId",
    "سكاور_سكاور_جلب_ريبورت": "scour.scour.getReport",
    "سكاور_سكاور_جلب_ين_اوت": "scour.scour.getInOut",
    "سكاور_سكاور_جينيرات_افتراضي_خيارات": "scour.scour.generateDefaultOptions",
    "سكاور_سكاور_ديتيكت_دوبليكات_جرادينتس": "scour.scour.detect_duplicate_gradients",
    "سكاور_سكاور_ديدوب_جرادينت": "scour.scour.dedup_gradient",
    "سكاور_سكاور_ريبير_ستيل": "scour.scour.repairStyle",
    "سكاور_سكاور_ريدوك_بريسيسيون": "scour.scour.reducePrecision",
    "سكاور_سكاور_ريماب_ناميسباك_بريفيكس": "scour.scour.remapNamespacePrefix",
    "سكاور_سكاور_رينام_ID": "scour.scour.renameID",
    "سكاور_سكاور_سانيتيز_خيارات": "scour.scour.sanitizeOptions",
    "سكاور_سكاور_ستيل_ينهيريتيد_حسب_تشيلد": "scour.scour.styleInheritedByChild",
    "سكاور_سكاور_ستيل_ينهيريتيد_فروم_بارينت": "scour.scour.styleInheritedFromParent",
    "سكاور_سكاور_سكاور_طول": "scour.scour.scourLength",
    "سكاور_سكاور_سكاور_كسمل_ملف": "scour.scour.scourXmlFile",
    "سكاور_سكاور_سكاور_كورديناتيس": "scour.scour.scourCoordinates",
    "سكاور_سكاور_سكاور_نص": "scour.scour.scourString",
    "سكاور_سكاور_سكاور_ونيتليس_طول": "scour.scour.scourUnitlessLength",
    "سكاور_سكاور_سيرياليز_XML": "scour.scour.serializeXML",
    "سكاور_سكاور_سيرياليز_ترانسفورم": "scour.scour.serializeTransform",
    "سكاور_سكاور_سيرياليز_مسار": "scour.scour.serializePath",
    "سكاور_سكاور_شغّل": "scour.scour.run",
    "سكاور_سكاور_شورتين_I_دس": "scour.scour.shortenIDs",
    "سكاور_سكاور_صحيح_إلى_ID": "scour.scour.intToID",
    "سكاور_سكاور_كلين_بوليجون": "scour.scour.cleanPolygon",
    "سكاور_سكاور_كلين_بوليلين": "scour.scour.cleanPolyline",
    "سكاور_سكاور_كلين_مسار": "scour.scour.cleanPath",
    "سكاور_سكاور_كومبوت_جرادينت_بوكيت_مفتاح": "scour.scour.computeGradientBucketKey",
    "سكاور_سكاور_كومبوت_يد_لينجثس": "scour.scour.compute_id_lengths",
    "سكاور_سكاور_كونترول_بوينتس": "scour.scour.controlPoints",
    "سكاور_سكاور_كونفيرت_كولور": "scour.scour.convertColor",
    "سكاور_سكاور_كونفيرت_كولورس": "scour.scour.convertColors",
    "سكاور_سكاور_ماك_ويل_فورميد": "scour.scour.make_well_formed",
    "سكاور_سكاور_موف_كومون_اتريبوتيس_إلى_بارينت_جمّع": "scour.scour.moveCommonAttributesToParentGroup",
    "سكاور_سكاور_مي_يحتوي_نص_نوديس": "scour.scour.mayContainTextNodes",
    "سكاور_سكاور_ميب_جزيبيد_ملف": "scour.scour.maybe_gziped_file",
    "سكاور_سكاور_ميرج_سيبلينج_جراوبس_ويث_كومون_اتريبوتيس": "scour.scour.mergeSiblingGroupsWithCommonAttributes",
    "سكاور_سكاور_هل_سام_ديريكتيون": "scour.scour.is_same_direction",
    "سكاور_سكاور_هل_سام_سيجن": "scour.scour.is_same_sign",
    "سكاور_سكاور_هيديريد_فورماتير": "scour.scour.HeaderedFormatter",
    "سكاور_سكاور_هيديريد_فورماتير_فورمات_وساج": "scour.scour.HeaderedFormatter.format_usage",
    "سكاور_سكاور_وبتيميز_انجل": "scour.scour.optimizeAngle",
    "سكاور_سكاور_وبتيميز_ترانسفورم": "scour.scour.optimizeTransform",
    "سكاور_سكاور_وبتيميز_ترانسفورمس": "scour.scour.optimizeTransforms",
    "سكاور_سكاور_ونبروتيكتيد_يدس": "scour.scour.unprotected_ids",
    "سكاور_سكاور_ونيت": "scour.scour.Unit",
    "سكاور_سكاور_ونيت_جلب": "scour.scour.Unit.get",
    "سكاور_سكاور_ونيت_نص": "scour.scour.Unit.str",
    "سكاور_سكاور_يمبيد_راستيرس": "scour.scour.embedRasters",
    "سكاور_يوكتو_كس_بارس_كس_نص": "scour.yocto_css.parseCssString",
}

SCOUR_CONSTS = {
    "سكاور_سكاور_APP": "scour.scour.APP",
    "سكاور_سكاور_VER": "scour.scour.VER",
    "سكاور_سكاور_كوبيريغت": "scour.scour.COPYRIGHT",
    "سكاور_سكاور_ونيت_CM": "scour.scour.Unit.CM",
    "سكاور_سكاور_ونيت_EM": "scour.scour.Unit.EM",
    "سكاور_سكاور_ونيت_EX": "scour.scour.Unit.EX",
    "سكاور_سكاور_ونيت_IN": "scour.scour.Unit.IN",
    "سكاور_سكاور_ونيت_MM": "scour.scour.Unit.MM",
    "سكاور_سكاور_ونيت_NONE": "scour.scour.Unit.NONE",
    "سكاور_سكاور_ونيت_PC": "scour.scour.Unit.PC",
    "سكاور_سكاور_ونيت_PCT": "scour.scour.Unit.PCT",
    "سكاور_سكاور_ونيت_PT": "scour.scour.Unit.PT",
    "سكاور_سكاور_ونيت_PX": "scour.scour.Unit.PX",
    "سكاور_سكاور_ونيت_ينفاليد": "scour.scour.Unit.INVALID",
}

IMPORT_MODULES = ['scour', 'scour.scour', 'scour.svg_regex', 'scour.svg_transform', 'scour.yocto_css']
IMPORT_CHECK = r"(?<![\w.])(?:scour)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SCOUR_HELP = [
    "# scour - مكتبة scour للغة APL",
]

_SCOUR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _scour_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SCOUR_CONSTS:
        return SCOUR_CONSTS[word]
    if word in SCOUR_FUNCS:
        return SCOUR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SCOUR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SCOUR_TOKEN.sub(_scour_replace, text)
