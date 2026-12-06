# مكتبة py_zipkin للغة APL

مكتبة py_zipkin للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `py_zipkin`.

## التثبيت

```
عمار مكتبة تحميل py_zipkin
```

أو من داخل مشروعك:

```apl
استورد py_zipkin
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `py_zipkin`، فلازم تكون متسطبة:

```
pip install py-zipkin
```

## الكلمات اللي بتضيفها

**79 عنصراً عربياً** (الدوال: 75، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بي_زيبكين_استثناء_زيبكين_خطأ` | `py_zipkin.exception.ZipkinError` | دالة |
| `بي_زيبكين_ترانسبورت_أساس_ترانسبورت_هاندلير` | `py_zipkin.transport.BaseTransportHandler` | دالة |
| `بي_زيبكين_ترانسبورت_أساس_ترانسبورت_هاندلير_جلب_أقصى_بيلود_بايتات` | `py_zipkin.transport.BaseTransportHandler.get_max_payload_bytes` | دالة |
| `بي_زيبكين_ترانسبورت_أساس_ترانسبورت_هاندلير_سيند` | `py_zipkin.transport.BaseTransportHandler.send` | دالة |
| `بي_زيبكين_ترانسبورت_سيمبل_HTTP_ترانسبورت` | `py_zipkin.transport.SimpleHTTPTransport` | دالة |
| `بي_زيبكين_ترانسبورت_سيمبل_HTTP_ترانسبورت_جلب_أقصى_بيلود_بايتات` | `py_zipkin.transport.SimpleHTTPTransport.get_max_payload_bytes` | دالة |
| `بي_زيبكين_ترانسبورت_سيمبل_HTTP_ترانسبورت_سيند` | `py_zipkin.transport.SimpleHTTPTransport.send` | دالة |
| `بي_زيبكين_ترانسبورت_ونكنون_ينكودينج` | `py_zipkin.transport.UnknownEncoding` | دالة |
| `بي_زيبكين_تسجيل_هيلبير_زيبكين_باتش_سيندير` | `py_zipkin.logging_helper.ZipkinBatchSender` | دالة |
| `بي_زيبكين_تسجيل_هيلبير_زيبكين_باتش_سيندير_أضف_سبان` | `py_zipkin.logging_helper.ZipkinBatchSender.add_span` | دالة |
| `بي_زيبكين_تسجيل_هيلبير_زيبكين_باتش_سيندير_فلوش` | `py_zipkin.logging_helper.ZipkinBatchSender.flush` | دالة |
| `بي_زيبكين_تسجيل_هيلبير_زيبكين_تسجيل_كونتيكست` | `py_zipkin.logging_helper.ZipkinLoggingContext` | دالة |
| `بي_زيبكين_تسجيل_هيلبير_زيبكين_تسجيل_كونتيكست_إيقاف` | `py_zipkin.logging_helper.ZipkinLoggingContext.stop` | دالة |
| `بي_زيبكين_تسجيل_هيلبير_زيبكين_تسجيل_كونتيكست_بدء` | `py_zipkin.logging_helper.ZipkinLoggingContext.start` | دالة |
| `بي_زيبكين_تسجيل_هيلبير_زيبكين_تسجيل_كونتيكست_يميت_سبانس` | `py_zipkin.logging_helper.ZipkinLoggingContext.emit_spans` | دالة |
| `بي_زيبكين_ثريد_لوكال_اسحب_زيبكين_اترس` | `py_zipkin.thread_local.pop_zipkin_attrs` | دالة |
| `بي_زيبكين_ثريد_لوكال_بوش_زيبكين_اترس` | `py_zipkin.thread_local.push_zipkin_attrs` | دالة |
| `بي_زيبكين_ثريد_لوكال_جلب_ثريد_لوكال_زيبكين_اترس` | `py_zipkin.thread_local.get_thread_local_zipkin_attrs` | دالة |
| `بي_زيبكين_ثريد_لوكال_جلب_ثريد_لوكال_سبان_ستوراج` | `py_zipkin.thread_local.get_thread_local_span_storage` | دالة |
| `بي_زيبكين_ثريد_لوكال_جلب_زيبكين_اترس` | `py_zipkin.thread_local.get_zipkin_attrs` | دالة |
| `بي_زيبكين_ريكويست_هيلبيرس_إنشاء_هتب_هيديرس` | `py_zipkin.request_helpers.create_http_headers` | دالة |
| `بي_زيبكين_ريكويست_هيلبيرس_ب3جسون` | `py_zipkin.request_helpers.B3JSON` | دالة |
| `بي_زيبكين_ريكويست_هيلبيرس_يكستراكت_زيبكين_اترس_فروم_هيديرس` | `py_zipkin.request_helpers.extract_zipkin_attrs_from_headers` | دالة |
| `بي_زيبكين_زيبكين_إنشاء_هتب_هيديرس_فور_جديد_سبان` | `py_zipkin.zipkin.create_http_headers_for_new_span` | دالة |
| `بي_زيبكين_زيبكين_زيبكين_سبان` | `py_zipkin.zipkin.zipkin_span` | دالة |
| `بي_زيبكين_زيبكين_زيبكين_سبان_أضف_انوتاتيون` | `py_zipkin.zipkin.zipkin_span.add_annotation` | دالة |
| `بي_زيبكين_زيبكين_زيبكين_سبان_أضف_سا_بيناري_انوتاتيون` | `py_zipkin.zipkin.zipkin_span.add_sa_binary_annotation` | دالة |
| `بي_زيبكين_زيبكين_زيبكين_سبان_إيقاف` | `py_zipkin.zipkin.zipkin_span.stop` | دالة |
| `بي_زيبكين_زيبكين_زيبكين_سبان_بدء` | `py_zipkin.zipkin.zipkin_span.start` | دالة |
| `بي_زيبكين_زيبكين_زيبكين_سبان_جلب_تراسير` | `py_zipkin.zipkin.zipkin_span.get_tracer` | دالة |
| `بي_زيبكين_زيبكين_زيبكين_سبان_حدّث_بيناري_انوتاتيونس` | `py_zipkin.zipkin.zipkin_span.update_binary_annotations` | دالة |
| `بي_زيبكين_زيبكين_زيبكين_سبان_وفيريد_سبان_اسم` | `py_zipkin.zipkin.zipkin_span.override_span_name` | دالة |
| `بي_زيبكين_زيبكين_زيبكين_سيرفير_سبان` | `py_zipkin.zipkin.zipkin_server_span` | دالة |
| `بي_زيبكين_زيبكين_زيبكين_كلينت_سبان` | `py_zipkin.zipkin.zipkin_client_span` | دالة |
| `بي_زيبكين_ستوراج_افتراضي_سبان_ستوراج` | `py_zipkin.storage.default_span_storage` | دالة |
| `بي_زيبكين_ستوراج_تراسير` | `py_zipkin.storage.Tracer` | دالة |
| `بي_زيبكين_ستوراج_تراسير_أضف_سبان` | `py_zipkin.storage.Tracer.add_span` | دالة |
| `بي_زيبكين_ستوراج_تراسير_اسحب_زيبكين_اترس` | `py_zipkin.storage.Tracer.pop_zipkin_attrs` | دالة |
| `بي_زيبكين_ستوراج_تراسير_امسح` | `py_zipkin.storage.Tracer.clear` | دالة |
| `بي_زيبكين_ستوراج_تراسير_انسخ` | `py_zipkin.storage.Tracer.copy` | دالة |
| `بي_زيبكين_ستوراج_تراسير_بوش_زيبكين_اترس` | `py_zipkin.storage.Tracer.push_zipkin_attrs` | دالة |
| `بي_زيبكين_ستوراج_تراسير_جلب_زيبكين_اترس` | `py_zipkin.storage.Tracer.get_zipkin_attrs` | دالة |
| `بي_زيبكين_ستوراج_تراسير_جلب_سبانس` | `py_zipkin.storage.Tracer.get_spans` | دالة |
| `بي_زيبكين_ستوراج_تراسير_زيبكين_سبان` | `py_zipkin.storage.Tracer.zipkin_span` | دالة |
| `بي_زيبكين_ستوراج_تراسير_ضبط_ترانسبورت_كونفيجوريد` | `py_zipkin.storage.Tracer.set_transport_configured` | دالة |
| `بي_زيبكين_ستوراج_تراسير_هل_ترانسبورت_كونفيجوريد` | `py_zipkin.storage.Tracer.is_transport_configured` | دالة |
| `بي_زيبكين_ستوراج_ثريد_لوكال_ستاك` | `py_zipkin.storage.ThreadLocalStack` | دالة |
| `بي_زيبكين_ستوراج_جلب_افتراضي_تراسير` | `py_zipkin.storage.get_default_tracer` | دالة |
| `بي_زيبكين_ستوراج_سبان_ستوراج` | `py_zipkin.storage.SpanStorage` | دالة |
| `بي_زيبكين_ستوراج_ستاك` | `py_zipkin.storage.Stack` | دالة |
| `بي_زيبكين_ستوراج_ستاك_اسحب` | `py_zipkin.storage.Stack.pop` | دالة |
| `بي_زيبكين_ستوراج_ستاك_انسخ` | `py_zipkin.storage.Stack.copy` | دالة |
| `بي_زيبكين_ستوراج_ستاك_بوش` | `py_zipkin.storage.Stack.push` | دالة |
| `بي_زيبكين_ستوراج_ستاك_جلب` | `py_zipkin.storage.Stack.get` | دالة |
| `بي_زيبكين_ستوراج_ضبط_افتراضي_تراسير` | `py_zipkin.storage.set_default_tracer` | دالة |
| `بي_زيبكين_ستوراج_يملك_افتراضي_تراسير` | `py_zipkin.storage.has_default_tracer` | دالة |
| `بي_زيبكين_وتيل_إنشاء_اترس_فور_سبان` | `py_zipkin.util.create_attrs_for_span` | دالة |
| `بي_زيبكين_وتيل_جينيرات_عشوائي_128_بيت_نص` | `py_zipkin.util.generate_random_128bit_string` | دالة |
| `بي_زيبكين_وتيل_جينيرات_عشوائي_64_بيت_نص` | `py_zipkin.util.generate_random_64bit_string` | دالة |
| `بي_زيبكين_وتيل_زيبكين_اترس` | `py_zipkin.util.ZipkinAttrs` | دالة |
| `بي_زيبكين_وتيل_سيجنيد_صحيح_إلى_ونسيجنيد_هيكس` | `py_zipkin.util.signed_int_to_unsigned_hex` | دالة |
| `بي_زيبكين_وتيل_ونسيجنيد_هيكس_إلى_سيجنيد_صحيح` | `py_zipkin.util.unsigned_hex_to_signed_int` | دالة |
| `بي_زيبكين_ينسترومينتاتيونس_بيثون_ثريدس_باتش_ثريدينج` | `py_zipkin.instrumentations.python_threads.patch_threading` | دالة |
| `بي_زيبكين_ينسترومينتاتيونس_بيثون_ثريدس_ونباتش_ثريدينج` | `py_zipkin.instrumentations.python_threads.unpatch_threading` | دالة |
| `بي_زيبكين_ينكودينج_بروتوبوف_إنشاء_بروتوبوف_سبان` | `py_zipkin.encoding.protobuf.create_protobuf_span` | دالة |
| `بي_زيبكين_ينكودينج_بروتوبوف_بروتوبوف_سبان_ارجس_قاموس` | `py_zipkin.encoding.protobuf.ProtobufSpanArgsDict` | دالة |
| `بي_زيبكين_ينكودينج_بروتوبوف_زيبكين_ب_2_انوتاتيون` | `py_zipkin.encoding.protobuf.zipkin_pb2.Annotation` | دالة |
| `بي_زيبكين_ينكودينج_بروتوبوف_زيبكين_ب_2_ريبورت_ريسبونس` | `py_zipkin.encoding.protobuf.zipkin_pb2.ReportResponse` | دالة |
| `بي_زيبكين_ينكودينج_بروتوبوف_زيبكين_ب_2_سبان` | `py_zipkin.encoding.protobuf.zipkin_pb2.Span` | دالة |
| `بي_زيبكين_ينكودينج_بروتوبوف_زيبكين_ب_2_قائمة_من_سبانس` | `py_zipkin.encoding.protobuf.zipkin_pb2.ListOfSpans` | دالة |
| `بي_زيبكين_ينكودينج_بروتوبوف_زيبكين_ب_2_يندبوينت` | `py_zipkin.encoding.protobuf.zipkin_pb2.Endpoint` | دالة |
| `بي_زيبكين_ينكودينج_بروتوبوف_ينستاليد` | `py_zipkin.encoding.protobuf.installed` | دالة |
| `بي_زيبكين_ينكودينج_بروتوبوف_ينكود_ب_قائمة` | `py_zipkin.encoding.protobuf.encode_pb_list` | دالة |
| `بي_زيبكين_ينكودينج_ديتيكت_سبان_فيرسيون_اند_ينكودينج` | `py_zipkin.encoding.detect_span_version_and_encoding` | دالة |
| `بي_زيبكين_ينكودينج_كونفيرت_سبانس` | `py_zipkin.encoding.convert_spans` | دالة |
| `بي_زيبكين_تسجيل_هيلبير_تسجيل_END_KEY` | `py_zipkin.logging_helper.LOGGING_END_KEY` | ثابت |
| `بي_زيبكين_تسجيل_هيلبير_زيبكين_باتش_سيندير_MAX_بورتيون_SIZE` | `py_zipkin.logging_helper.ZipkinBatchSender.MAX_PORTION_SIZE` | ثابت |
| `بي_زيبكين_زيبكين_ERROR_KEY` | `py_zipkin.zipkin.ERROR_KEY` | ثابت |
| `بي_زيبكين_ستوراج_TYPE_تشيكينج` | `py_zipkin.storage.TYPE_CHECKING` | ثابت |
