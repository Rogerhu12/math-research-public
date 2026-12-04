"""Apply the zero-face history reader to the measured D150 operators and fields."""
from pathlib import Path
import inspect
import json
import textwrap

import amplitude_D150_actual45_control_replayed_event_4f20805d as producer
import amplitude_H040_actual_zero_face_history_import_4f20805d as common


def bind_body(function, replacements, environment):
    """Keep the original algorithm and change only the listed body bindings."""
    original = textwrap.dedent(inspect.getsource(function))
    source = original
    for before, after in replacements:
        common.require(source.count(before) == 1, "Unexpected source declaration " + before)
        source = source.replace(before, after, 1)
    recovered = source
    for before, after in reversed(replacements):
        common.require(recovered.count(after) == 1, "Ambiguous D150 declaration " + after)
        recovered = recovered.replace(after, before, 1)
    common.require(recovered == original, "Changed unrelated history algorithm")
    namespace = dict(function.__globals__, **environment)
    exec(compile(source, str(Path(__file__)), "exec"), namespace)
    return namespace[function.__name__]


def prepared_wrapper(history, original_prepare, spec):
    read = bind_body(common.checked_boundary, [
        ("doc['body_size'] == 'H150' and doc['h_mm'] == model.h == .4",
         "doc['body_size'] == identity['size'] == 'D150' and doc['h_mm'] == model.h == .6 "
         "and model.scale == identity['scale'] and model.target_reference_contract == identity['target_reference_contract']"),
    ], {"actual_event": producer})

    def checked(a, source, module, model, rules, temporary):
        doc, x, gradients, tangents, proof = read(a, source, module, model, rules, temporary)
        common.require(doc["event_contract"] == source["event_contract"]
                       and doc["corrected_field"] == source["actual_corrected_field"]
                       and doc["source_ancestry"]["accepted_previous"] == source["actual_previous_parent"],
                       "D150 event field or actual predecessor differs")
        return doc, x, gradients, tangents, proof

    advance = bind_body(common.import_prefix, [
        ("identity['h_mm'] == model.h == .4",
         "identity['size'] == 'D150' and identity['scale'] == model.scale and identity['h_mm'] == model.h == .6"),
        ("schema='q151-canonical-F5-thickness-actual-phase-history-v1'",
         "schema='q151-D150-canonical-F5-actual-phase-history-v1'"),
        ("size='H150', scale=1.", "size='D150', scale=model.scale"),
    ], {"checked_boundary": checked})

    def prepare(a, plan, documents, temporary, target_h):
        result = original_prepare(a, plan, documents, temporary, target_h)
        actual = json.loads((a.out / "D150_complete_control_replay.json").read_bytes())
        rows = json.loads((a.out / "D150_original_40_45_control_replay.json").read_bytes())
        common.require(actual["complete_control_replay_passed"] and
                       rows["producer"] == spec["original_stopped_history"] and
                       [s["degree"] for s in rows["states"]] == [40,45], "D150 original controls or parents")
        advance(history, a, *result[:4], temporary, spec)
        return result

    return prepare
