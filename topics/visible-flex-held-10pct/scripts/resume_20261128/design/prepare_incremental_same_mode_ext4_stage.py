#!/usr/bin/env python3
"""Prepare an original accepted same-mode stage with explicit incremental QR.

The complete accepted-field, joined-owner, full saved-cubic secant, mean,
literal-state and scientific-argument gates are the frozen ordinary preparer.
Only the next actual execution source and its complete phase budget are
selected explicitly. This source cannot turn a metric-failing field into an
accepted anchor, and does not run a core, RHS, Jacobian or BVP.
"""
import hashlib
import inspect
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import prepare_complete_same_mode_ext4_stage as previous
import prefix_incremental_complete_ext4_driver as incremental

EXPECTED_PREPARATION = '40ab1676aa142e13992658674ad949bde3550cccc0802aadfcdd8474a354e492'
EXPECTED_INCREMENTAL = '15a42bd459b9ba1f445fc5044908827697b6cd5edcf151ea2521fd13e217d603'
EXPECTED_BUDGET = '8593fa9cb7259a6fbfdb7af13ade51138d40a695699b9e1cec2499c69e36c4f3'
DERIVATION = {}


def preparation_sources():
    actual = incremental.sources()
    for module, expected in ((previous, EXPECTED_PREPARATION),
                             (incremental, EXPECTED_INCREMENTAL),
                             (incremental.selected_budget, EXPECTED_BUDGET)):
        if previous.sha(module.__file__) != expected:
            raise ValueError('A frozen accepted-stage source changed: ' + module.__file__)
        actual[str(Path(module.__file__).resolve())] = expected
    actual[str(Path(__file__).resolve())] = previous.sha(__file__)
    return actual


def build():
    preparation_sources()
    source = inspect.getsource(previous.main)
    edits = [
        ("entry = HERE / 'prefix_complete_ext4_stage_rhs_driver.py'",
         "entry = HERE / 'prefix_incremental_complete_ext4_driver.py'"),
        ("    source_hashes = dict(template['source_hashes'])",
         "    source_hashes = dict(template['source_hashes'])\n"
         "    source_hashes.update(_explicit_preparation_sources())"),
        ("kind='one_original_same_mode_complete_ext4_material_stage_prepared'",
         "kind='one_original_same_mode_incremental_complete_ext4_material_stage_prepared'"),
        ("        initial_header_evidence=header, initial_header_resource_estimate=estimate,",
         "        initial_header_evidence=header, initial_header_resource_estimate=estimate,\n"
         "        explicit_incremental_execution_source=reference(entry),\n"
         "        explicit_incremental_budget_source=reference(budget.__file__),\n"
         "        original_accepted_stage_preparation_source=reference(_original_preparation.__file__),\n"
         "        preparation_source_derivation=dict(_preparation_derivation),\n"
         "        original_full_warm_RAM_policy_selected=False,\n"
         "        original_nonlinear_miscellaneous_external_and_disk_allowances_retained=True,"),
    ]
    changed = source
    for before, after in edits:
        if changed.count(before) != 1:
            raise ValueError('The exact accepted-stage preparation anchor changed')
        changed = changed.replace(before, after)
    inverse = changed
    for before, after in reversed(edits):
        if inverse.count(after) != 1:
            raise ValueError('An accepted-stage preparation selection is ambiguous')
        inverse = inverse.replace(after, before)
    if inverse != source:
        raise ValueError('An undeclared accepted-stage preparation change occurred')
    DERIVATION.clear()
    DERIVATION.update(
        original_main_sha256=hashlib.sha256(source.encode()).hexdigest(),
        selected_main_sha256=hashlib.sha256(changed.encode()).hexdigest(),
        exact_source_and_metadata_changes=[dict(before=a, after=b) for a, b in edits],
        inverse_restores_entire_original_main=True,
        actual_accepted_original_and_joined_owner_gates_unchanged=True,
        original_full_state_and_same_mode_secant_unchanged=True,
        original_strict_scientific_arguments_unchanged=True)
    namespace = dict(previous.main.__globals__)
    namespace.update(
        __file__=__file__, __doc__=__doc__,
        budget=incremental.selected_budget,
        EXPECTED_ENTRY=EXPECTED_INCREMENTAL, EXPECTED_BUDGET=EXPECTED_BUDGET,
        _explicit_preparation_sources=preparation_sources,
        _original_preparation=previous, _preparation_derivation=DERIVATION)
    exec(compile(changed, '<explicit-incremental-accepted-stage-preparation>', 'exec'), namespace)
    return namespace['main']


def describe():
    build()
    return dict(
        kind='explicit_incremental_original_accepted_same_mode_preparation_source',
        source=previous.reference(__file__), source_hashes=preparation_sources(),
        derivation=DERIVATION,
        metadata_preparation_requires_a_genuinely_accepted_complete_source=True,
        no_unaccepted_field_or_secant_anchor_accepted=True,
        existing_execution_or_queued_command_modified=False,
        no_core_RHS_Jacobian_BVP_or_predictor_called=True)


def main():
    if sys.argv[1:] == ['--describe']:
        print(json.dumps(describe(), indent=2, allow_nan=False))
        return 0
    return build()()


if __name__ == '__main__':
    sys.exit(main())
