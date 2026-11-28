#!/usr/bin/env python3
"""Bound working rows of the original material-core Gauss integrals.

The original quadrature, all physical parameter columns, and every requested
interval remain.  Only independent rows of _position_integral and
_weighted_integral are dispatched in smaller groups.  The original constructor
performs its complete cumulative integrals and center normalization, and the
original evaluate builds its complete theta and three-jet parameter cache.

This is a resource adapter, not a new core or an acceptance certificate.
"""
from __future__ import annotations

import hashlib
import inspect
from pathlib import Path

import numpy as np


MATERIAL_SHA256 = "1d655f2bdad53e1d320c1115a9873abe399a9b7ba930722c415d02dedb9b1f20"
SUPPORT_SHA256 = "a529904e265ddc95635c6c6601ea173eb0e1383a75e458d3eaee024fe7078ead"


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def install(module, *, position_rows=64, weighted_rows=64):
    """Return a live JSON record and restore callback; install once per class."""
    position_rows = int(position_rows)
    weighted_rows = int(weighted_rows)
    if position_rows < 1 or weighted_rows < 1:
        raise ValueError("Both integral row limits must be positive")
    source = Path(module.__file__).resolve()
    if sha(source) != MATERIAL_SHA256:
        raise ValueError("The material integral source differs from the bound source")
    cls = module.MaterialFlattenedSupportCore
    originals = {
        "position": cls._position_integral,
        "weighted": cls._weighted_integral,
    }
    for method in originals.values():
        if getattr(method, "_held10_complete_integral_row_batches", None) is not None:
            raise ValueError("Integral row batches are already installed")
        if Path(inspect.getsourcefile(method)).resolve() != source:
            raise ValueError("An original integral method has another source")
    limits = {"position": position_rows, "weighted": weighted_rows}
    statistics = {
        name: dict(calls=0, requested_rows=0, original_calls=0,
                   max_requested_rows=0, max_original_rows=0)
        for name in originals
    }
    record = dict(
        kind="complete_original_material_integrals_independent_row_batches",
        adapter=str(Path(__file__).resolve()), adapter_sha256=sha(__file__),
        material_source=str(source), material_source_sha256=MATERIAL_SHA256,
        original_support_source_sha256=SUPPORT_SHA256,
        original_method_sha256={name: hashlib.sha256(
            inspect.getsource(method).encode()).hexdigest()
            for name, method in originals.items()},
        row_limits=limits.copy(), statistics=statistics,
        quadrature_nodes_and_weights_changed=False,
        original_parameter_columns_removed=False,
        constructor_cumulative_sum_or_center_changed=False,
        evaluate_or_complete_parameter_cache_changed=False,
        mean_height_or_profile_changed=False,
        accepted_bvp=False, complete_surface=False,
    )
    checked_support_types = set()

    def check_provider(core):
        # The row-independence proof applies to this actual default provider.
        # It remains valid when its two already-verified dead-array releases
        # have been installed before constructing the core.
        if core._fields_provider is not module._support_fields:
            raise ValueError("Independent row batches require the bound default provider")
        typ = type(core.original)
        if typ not in checked_support_types:
            support_file = Path(inspect.getsourcefile(typ)).resolve()
            if sha(support_file) != SUPPORT_SHA256:
                raise ValueError("The original pointwise support core source differs")
            for name in ("evaluate", "normal_geometry", "arc"):
                if Path(inspect.getsourcefile(getattr(typ, name))).resolve() != support_file:
                    raise ValueError("A support pointwise method has another source")
            checked_support_types.add(typ)

    wrappers = {}
    for name, original in originals.items():
        def make_wrapper(name=name, original=original):
            def batched(core, a, b):
                check_provider(core)
                aa = np.asarray(a, float).reshape(-1)
                bb = np.asarray(b, float).reshape(-1)
                n = len(aa)
                stat = statistics[name]
                stat["calls"] += 1
                stat["requested_rows"] += n
                stat["max_requested_rows"] = max(stat["max_requested_rows"], n)
                limit = limits[name]
                # Keep the original validation/broadcast behavior for every
                # nonstandard shape, including the empty-input case.
                if n <= limit or len(bb) not in (1, n):
                    stat["original_calls"] += 1
                    stat["max_original_rows"] = max(stat["max_original_rows"], n)
                    return original(core, aa, bb)
                out = None
                for first in range(0, n, limit):
                    last = min(n, first + limit)
                    block_b = bb if len(bb) == 1 else bb[first:last]
                    value = original(core, aa[first:last], block_b)
                    if value.shape != (last-first, core._p+1):
                        raise ValueError("Original complete integral shape changed")
                    if out is None:
                        out = np.empty((n, core._p+1), dtype=value.dtype)
                    out[first:last] = value
                    stat["original_calls"] += 1
                    stat["max_original_rows"] = max(stat["max_original_rows"], last-first)
                return out
            batched.__name__ = original.__name__
            batched.__doc__ = original.__doc__
            batched._held10_complete_integral_row_batches = record
            return batched
        wrappers[name] = make_wrapper()
    cls._position_integral = wrappers["position"]
    cls._weighted_integral = wrappers["weighted"]

    def restore():
        if (cls._position_integral is not wrappers["position"] or
                cls._weighted_integral is not wrappers["weighted"]):
            raise RuntimeError("Integral hooks were changed after this installation")
        cls._position_integral = originals["position"]
        cls._weighted_integral = originals["weighted"]
    return record, restore
