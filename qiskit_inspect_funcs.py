"""مولّد تلقائياً — مكتبة qiskit_inspect لـ APL.

مكتبة qiskit_inspect للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية qiskit_inspect، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

QISKIT_INSPECT_FUNCS = {
    "قيسكيت_ينسبيكت_اسيرتيونس_اسيرت_بروبابيليتيس_أغلق": "qiskit_inspect.assertions.assert_probabilities_close",
    "قيسكيت_ينسبيكت_اسيرتيونس_اسيرت_حالة_يكويف": "qiskit_inspect.assertions.assert_state_equiv",
    "قيسكيت_ينسبيكت_اسيرتيونس_اسيرت_كاونتس_أغلق": "qiskit_inspect.assertions.assert_counts_close",
    "قيسكيت_ينسبيكت_اناليتيكس_إجمالي_فارياتيون_ديستانك": "qiskit_inspect.analytics.total_variation_distance",
    "قيسكيت_ينسبيكت_اناليتيكس_بريفيكس_إجمالي_فارياتيون_ديستانسيس": "qiskit_inspect.analytics.prefix_total_variation_distances",
    "قيسكيت_ينسبيكت_اناليتيكس_بريفيكس_جينسين_شانون_ديفيرجينسيس": "qiskit_inspect.analytics.prefix_jensen_shannon_divergences",
    "قيسكيت_ينسبيكت_اناليتيكس_بريفيكس_شانون_ينتروبيس": "qiskit_inspect.analytics.prefix_shannon_entropies",
    "قيسكيت_ينسبيكت_اناليتيكس_بريفيكس_كروس_ينتروبيس": "qiskit_inspect.analytics.prefix_cross_entropies",
    "قيسكيت_ينسبيكت_اناليتيكس_بريفيكس_كولباك_ليبلير_ديفيرجينسيس": "qiskit_inspect.analytics.prefix_kullback_leibler_divergences",
    "قيسكيت_ينسبيكت_اناليتيكس_بريفيكس_هيلينجير_ديستانسيس": "qiskit_inspect.analytics.prefix_hellinger_distances",
    "قيسكيت_ينسبيكت_اناليتيكس_تراك_شانون_ينتروبي_ويث_سامبلير": "qiskit_inspect.analytics.trace_shannon_entropy_with_sampler",
    "قيسكيت_ينسبيكت_اناليتيكس_تراك_شانون_ينتروبي_ويث_ستاتيفيكتور": "qiskit_inspect.analytics.trace_shannon_entropy_with_statevector",
    "قيسكيت_ينسبيكت_اناليتيكس_جينسين_شانون_ديفيرجينك": "qiskit_inspect.analytics.jensen_shannon_divergence",
    "قيسكيت_ينسبيكت_اناليتيكس_شانون_ينتروبي": "qiskit_inspect.analytics.shannon_entropy",
    "قيسكيت_ينسبيكت_اناليتيكس_كروس_ينتروبي": "qiskit_inspect.analytics.cross_entropy",
    "قيسكيت_ينسبيكت_اناليتيكس_كولباك_ليبلير_ديفيرجينك": "qiskit_inspect.analytics.kullback_leibler_divergence",
    "قيسكيت_ينسبيكت_اناليتيكس_هيلينجير_ديستانك": "qiskit_inspect.analytics.hellinger_distance",
    "قيسكيت_ينسبيكت_باكيند_تراك_تراك_بروبابيليتيس_ويث_اير": "qiskit_inspect.backend_trace.trace_probabilities_with_aer",
    "قيسكيت_ينسبيكت_باكيند_تراك_تراك_بروبابيليتيس_ويث_سامبلير": "qiskit_inspect.backend_trace.trace_probabilities_with_sampler",
    "قيسكيت_ينسبيكت_باكيند_تراك_تراك_بروبابيليتيس_ويث_ستاتيفيكتور_يكساكت": "qiskit_inspect.backend_trace.trace_probabilities_with_statevector_exact",
    "قيسكيت_ينسبيكت_باكيند_تراك_تراك_ستاتيفيكتورس_ويث_ستاتيفيكتور_يكساكت": "qiskit_inspect.backend_trace.trace_statevectors_with_statevector_exact",
    "قيسكيت_ينسبيكت_باكيند_تراك_تراك_كاونتس_ويث_اير": "qiskit_inspect.backend_trace.trace_counts_with_aer",
    "قيسكيت_ينسبيكت_باكيند_تراك_تراك_كاونتس_ويث_سامبلير": "qiskit_inspect.backend_trace.trace_counts_with_sampler",
    "قيسكيت_ينسبيكت_باكيند_تراك_تراك_مارجينال_بروبابيليتيس_ويث_سامبلير": "qiskit_inspect.backend_trace.trace_marginal_probabilities_with_sampler",
    "قيسكيت_ينسبيكت_باكيند_تراك_تراك_مارجينال_بروبابيليتيس_ويث_ستاتيفيكتور": "qiskit_inspect.backend_trace.trace_marginal_probabilities_with_statevector",
    "قيسكيت_ينسبيكت_باكيند_تراك_تراك_يكسبيكتاتيونس_ويث_ستاتيفيكتور": "qiskit_inspect.backend_trace.trace_expectations_with_statevector",
    "قيسكيت_ينسبيكت_باكيند_تراك_تراك_يكسبيكتاتيونس_ويث_يستيماتور": "qiskit_inspect.backend_trace.trace_expectations_with_estimator",
    "قيسكيت_ينسبيكت_باكيند_تراك_وبس_سبيك": "qiskit_inspect.backend_trace.ObsSpec",
    "قيسكيت_ينسبيكت_بروبابيليتيس_كانونيكاليز_بيتسترينج_مفتاح": "qiskit_inspect.probabilities.canonicalize_bitstring_key",
    "قيسكيت_ينسبيكت_بروبابيليتيس_نورماليز_بروبابيليتي_قاموس": "qiskit_inspect.probabilities.normalize_probability_dict",
    "قيسكيت_ينسبيكت_بريفيكس_بويلديرس_بويلد_بريفيكس_سيركويتس": "qiskit_inspect.prefix_builders.build_prefix_circuits",
    "قيسكيت_ينسبيكت_بريفيكس_بويلديرس_بويلد_بريفيكس_سيركويتس_فور_كوبيتس": "qiskit_inspect.prefix_builders.build_prefix_circuits_for_qubits",
    "قيسكيت_ينسبيكت_بريفيكس_بويلديرس_ميسوريمينت_تراكير": "qiskit_inspect.prefix_builders.MeasurementTracker",
    "قيسكيت_ينسبيكت_بريفيكس_بويلديرس_ميسوريمينت_تراكير_انسخ": "qiskit_inspect.prefix_builders.MeasurementTracker.copy",
    "قيسكيت_ينسبيكت_بريفيكس_بويلديرس_ميسوريمينت_تراكير_فور_سيزيس": "qiskit_inspect.prefix_builders.MeasurementTracker.for_sizes",
    "قيسكيت_ينسبيكت_بريفيكس_بويلديرس_ميسوريمينت_تراكير_كوبيتس_نيدينج_ميسوريمينت": "qiskit_inspect.prefix_builders.MeasurementTracker.qubits_needing_measurement",
    "قيسكيت_ينسبيكت_بريفيكس_بويلديرس_ميسوريمينت_تراكير_مارك_ميسوريد": "qiskit_inspect.prefix_builders.MeasurementTracker.mark_measured",
    "قيسكيت_ينسبيكت_بريفيكس_بويلديرس_ميسوريمينت_تراكير_نوت_وبيراتيون": "qiskit_inspect.prefix_builders.MeasurementTracker.note_operation",
    "قيسكيت_ينسبيكت_تراك_تسجيل_ينابل_تراك_تسجيل": "qiskit_inspect.trace_logging.enable_trace_logging",
    "قيسكيت_ينسبيكت_ديبوجير_تراك_ريكورد": "qiskit_inspect.debugger.TraceRecord",
    "قيسكيت_ينسبيكت_ديبوجير_تراك_ريكورد_إلى_قاموس": "qiskit_inspect.debugger.TraceRecord.to_dict",
    "قيسكيت_ينسبيكت_ديبوجير_سيركويت_ديبوجير": "qiskit_inspect.debugger.CircuitDebugger",
    "قيسكيت_ينسبيكت_ديبوجير_سيركويت_ديبوجير_تراك": "qiskit_inspect.debugger.CircuitDebugger.trace",
    "قيسكيت_ينسبيكت_ديبوجير_سيركويت_ديبوجير_تراك_اس_ديكتس": "qiskit_inspect.debugger.CircuitDebugger.trace_as_dicts",
    "قيسكيت_ينسبيكت_ديبوجير_سيركويت_ديبوجير_جلب_ريجيستير_قيمة": "qiskit_inspect.debugger.CircuitDebugger.get_register_value",
    "قيسكيت_ينسبيكت_ديبوجير_سيركويت_ديبوجير_ريسيت": "qiskit_inspect.debugger.CircuitDebugger.reset",
    "قيسكيت_ينسبيكت_ديبوجير_سيركويت_ديبوجير_ستيب": "qiskit_inspect.debugger.CircuitDebugger.step",
    "قيسكيت_ينسبيكت_ديبوجير_سيركويت_ديبوجير_شغّل_كل": "qiskit_inspect.debugger.CircuitDebugger.run_all",
    "قيسكيت_ينسبيكت_ديبوجير_سيركويت_ديبوجير_شغّل_ونتيل": "qiskit_inspect.debugger.CircuitDebugger.run_until",
    "قيسكيت_ينسبيكت_ديبوجير_سيركويت_ديبوجير_شغّل_ونتيل_فهرس": "qiskit_inspect.debugger.CircuitDebugger.run_until_index",
    "قيسكيت_ينسبيكت_ديبوجير_سيركويت_ديبوجير_شغّل_ونتيل_وب": "qiskit_inspect.debugger.CircuitDebugger.run_until_op",
    "قيسكيت_ينسبيكت_سامبلير_ريسولتس_كويرك_عدد_قيمة": "qiskit_inspect.sampler_results.coerce_count_value",
    "قيسكيت_ينسبيكت_سامبلير_ريسولتس_كويرك_كاونتس": "qiskit_inspect.sampler_results.coerce_counts",
    "قيسكيت_ينسبيكت_سامبلير_ريسولتس_مارجيناليز_كاونتس": "qiskit_inspect.sampler_results.marginalize_counts",
    "قيسكيت_ينسبيكت_سامبلير_ريسولتس_يكستراكت_إجمالي_شوتس": "qiskit_inspect.sampler_results.extract_total_shots",
    "قيسكيت_ينسبيكت_سامبلير_ريسولتس_يكستراكت_كاونتس": "qiskit_inspect.sampler_results.extract_counts",
    "قيسكيت_ينسبيكت_فيسوال_اسي_هيستوجرام": "qiskit_inspect.visual.ascii_histogram",
    "قيسكيت_ينسبيكت_فيسوال_بريتي_كيت": "qiskit_inspect.visual.pretty_ket",
    "قيسكيت_ينسبيكت_فيسوال_توب_امبليتوديس": "qiskit_inspect.visual.top_amplitudes",
    "قيسكيت_ينسبيكت_فيسوال_فورمات_كلاسيكال_بيتس": "qiskit_inspect.visual.format_classical_bits",
    "قيسكيت_ينسبيكت_يكسبورت_اكتب_تراك_جسون": "qiskit_inspect.export.write_trace_json",
    "قيسكيت_ينسبيكت_يكسبورت_اكتب_تراك_كسف": "qiskit_inspect.export.write_trace_csv",
    "قيسكيت_ينسبيكت_يكسبورت_اكتب_يكسبيكتاتيونس_جسون": "qiskit_inspect.export.write_expectations_json",
    "قيسكيت_ينسبيكت_يكسبورت_اكتب_يكسبيكتاتيونس_كسف": "qiskit_inspect.export.write_expectations_csv",
    "قيسكيت_ينسبيكت_يكسبورت_بروبابيليتيس_إلى_داتافرام": "qiskit_inspect.export.probabilities_to_dataframe",
    "قيسكيت_ينسبيكت_يكسبورت_تراك_ريكوردس_إلى_داتافرام": "qiskit_inspect.export.trace_records_to_dataframe",
    "قيسكيت_ينسبيكت_يكسبورت_كاونتس_إلى_داتافرام": "qiskit_inspect.export.counts_to_dataframe",
    "قيسكيت_ينسبيكت_يكسبورت_يكسبيكتاتيونس_إلى_داتافرام": "qiskit_inspect.export.expectations_to_dataframe",
}

QISKIT_INSPECT_CONSTS = {
    "قيسكيت_ينسبيكت_ديبوجير_TYPE_تشيكينج": "qiskit_inspect.debugger.TYPE_CHECKING",
    "قيسكيت_ينسبيكت_يكسبورت_TYPE_تشيكينج": "qiskit_inspect.export.TYPE_CHECKING",
}

IMPORT_MODULES = ['qiskit_inspect', 'qiskit_inspect.analytics', 'qiskit_inspect.assertions', 'qiskit_inspect.backend_trace', 'qiskit_inspect.debugger', 'qiskit_inspect.export', 'qiskit_inspect.prefix_builders', 'qiskit_inspect.probabilities', 'qiskit_inspect.sampler_results', 'qiskit_inspect.trace_logging', 'qiskit_inspect.visual']
IMPORT_CHECK = r"(?<![\w.])(?:qiskit_inspect)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

QISKIT_INSPECT_HELP = [
    "# qiskit_inspect - مكتبة qiskit_inspect للغة APL",
]

_QISKIT_INSPECT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _qiskit_inspect_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in QISKIT_INSPECT_CONSTS:
        return QISKIT_INSPECT_CONSTS[word]
    if word in QISKIT_INSPECT_FUNCS:
        return QISKIT_INSPECT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def QISKIT_INSPECT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _QISKIT_INSPECT_TOKEN.sub(_qiskit_inspect_replace, text)
