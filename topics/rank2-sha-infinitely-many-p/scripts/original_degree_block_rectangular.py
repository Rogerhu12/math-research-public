#!/usr/bin/env sage-python
"""Whole-degree reduction and independent paired division for a physical pencil."""
import hashlib
import os

if (os.environ.get("GITHUB_ACTIONS") != "true" or
        os.environ.get("GITHUB_REPOSITORY") != "Rogerhu12/math-research-public"):
    raise SystemExit("Run only in the named public research Actions.")

import numpy as np
from sage.all import matrix
from original_short_graph_field import PackedField
from original_short_graph_kernel import paired_pivots, prime_rows, prime_rref
from original_short_graph_popov import PackedRow
from original_descended_pencil_sections import require, packed_hash
from original_ys_divisor_ideal_tools import canonical, polynomial_matrix_digest


def dependencies(field, leads):
    f, count, _ = leads.shape
    prime = prime_rows(field, leads)
    echelon, pivots = prime_rref(field.p, np.ascontiguousarray(prime.T))
    keep = paired_pivots(field, pivots, count)
    used = set(keep)
    others = [i for i in range(count) if i not in used]
    coeff = np.zeros((f, len(others), len(keep)), dtype=np.uint8)
    if others:
        free = f * np.asarray(others, dtype=np.int64)
        for slot, pivot in enumerate(pivots):
            require(int(echelon[slot, pivot]) == 1, "Unnormalized original leading pivot")
            row = np.asarray(echelon.row(slot).list(), dtype=np.int64)
            coeff[pivot % f, :, slot // f] = row[free]
        require(np.array_equal(field.product(coeff, leads[:, keep]), leads[:, others]),
                "An actual original leading coefficient was lost")
    return keep, others, coeff


def pack_rows(M, field, width):
    f, m, n = field.f, int(M.nrows()), int(M.ncols())
    data = np.zeros((f, m, width, n), dtype=np.uint8)
    for i, row in enumerate(M.rows()):
        packed = PackedRow(M.base_ring(), field, row).data
        require(packed.shape[1] <= width, "Physical input exceeds the packed degree window")
        data[:, i, :packed.shape[1]] = packed
    return data


def coordinate_degrees(data):
    live = np.any(data, axis=0)
    return np.where(np.any(live, axis=1),
                    data.shape[2]-1-np.argmax(live[:, ::-1], axis=1), -1)


def from_leading(data, indices, degrees, extra):
    f, _, width, n = data.shape
    out = np.zeros((f, len(indices), width, n), dtype=np.uint8)
    for row, index in enumerate(indices):
        end = int(degrees[index])+extra+1
        require(0 < end <= width and not np.any(data[:, index, end:]),
                "A physical row exceeded the aligned degree window")
        out[:, row, :end] = data[:, index, :end][:, ::-1]
    return out.reshape(f, len(indices), width*n)


def subtract_aligned(field, target, ids, degrees, extra, coeff, panel):
    f, _, width, n = target.shape
    for start in range(0, len(ids), 32):
        batch = ids[start:start+32]
        sums = field.product(coeff[:, start:start+len(batch)], panel).reshape(f, len(batch), width, n)
        for j, index in enumerate(batch):
            end = int(degrees[index])+extra+1
            require(not np.any(sums[:, j, end:]), "Illegal negative power in a polynomial combination")
            current = target[:, index, :end]
            current[:] = (current.astype(np.int64)-sums[:, j, :end][:, ::-1]) % field.p


def as_matrix(R, field, data, indices):
    probe = PackedRow(R, field, [R.zero()]*data.shape[3])
    rows = []
    for index in indices:
        probe._trim(data[:, index])
        rows.append(probe.as_vector())
    return matrix(R, rows)


def compress_rectangular(Y, X, weights, omitted_pole_order, section_grade=12, progress=None):
    R = Y.base_ring()
    height, n = map(int, Y.dimensions())
    require(height >= n > 0 and X.dimensions() == Y.dimensions() and X.base_ring() is R and
            len(weights) == n and omitted_pole_order in (1, 3), "Changed physical rectangular pair")
    field = PackedField(R.base_ring())
    max_weight = int(max(weights))
    limit = int(section_grade)+max_weight
    extra = max_weight+int(omitted_pole_order)
    raw_y = pack_rows(Y, field, limit+1)
    raw_x = pack_rows(X, field, limit+extra+1)
    y, x = raw_y.copy(), raw_x.copy()
    deg = coordinate_degrees(y).max(axis=1)
    initial = int(deg.max())
    require(initial >= 0, "Zero physical pencil")
    caps = extra - np.asarray(weights, dtype=np.int64)
    audit = hashlib.sha256()
    steps, rounds = 0, 0
    while True:
        xd = coordinate_degrees(x)
        require(not np.any((xd >= 0) & ((deg[:, None] < 0) | (xd > deg[:, None]+caps))),
                "A physical image exceeded its own source bound or a zero row retained an image")
        live = sorted((i for i in range(height) if deg[i] >= 0), key=lambda i: (int(deg[i]), i))
        require(len(live) >= n, "The physical pencil lost rank")
        leads = np.stack([y[:, i, int(deg[i])] for i in live], axis=1)
        keep, others, coeff = dependencies(field, leads)
        if not others:
            require(len(keep) == n, "The complete pencil has the wrong reduced rank")
            final = live
            break
        fixed = [live[i] for i in keep]
        change = [live[i] for i in others]
        support = np.any(coeff, axis=0)
        require(not np.any(support & (deg[fixed][None, :] > deg[change][:, None])),
                "An actual relation uses a negative polynomial shift")
        for data, offset in ((y, 0), (x, extra)):
            panel = from_leading(data, fixed, deg, offset)
            subtract_aligned(field, data, change, deg, offset, coeff, panel)
        new = coordinate_degrees(y[:, change]).max(axis=1)
        require(np.all(new < deg[change]), "A full leading-degree block failed to descend")
        audit.update((canonical([fixed, change, deg[fixed].tolist(), deg[change].tolist(),
                                 packed_hash(coeff)])+"\n").encode())
        deg[change] = new
        steps += len(change)
        rounds += 1
        if progress is not None:
            progress("complete physical rectangular degree round", completed_rounds=rounds,
                     updated_source_rows=steps, live_rows=len(live), independent_leading_rows=len(fixed))
    identity = np.zeros((field.f, n, n), dtype=np.uint8)
    identity[0] = np.eye(n, dtype=np.uint8)
    keep, others, inverse = dependencies(field, np.concatenate((leads, identity), axis=1))
    require(keep == list(range(n)) and others == list(range(n, 2*n)) and
            np.array_equal(field.product(leads, inverse), identity), "The full leading inverse failed")
    panels = (from_leading(y, final, deg, 0), from_leading(x, final, deg, extra))
    rem_y, rem_x = raw_y.copy(), raw_x.copy()
    all_ids = list(range(height))
    for power in range(initial, -1, -1):
        coeff = field.product(rem_y[:, :, power, :], inverse).astype(np.uint8)
        require(not np.any(coeff[:, :, deg[final] > power]), "The original rows leave the full reduced module")
        current = np.full(height, power, dtype=np.int64)
        for data, offset, panel in ((rem_y, 0, panels[0]), (rem_x, extra, panels[1])):
            subtract_aligned(field, data, all_ids, current, offset, coeff, panel)
        require(not np.any(rem_y[:, :, power]), "The complete reverse leading degree did not clear")
        if progress is not None:
            progress("complete physical rectangular paired reverse degree", original_power=power,
                     original_paired_rows=height)
    require(not np.any(rem_y) and not np.any(rem_x), "Original paired reverse inclusion failed")
    B, C = as_matrix(R, field, y, final), as_matrix(R, field, x, final)
    require(np.array_equal(pack_rows(B, field, limit+1), y[:, final]) and
            np.array_equal(pack_rows(C, field, limit+extra+1), x[:, final]),
            "Returned Sage polynomial coefficients changed after packed division")
    dropped = [i for i in range(height) if deg[i] < 0]
    require(len(dropped) == height-n and steps <= height*(initial+1)-n-sum(int(deg[i]) for i in final),
            "The complete degree reduction exceeded its exact potential")
    return B, C, dict(actual_input_rows=height, source_rank=n, strictly_decreasing_transforms=steps,
                      complete_degree_rounds=rounds, elementary_operation_sha256=audit.hexdigest(),
                      actual_zero_rows=dropped, final_order=final, initial_left_ordinary_degree_cap=initial,
                      physical_attached_weight_cap=int(initial+extra), full_coordinate_caps=(initial+caps).tolist(),
                      all_input_products_and_updates_within_caps=True,
                      complete_input_Y=polynomial_matrix_digest(Y), complete_input_X=polynomial_matrix_digest(X),
                      square_pair_sha256=[polynomial_matrix_digest(B), polynomial_matrix_digest(C)],
                      all_original_rows_roundtripped=True, every_discarded_attached_row_zero=True)
