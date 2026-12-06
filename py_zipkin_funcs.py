"""مولّد تلقائياً — مكتبة py_zipkin لـ APL.

مكتبة py_zipkin للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية py_zipkin، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PY_ZIPKIN_FUNCS = {
    "بي_زيبكين_استثناء_زيبكين_خطأ": "py_zipkin.exception.ZipkinError",
    "بي_زيبكين_ترانسبورت_أساس_ترانسبورت_هاندلير": "py_zipkin.transport.BaseTransportHandler",
    "بي_زيبكين_ترانسبورت_أساس_ترانسبورت_هاندلير_جلب_أقصى_بيلود_بايتات": "py_zipkin.transport.BaseTransportHandler.get_max_payload_bytes",
    "بي_زيبكين_ترانسبورت_أساس_ترانسبورت_هاندلير_سيند": "py_zipkin.transport.BaseTransportHandler.send",
    "بي_زيبكين_ترانسبورت_سيمبل_HTTP_ترانسبورت": "py_zipkin.transport.SimpleHTTPTransport",
    "بي_زيبكين_ترانسبورت_سيمبل_HTTP_ترانسبورت_جلب_أقصى_بيلود_بايتات": "py_zipkin.transport.SimpleHTTPTransport.get_max_payload_bytes",
    "بي_زيبكين_ترانسبورت_سيمبل_HTTP_ترانسبورت_سيند": "py_zipkin.transport.SimpleHTTPTransport.send",
    "بي_زيبكين_ترانسبورت_ونكنون_ينكودينج": "py_zipkin.transport.UnknownEncoding",
    "بي_زيبكين_تسجيل_هيلبير_زيبكين_باتش_سيندير": "py_zipkin.logging_helper.ZipkinBatchSender",
    "بي_زيبكين_تسجيل_هيلبير_زيبكين_باتش_سيندير_أضف_سبان": "py_zipkin.logging_helper.ZipkinBatchSender.add_span",
    "بي_زيبكين_تسجيل_هيلبير_زيبكين_باتش_سيندير_فلوش": "py_zipkin.logging_helper.ZipkinBatchSender.flush",
    "بي_زيبكين_تسجيل_هيلبير_زيبكين_تسجيل_كونتيكست": "py_zipkin.logging_helper.ZipkinLoggingContext",
    "بي_زيبكين_تسجيل_هيلبير_زيبكين_تسجيل_كونتيكست_إيقاف": "py_zipkin.logging_helper.ZipkinLoggingContext.stop",
    "بي_زيبكين_تسجيل_هيلبير_زيبكين_تسجيل_كونتيكست_بدء": "py_zipkin.logging_helper.ZipkinLoggingContext.start",
    "بي_زيبكين_تسجيل_هيلبير_زيبكين_تسجيل_كونتيكست_يميت_سبانس": "py_zipkin.logging_helper.ZipkinLoggingContext.emit_spans",
    "بي_زيبكين_ثريد_لوكال_اسحب_زيبكين_اترس": "py_zipkin.thread_local.pop_zipkin_attrs",
    "بي_زيبكين_ثريد_لوكال_بوش_زيبكين_اترس": "py_zipkin.thread_local.push_zipkin_attrs",
    "بي_زيبكين_ثريد_لوكال_جلب_ثريد_لوكال_زيبكين_اترس": "py_zipkin.thread_local.get_thread_local_zipkin_attrs",
    "بي_زيبكين_ثريد_لوكال_جلب_ثريد_لوكال_سبان_ستوراج": "py_zipkin.thread_local.get_thread_local_span_storage",
    "بي_زيبكين_ثريد_لوكال_جلب_زيبكين_اترس": "py_zipkin.thread_local.get_zipkin_attrs",
    "بي_زيبكين_ريكويست_هيلبيرس_إنشاء_هتب_هيديرس": "py_zipkin.request_helpers.create_http_headers",
    "بي_زيبكين_ريكويست_هيلبيرس_ب3جسون": "py_zipkin.request_helpers.B3JSON",
    "بي_زيبكين_ريكويست_هيلبيرس_يكستراكت_زيبكين_اترس_فروم_هيديرس": "py_zipkin.request_helpers.extract_zipkin_attrs_from_headers",
    "بي_زيبكين_زيبكين_إنشاء_هتب_هيديرس_فور_جديد_سبان": "py_zipkin.zipkin.create_http_headers_for_new_span",
    "بي_زيبكين_زيبكين_زيبكين_سبان": "py_zipkin.zipkin.zipkin_span",
    "بي_زيبكين_زيبكين_زيبكين_سبان_أضف_انوتاتيون": "py_zipkin.zipkin.zipkin_span.add_annotation",
    "بي_زيبكين_زيبكين_زيبكين_سبان_أضف_سا_بيناري_انوتاتيون": "py_zipkin.zipkin.zipkin_span.add_sa_binary_annotation",
    "بي_زيبكين_زيبكين_زيبكين_سبان_إيقاف": "py_zipkin.zipkin.zipkin_span.stop",
    "بي_زيبكين_زيبكين_زيبكين_سبان_بدء": "py_zipkin.zipkin.zipkin_span.start",
    "بي_زيبكين_زيبكين_زيبكين_سبان_جلب_تراسير": "py_zipkin.zipkin.zipkin_span.get_tracer",
    "بي_زيبكين_زيبكين_زيبكين_سبان_حدّث_بيناري_انوتاتيونس": "py_zipkin.zipkin.zipkin_span.update_binary_annotations",
    "بي_زيبكين_زيبكين_زيبكين_سبان_وفيريد_سبان_اسم": "py_zipkin.zipkin.zipkin_span.override_span_name",
    "بي_زيبكين_زيبكين_زيبكين_سيرفير_سبان": "py_zipkin.zipkin.zipkin_server_span",
    "بي_زيبكين_زيبكين_زيبكين_كلينت_سبان": "py_zipkin.zipkin.zipkin_client_span",
    "بي_زيبكين_ستوراج_افتراضي_سبان_ستوراج": "py_zipkin.storage.default_span_storage",
    "بي_زيبكين_ستوراج_تراسير": "py_zipkin.storage.Tracer",
    "بي_زيبكين_ستوراج_تراسير_أضف_سبان": "py_zipkin.storage.Tracer.add_span",
    "بي_زيبكين_ستوراج_تراسير_اسحب_زيبكين_اترس": "py_zipkin.storage.Tracer.pop_zipkin_attrs",
    "بي_زيبكين_ستوراج_تراسير_امسح": "py_zipkin.storage.Tracer.clear",
    "بي_زيبكين_ستوراج_تراسير_انسخ": "py_zipkin.storage.Tracer.copy",
    "بي_زيبكين_ستوراج_تراسير_بوش_زيبكين_اترس": "py_zipkin.storage.Tracer.push_zipkin_attrs",
    "بي_زيبكين_ستوراج_تراسير_جلب_زيبكين_اترس": "py_zipkin.storage.Tracer.get_zipkin_attrs",
    "بي_زيبكين_ستوراج_تراسير_جلب_سبانس": "py_zipkin.storage.Tracer.get_spans",
    "بي_زيبكين_ستوراج_تراسير_زيبكين_سبان": "py_zipkin.storage.Tracer.zipkin_span",
    "بي_زيبكين_ستوراج_تراسير_ضبط_ترانسبورت_كونفيجوريد": "py_zipkin.storage.Tracer.set_transport_configured",
    "بي_زيبكين_ستوراج_تراسير_هل_ترانسبورت_كونفيجوريد": "py_zipkin.storage.Tracer.is_transport_configured",
    "بي_زيبكين_ستوراج_ثريد_لوكال_ستاك": "py_zipkin.storage.ThreadLocalStack",
    "بي_زيبكين_ستوراج_جلب_افتراضي_تراسير": "py_zipkin.storage.get_default_tracer",
    "بي_زيبكين_ستوراج_سبان_ستوراج": "py_zipkin.storage.SpanStorage",
    "بي_زيبكين_ستوراج_ستاك": "py_zipkin.storage.Stack",
    "بي_زيبكين_ستوراج_ستاك_اسحب": "py_zipkin.storage.Stack.pop",
    "بي_زيبكين_ستوراج_ستاك_انسخ": "py_zipkin.storage.Stack.copy",
    "بي_زيبكين_ستوراج_ستاك_بوش": "py_zipkin.storage.Stack.push",
    "بي_زيبكين_ستوراج_ستاك_جلب": "py_zipkin.storage.Stack.get",
    "بي_زيبكين_ستوراج_ضبط_افتراضي_تراسير": "py_zipkin.storage.set_default_tracer",
    "بي_زيبكين_ستوراج_يملك_افتراضي_تراسير": "py_zipkin.storage.has_default_tracer",
    "بي_زيبكين_وتيل_إنشاء_اترس_فور_سبان": "py_zipkin.util.create_attrs_for_span",
    "بي_زيبكين_وتيل_جينيرات_عشوائي_128_بيت_نص": "py_zipkin.util.generate_random_128bit_string",
    "بي_زيبكين_وتيل_جينيرات_عشوائي_64_بيت_نص": "py_zipkin.util.generate_random_64bit_string",
    "بي_زيبكين_وتيل_زيبكين_اترس": "py_zipkin.util.ZipkinAttrs",
    "بي_زيبكين_وتيل_سيجنيد_صحيح_إلى_ونسيجنيد_هيكس": "py_zipkin.util.signed_int_to_unsigned_hex",
    "بي_زيبكين_وتيل_ونسيجنيد_هيكس_إلى_سيجنيد_صحيح": "py_zipkin.util.unsigned_hex_to_signed_int",
    "بي_زيبكين_ينسترومينتاتيونس_بيثون_ثريدس_باتش_ثريدينج": "py_zipkin.instrumentations.python_threads.patch_threading",
    "بي_زيبكين_ينسترومينتاتيونس_بيثون_ثريدس_ونباتش_ثريدينج": "py_zipkin.instrumentations.python_threads.unpatch_threading",
    "بي_زيبكين_ينكودينج_بروتوبوف_إنشاء_بروتوبوف_سبان": "py_zipkin.encoding.protobuf.create_protobuf_span",
    "بي_زيبكين_ينكودينج_بروتوبوف_بروتوبوف_سبان_ارجس_قاموس": "py_zipkin.encoding.protobuf.ProtobufSpanArgsDict",
    "بي_زيبكين_ينكودينج_بروتوبوف_زيبكين_ب_2_انوتاتيون": "py_zipkin.encoding.protobuf.zipkin_pb2.Annotation",
    "بي_زيبكين_ينكودينج_بروتوبوف_زيبكين_ب_2_ريبورت_ريسبونس": "py_zipkin.encoding.protobuf.zipkin_pb2.ReportResponse",
    "بي_زيبكين_ينكودينج_بروتوبوف_زيبكين_ب_2_سبان": "py_zipkin.encoding.protobuf.zipkin_pb2.Span",
    "بي_زيبكين_ينكودينج_بروتوبوف_زيبكين_ب_2_قائمة_من_سبانس": "py_zipkin.encoding.protobuf.zipkin_pb2.ListOfSpans",
    "بي_زيبكين_ينكودينج_بروتوبوف_زيبكين_ب_2_يندبوينت": "py_zipkin.encoding.protobuf.zipkin_pb2.Endpoint",
    "بي_زيبكين_ينكودينج_بروتوبوف_ينستاليد": "py_zipkin.encoding.protobuf.installed",
    "بي_زيبكين_ينكودينج_بروتوبوف_ينكود_ب_قائمة": "py_zipkin.encoding.protobuf.encode_pb_list",
    "بي_زيبكين_ينكودينج_ديتيكت_سبان_فيرسيون_اند_ينكودينج": "py_zipkin.encoding.detect_span_version_and_encoding",
    "بي_زيبكين_ينكودينج_كونفيرت_سبانس": "py_zipkin.encoding.convert_spans",
}

PY_ZIPKIN_CONSTS = {
    "بي_زيبكين_تسجيل_هيلبير_تسجيل_END_KEY": "py_zipkin.logging_helper.LOGGING_END_KEY",
    "بي_زيبكين_تسجيل_هيلبير_زيبكين_باتش_سيندير_MAX_بورتيون_SIZE": "py_zipkin.logging_helper.ZipkinBatchSender.MAX_PORTION_SIZE",
    "بي_زيبكين_زيبكين_ERROR_KEY": "py_zipkin.zipkin.ERROR_KEY",
    "بي_زيبكين_ستوراج_TYPE_تشيكينج": "py_zipkin.storage.TYPE_CHECKING",
}

IMPORT_MODULES = ['py_zipkin', 'py_zipkin.encoding', 'py_zipkin.encoding.protobuf', 'py_zipkin.encoding.protobuf.zipkin_pb2', 'py_zipkin.exception', 'py_zipkin.instrumentations.python_threads', 'py_zipkin.logging_helper', 'py_zipkin.request_helpers', 'py_zipkin.storage', 'py_zipkin.thread_local', 'py_zipkin.transport', 'py_zipkin.util', 'py_zipkin.zipkin']
IMPORT_CHECK = r"(?<![\w.])(?:py_zipkin)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PY_ZIPKIN_HELP = [
    "# py_zipkin - مكتبة py_zipkin للغة APL",
]

_PY_ZIPKIN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _py_zipkin_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PY_ZIPKIN_CONSTS:
        return PY_ZIPKIN_CONSTS[word]
    if word in PY_ZIPKIN_FUNCS:
        return PY_ZIPKIN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PY_ZIPKIN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PY_ZIPKIN_TOKEN.sub(_py_zipkin_replace, text)
