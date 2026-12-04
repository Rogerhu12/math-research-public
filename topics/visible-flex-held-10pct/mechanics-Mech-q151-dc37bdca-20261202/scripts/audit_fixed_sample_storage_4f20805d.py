"""Audit lossless cache transport using four slices of an actual captured dictionary.

This is a software/data-transport observation, not a shell equilibrium or a new
source quadrature. The spherical K57 part and all 39 archived enrichment fields
are used to exercise the unchanged Field/Basis operators; the 33 local meridian
columns are deliberately outside this storage probe. No strain, force, physical
tangent, barrier, equilibrium or convergence result is inferred from the probe.
"""
import argparse
import ast
from copy import copy
import hashlib
import io
import importlib.util
import json
from pathlib import Path
import shutil
import tempfile
import time
from types import SimpleNamespace
import zipfile

import numpy as np

import amplitude_fixed_sample_disk_cache_4f20805d as transport
from free_shell_4f20805d import Field
from q151_ritz import Basis


def sha(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as stream:
        while chunk := stream.read(4 * 1024**2):
            h.update(chunk)
    return h.hexdigest()


def run(a):
    p = json.loads(a.plan.read_bytes())
    transport.require(sha(a.archive) == p['archive_sha256'] and
                      a.archive.stat().st_size == p['archive_bytes'], 'Wrong official artifact ZIP')
    transport.require(sha(Path(transport.__file__)) == p['cache_operator_sha256'], 'Changed cache operator')
    original_file = Path(importlib.util.find_spec('amplitude_source_section_4f20805d').origin)
    tree = ast.parse(original_file.read_bytes())
    original_class = next(n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == 'OriginalSpans')
    original_blocks = next(n for n in original_class.body if isinstance(n, ast.FunctionDef) and n.name == 'blocks')
    transport.require(hashlib.sha256(ast.dump(original_blocks, include_attributes=False).encode()).hexdigest() ==
                      p['original_source_blocks_ast_sha256'], 'Changed original source block constructor')
    # Execute only the unchanged blocks method, avoiding unrelated production
    # imports that require the much larger original geometry source checkout.
    probe_class = ast.ClassDef(name='OriginalSpansStorageProbe', bases=[], keywords=[],
                              body=[original_blocks], decorator_list=[])
    isolated = ast.fix_missing_locations(ast.Module(body=[probe_class], type_ignores=[]))
    scope = dict(copy=copy, forms=transport.forms, __name__='q151_source_storage_probe')
    exec(compile(isolated, str(original_file), 'exec'), scope)
    OriginalSpans = scope['OriginalSpansStorageProbe']
    with tempfile.TemporaryDirectory(prefix='q151-sample-storage-audit-', dir=a.scratch) as work:
        root = Path(work)
        with zipfile.ZipFile(a.archive) as incoming:
            doc_bytes = incoming.read(p['capture_document'])
            transport.require(hashlib.sha256(doc_bytes).hexdigest() == p['capture_document_sha256'],
                              'Changed official native capture description')
            doc = json.loads(doc_bytes)
            member = root / 'accepted_arrays.npz'
            with incoming.open(p['capture_arrays']) as source, member.open('wb') as target:
                shutil.copyfileobj(source, target, length=4 * 1024**2)
            transport.require(sha(member) == p['capture_arrays_sha256'] == doc['npz_sha256'],
                              'Changed official native arrays')
            state_bytes = incoming.read(p['state_member'])
            transport.require(hashlib.sha256(state_bytes).hexdigest() == p['state_npz_sha256'],
                              'Changed actual first-point coefficients')
            with np.load(io.BytesIO(state_bytes), allow_pickle=False) as z:
                x = z['x']
            transport.require(x.shape == (3009,) and transport.byte_digest(x) == p['state_x_sha256'],
                              'Different accepted physical coefficient vector')
        blocks, selection, verified = {}, {}, {}
        with np.load(member, allow_pickle=False) as z:
            side, dq = z['grid_side'], z['grid_dq']
            for sign in (1, -1):
                for chart in ('shoulder', 'cap'):
                    label = f'{chart}_side_{sign}'
                    ids = np.flatnonzero((side == sign) & ((dq < 0) == (chart == 'shoulder')))[:p['rows_per_slice']]
                    transport.require(len(ids) == p['rows_per_slice'], 'Missing actual native rows')
                    selection[label] = dict(chart=chart, side=sign, rows=ids.tolist())
                    blocks[label] = {}
            names = [key for key in doc['arrays'] if
                     key.startswith('extra_') or key in p['sample_grid_arrays']]
            for key in names:
                value = z[key]
                record = transport.array_record(value)
                transport.require(record == doc['arrays'][key], 'Changed native payload ' + key)
                verified[key] = record
                for label, item in selection.items():
                    ids = item['rows']
                    chosen = value if key == 'grid_u' else value[:, ids] if value.ndim == 4 else value[ids]
                    blocks[label][key] = np.ascontiguousarray(chosen)
                del value
        del side, dq
        member.unlink()
        coefficients = np.r_[x[:2970].reshape(11, 90, 3)[:, :57, :].ravel(), x[2970:]]
        rows = []
        for label, item in selection.items():
            arrays = blocks.pop(label)
            view = Field()
            view.grid = SimpleNamespace(**{key[5:]: value for key, value in arrays.items() if key.startswith('grid_')})
            g = view.grid
            view.basis = Basis(g, (np.ones_like(g.q), np.zeros_like(g.q), np.zeros_like(g.q)), 57, 5)
            view.basis.extra = [arrays[f'extra_{i:02d}'] for i in range(39)]
            view.size = view.basis.size + 39
            transport.require(coefficients.shape == (view.size,), 'Wrong storage-probe coordinate ordering')
            packed, header = transport.pack(view)
            plain, standard = root / 'plain.npz', root / 'standard.npz'
            np.savez(plain, **packed)
            np.savez_compressed(standard, **packed)
            ordinary_calls = []
            def original(chart, q, u, side):
                transport.require(chart == item['chart'] and side == item['side'] and
                                  np.array_equal(q, g.q) and np.array_equal(u, g.u), 'Changed audit sample request')
                ordinary_calls.append(1)
                out = copy(view)
                out.grid, out.basis = copy(view.grid), copy(view.basis)
                return out
            model = SimpleNamespace(size=view.size, K=57, M=5, h=.6, scale=1.,
                                    grid=g, basis=view.basis, sample=original, s=SimpleNamespace())
            cache = transport.FrozenSampleCache(model,
                dict(official_capture_sha256=p['capture_arrays_sha256'], actual_slice=item,
                     software_storage_probe_only=True, omitted_local_meridian_columns=33),
                parent=root, reserve_bytes=0)
            try:
                first = cache.sample(model, item['chart'], g.q, g.u, item['side'])
                second = cache.sample(model, item['chart'], g.q, g.u, item['side'])
                original_jets, restored_jets = first.jets(coefficients), second.jets(coefficients)
                force_probe = np.random.default_rng(9176).normal(size=original_jets.shape)
                original_adjoint, restored_adjoint = first.jet_adjoint(force_probe), second.jet_adjoint(force_probe)
                transport.require(transport.byte_digest(original_jets) == transport.byte_digest(restored_jets) and
                    transport.byte_digest(original_adjoint) == transport.byte_digest(restored_adjoint) and
                    len(ordinary_calls) == 1 and cache.stats['cache_hits'] == 1, 'Array transport changed an operator')
                def integration(chart, side):
                    same = chart == item['chart'] and side == item['side']
                    nodes = g.q if same else np.empty(0)
                    return nodes, np.ones(len(nodes)), g.u, np.full(len(g.u), 2 * np.pi / len(g.u))
                quadrature = SimpleNamespace(shell=model, cached=None,
                                             rule=SimpleNamespace(integration=integration))
                ordinary_blocks = list(OriginalSpans.blocks(quadrature))
                stored_blocks = list(cache.source_blocks(quadrature))
                transport.require(len(ordinary_blocks) == len(stored_blocks) == 1,
                                  'Changed source block partition in the transport probe')
                ob, oj, osign = ordinary_blocks[0]
                cb, cj, csign = stored_blocks[0]
                fields_before = [*ob.s.a, *ob.s.b, *ob.s.ai, ob.s.detai, ob.s.weights, oj]
                fields_after = [*cb.s.a, *cb.s.b, *cb.s.ai, cb.s.detai, cb.s.weights, cj]
                transport.require(osign == csign and all(transport.byte_digest(v) == transport.byte_digest(w)
                    for v, w in zip(fields_before, fields_after, strict=True)),
                    'The original source block algebra changed')
                transport.require('sample' not in vars(ob) or ob.sample is original,
                                  'Original owner sample changed while constructing a source block')
                valid = cache.report()
                # A changed wall must not retrieve geometry under the former
                # caller material identity, even though those arrays are elastic-free.
                model.h = .4
                changed_material_rejected = False
                try:
                    cache.sample(model, item['chart'], g.q, g.u, item['side'])
                except ValueError:
                    changed_material_rejected = True
                model.h = .6
                transport.require(changed_material_rejected, 'Changed material was not rejected')
                copied_owner_rejected = False
                try:
                    cache.sample(copy(model), item['chart'], g.q, g.u, item['side'])
                except ValueError:
                    copied_owner_rejected = True
                transport.require(copied_owner_rejected and model.sample is original,
                                  'The cache replaced or leaked across the original sampler')
                # One damaged private cache member exercises the original-sampler
                # fallback. No official input or accepted physical artifact changes.
                path, _ = next(iter(cache.entries.values()))
                path.write_bytes(b'damaged disposable cache')
                fallback = cache.sample(model, item['chart'], g.q, g.u, item['side'])
                transport.require(len(ordinary_calls) == 3 and
                    transport.byte_digest(fallback.jets(coefficients)) == transport.byte_digest(original_jets) and
                    cache.stats['cache_corruption_fallbacks'] == 1, 'Damaged cache did not fall back to its sampler')
                raw_bytes = sum(v.nbytes for v in packed.values())
                rows.append(dict(selection=item, numeric_arrays=len(packed), raw_bytes=raw_bytes,
                    plain_npz_bytes=plain.stat().st_size, numpy_deflate6_bytes=standard.stat().st_size,
                    shuffled_deflate1_bytes=valid['stats']['stored_bytes'],
                    shuffled_over_plain=valid['stats']['stored_bytes']/plain.stat().st_size,
                    shuffled_over_numpy_deflate6=valid['stats']['stored_bytes']/standard.stat().st_size,
                    source_payloads_sha256=transport.json_digest(header['arrays']),
                    raw_arrays_bitwise_identical=True, K57_plus_39_jet_contraction_bitwise_identical=True,
                    adjoint_bitwise_identical=True, probe_jet_sha256=transport.byte_digest(original_jets),
                    probe_adjoint_sha256=transport.byte_digest(original_adjoint),
                    changed_material_rejected=changed_material_rejected,
                    copied_owner_rejected=copied_owner_rejected, original_sampler_untouched=True,
                    original_source_block_array_bits_identical=True,
                    damaged_private_cache_used_original_sampler=True, cache=valid))
            finally:
                cache.close()
                plain.unlink(missing_ok=True)
                standard.unlink(missing_ok=True)
        result = dict(schema='q151-actual-native-array-storage-audit-v1',
            source=dict(run=p['run'], artifact_id=p['artifact_id'], archive_sha256=p['archive_sha256'],
                        capture_document_sha256=p['capture_document_sha256'],
                        native_arrays_sha256=p['capture_arrays_sha256'], actual_x_sha256=p['state_x_sha256']),
            parameter_sha256=sha(a.plan), script_sha256=sha(Path(__file__)),
            cache_operator_sha256=sha(Path(transport.__file__)), numpy=np.__version__,
            official_native_payloads_verified=len(verified),
            scope='Four actual archived native slices; K57 and 39 enrichment transport, not the complete local shell space',
            gathered_native_slices_use_explicit_C_contiguous_layout=True,
            equilibrium_solves=0, new_physical_source_integrations=0, natural_tensor_assemblies=0,
            full_history_recomputed=False, measurements=rows,
            whole_G3_G5_disk_size_or_speedup_measured=False)
        a.out.parent.mkdir(parents=True, exist_ok=True)
        a.out.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
        print(json.dumps(dict(output=str(a.out), bytes=a.out.stat().st_size,
            sha256=sha(a.out), slices=[dict(chart=r['selection']['chart'], side=r['selection']['side'],
                raw=r['raw_bytes'], compressed=r['shuffled_deflate1_bytes'],
                ratio=r['shuffled_over_plain'], same=True) for r in rows])))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('archive', 'plan', 'out'):
        parser.add_argument('--' + name, required=True, type=Path)
    parser.add_argument('--scratch', type=Path)
    run(parser.parse_args())


if __name__ == '__main__':
    main()
