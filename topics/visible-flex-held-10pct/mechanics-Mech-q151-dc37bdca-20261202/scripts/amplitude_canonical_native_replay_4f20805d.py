"""Restore the already signed canonical native coordinate frame.

A fresh Grid may retain a strided native array, whereas its unchanged NPZ payload
reloads contiguously. FreeShell reductions can then choose a different rounding
order. Try only that literal serialization replay; both the fifteen native
columns and all original triangular rows must match their recorded hashes.
"""
import json
from pathlib import Path
import time

import numpy as np

import amplitude_multithickness_source_geometry_4f20805d as geom
import amplitude_canonical_material_F15_4f20805d as canonical

radial = geom.radial
require = geom.require
GRID_NAMES = ("q", "u", "w", "d", "dq", "dqq", "side", "polar", "polq", "polqq",
              "y0", "yr", "samples")


def describe(model, expected):
    g = model.grid
    arrays = {name: dict(sha256=radial.digest(getattr(g, name)),
                        shape=list(np.asarray(getattr(g, name)).shape),
                        strides=list(np.asarray(getattr(g, name)).strides),
                        C_contiguous=bool(np.asarray(getattr(g, name)).flags.c_contiguous),
                        F_contiguous=bool(np.asarray(getattr(g, name)).flags.f_contiguous))
              for name in GRID_NAMES}
    native = [radial.digest(v) for v in model.basis.extra]
    rows = [radial.digest(model.enrichment_coeff[label]) for label in canonical.LABELS]
    return dict(native_grid=arrays, centroid_mm=np.asarray(model.centroid).tolist(),
        weights_sha256=radial.digest(model.weights), area_mm2=model.area,
        native_canonical_extra_sha256=native, triangular_rows_sha256=rows,
        native_columns_equal=[x == y for x, y in zip(native, expected["native"], strict=True)],
        triangular_rows_equal=[x == y for x, y in zip(rows, expected["triangular"], strict=True)],
        triangular_values={label: np.asarray(model.enrichment_coeff[label]).tolist()
                           for label in canonical.LABELS},
        exact_original_coordinate_identity=(native == expected["native"] and rows == expected["triangular"]))


def construct(a, anchor):
    _, _, old0, basis = geom.hierarchy(a, anchor)
    old = geom.material(old0, .6)
    require(old.size == 2985 and old.h == .6 and old.scale == 1.,
            "Different canonical H150 native coordinate frame")
    return old0, basis, old, canonical.build(old)


def restore_hierarchy(a, anchor, geometry_docs):
    ca = geometry_docs["canonical_F15_geometry.json"]
    audit = geometry_docs["source_column_audit_progress.json"]
    expected = dict(native=ca["native_canonical_extra_sha256"],
                    triangular=ca["triangular_rows_sha256"])
    require(ca["material_geometry_identified"] and audit["all_source_nodes_complete"] and
            audit["all_normalized_columns_pass"] and
            expected["native"] == audit["identity"]["canonical_extra_sha256"] and
            len(expected["native"]) == len(expected["triangular"]) == len(canonical.LABELS) == 15,
            "Different qualified canonical native identity")
    destination = a.out / "canonical_native_coordinate_replay.json"
    cache = a.grid_dir / "ritzgrid6_48_128_0.05000_2.npz"
    record = dict(schema="q151-canonical-native-literal-cache-replay-v1",
        geometry_contract=geometry_docs["source.json"]["contract"],
        helper_sha256=radial.sha(Path(__file__)), expected=expected,
        cache_existed_before_first_construction=cache.is_file(), attempts=[],
        source_geometry_audits_repeated=0, natural_integrals=0, new_equilibria=0)
    before = construct(a, anchor)
    current = describe(before[3], expected)
    current["mode"] = "initial_native_construction"
    record["attempts"].append(current)
    require(cache.is_file(), "The recorded native Grid did not produce its cache")
    record["cache_file_sha256"] = radial.sha(cache)
    if current["exact_original_coordinate_identity"]:
        record.update(status="exact_original_frame_restored", used_serialization_replay=False)
        radial.save(destination, record)
        return (*before, record)
    radial.save(destination, record)
    if time.monotonic() >= a.deadline:
        raise TimeoutError("Saved the unresolved native identity before its literal cache replay")
    # Do not regenerate the material field or change any source-array values.
    # The second hierarchy reads the exact file just created by the first one.
    after = construct(a, anchor)
    repeated = describe(after[3], expected)
    repeated["mode"] = "same_numeric_cache_reloaded"
    record["attempts"].append(repeated)
    record["cache_unchanged"] = radial.sha(cache) == record["cache_file_sha256"]
    record["native_grid_values_unchanged"] = all(
        current["native_grid"][name]["sha256"] == repeated["native_grid"][name]["sha256"]
        for name in GRID_NAMES)
    changes = []
    for left, right in zip(before[3].basis.extra, after[3].basis.extra, strict=True):
        absolute = np.max(abs(left - right), axis=(1, 2, 3))
        scale = np.maximum(1., np.max(abs(right), axis=(1, 2, 3)))
        changes.append(dict(max_abs_by_jet=absolute.tolist(),
                            normalized_by_jet=(absolute / scale).tolist()))
    record["initial_to_reloaded_native_column_differences"] = changes
    record["original_frame_identified"] = repeated["exact_original_coordinate_identity"]
    record["status"] = ("exact_original_frame_restored" if
                        repeated["exact_original_coordinate_identity"] and
                        record["cache_unchanged"] and record["native_grid_values_unchanged"]
                        else "exact_original_frame_unresolved")
    record["used_serialization_replay"] = True
    radial.save(destination, record)
    require(record["cache_unchanged"] and record["native_grid_values_unchanged"],
            "A native material value changed during serialization replay")
    require(repeated["exact_original_coordinate_identity"],
            "Neither native memory layout restored the original canonical coordinate identity")
    return (*after, record)
