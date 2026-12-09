"""Extract two registered old W arrays from a saved complete 657-coordinate W.

This reads an existing small Actions archive. No shell, contact, geometry,
material kernel, accepted field or optimization routine is instantiated.
"""
import argparse
from hashlib import sha256
from io import BytesIO
import importlib.util
import json
import os
from pathlib import Path, PurePosixPath
from stat import S_ISLNK
import traceback
from zipfile import ZipFile

import numpy as np

HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
SCHEMA = 'q151-H080-original-sync-bases-from-saved657-v1'
CASE = 'extract-H080-original-sync639-W-from-saved657'
REPORT = 'H080_original_sync639_and_627_W_extracted_from_saved657.json'
STOP = 'H080_original_sync_W_extraction_stop.json'
TRANSPORT = ['scripts/receive_complete_JSON_outputs_of_registered_completed_jobs_4f20805d.py',
             '6d95206ab61bfdc66f497a287e39183982704b6636729c2dd8ba4485929ba8b4']
ACTUAL = ['results/runs/48350524652/extension-1-read-H080-sync657-full-W-and-saved-arrays-with-preserved-geometry/output/H080_657_saved_arrays_and_full_projection_after_positive16_32.json',
          'ecaae600c5a1ea70ff066e29a28d47357c54a01c7c6c061b53b828d4fd479f3c']
FRAME = ['results/runs/47336326796/extension-1-contact-H080-soft-sync-seven-real-fields-phase-force-and-prerelease/output/frame.json',
         'a36223dbcb52b0cf69840bd4696c4218ad2a084ddd59f7b1c687c2c731bcdc3f']
EMBEDDINGS = [
    ['scripts/contact_H080_sync_seven_held_fields_material_phases_4f20805d.py',
     'f49af0bc3e1923be66d8e5f5facb6b29553cb39c7c8fbff5c34ae6e716979b4d'],
    ['scripts/contact_H080_soft_sync_actual_90_hand_and_surface_peaks_in_a_larger_material_space_4f20805d.py',
     '128bf5bfc34313674d98a274d569430e822dcf00883eedc4d81b5d46b0a49014'],
    ['scripts/contact_H080_soft_sync90_shared_surface_curvature_at_the_accepted_positive_material_field_4f20805d.py',
     'bee0a6fa856b6272e9814ba774e2d5bf23f79cb04574217b5833a6eaeb302ef0'],
    ['scripts/contact_H080_soft_sync90_657_membrane_directions_after_loading_the_frozen_parent_4f20805d.py',
     '8fe0906636faf79fc147bdbcf6f18b1193b85135939eb2e88e2d893eb0854a55']]
EXPECTED = {'W639': 'd819611c1ab6b061a7f09b67a88fba1c0e79fcb64ad64385374581db78716bca',
            'W627': '4eb4cd32522887bd4a5684952e7cfb1e1e449e51f973994c28a4f2eb3deaafa0'}
FULL_RAW = '85168b888cab991423400be722139e78a6e51f16ac7807145a5bd030ae2abffd'


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(body):
    return sha256(body).hexdigest()


def raw(a):
    return digest(np.ascontiguousarray(a).tobytes())


def signed(ref):
    name, expected = ref
    path = (BASE / name).resolve()
    require(path.is_relative_to(BASE), 'Input outside the registered task')
    body = path.read_bytes()
    require(0 < len(body) < 100000 and digest(body) == expected, 'Different signed text ' + name)
    return body


def encoded(value):
    return (json.dumps(value, sort_keys=True, separators=(',', ':'), allow_nan=False) + '\n').encode()


def write(path, body):
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        require(path.is_file() and not path.is_symlink() and path.read_bytes() == body,
                'Changed previously saved extraction member ' + path.name)
        return
    temp = path.with_name(path.name + '.partial')
    temp.write_bytes(body)
    temp.replace(path)


def save(path, value):
    body = encoded(value)
    require(len(body) < 100000, 'Oversized whole extraction receipt')
    write(path, body)


def member(z, ref, maximum):
    name, count, expected = ref
    info = z.getinfo(name)
    require(not info.is_dir() and not S_ISLNK(info.external_attr >> 16) and not info.flag_bits & 1 and
            info.file_size == count and 0 < count < maximum, 'Different registered original member ' + name)
    body = z.read(info)
    require(len(body) == count and digest(body) == expected, 'Different member bytes ' + name)
    return body


def array_file(out, name, value, meta):
    buf = BytesIO()
    np.savez_compressed(buf, metadata=np.array(encoded(meta).decode()), values=value)
    body = buf.getvalue()
    require(0 < len(body) < 5000000, 'Extracted matrix exceeds the artifact-member limit')
    with np.load(BytesIO(body), allow_pickle=False) as f:
        require(set(f.files) == {'metadata', 'values'} and json.loads(f['metadata'].item()) == meta and
                f['values'].shape == value.shape and f['values'].dtype == value.dtype and
                raw(f['values']) == raw(value), 'Different extracted matrix round trip')
    write(out / name, body)
    return dict(member=name, bytes=len(body), sha256=digest(body), shape=list(value.shape),
                dtype=value.dtype.str, raw_sha256=raw(value))


def run(a, seen):
    request = [a.plan.resolve().relative_to(BASE).as_posix(), a.plan_sha256]
    p = json.loads(signed(request))
    own = [HERE.relative_to(BASE).as_posix(), digest(HERE.read_bytes())]
    require(p['schema'] == SCHEMA and p['entry'] == own and p['case'] == CASE == os.environ['CASE'] and
            p['transport'] == TRANSPORT and p['actual'] == ACTUAL and p['original_frame'] == FRAME and
            p['embedding_sources'] == EMBEDDINGS and p['expected_raw'] == EXPECTED,
            'Different original-basis extraction request')
    actual_body, frame_body = signed(ACTUAL), signed(FRAME)
    actual, frame = json.loads(actual_body), json.loads(frame_body)
    for ref in EMBEDDINGS:
        signed(ref)
    transport_path = BASE / TRANSPORT[0]
    signed(TRANSPORT)
    spec = importlib.util.spec_from_file_location('_q151_sync_W_exact_transport', transport_path)
    transport = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(transport)
    e, arc = p['original_execution'], p['archive']
    require(actual['execution'] == {k: e[k] for k in ('run_id', 'attempt', 'source_commit', 'case')} and
            e['run_id'] == 48350524652 and e['job_id'] == 148469610529 and
            e['source_commit'] == '44edd46e38812ee552de3153f0cd11f59c7cca0a' and
            p['original_step_conclusions'] == {'7': 'success', '10': 'success', '11': 'success', '12': 'success'} and
            all(arc[k] == e[k] for k in ('run_id', 'job_id', 'source_commit')) and
            arc['archive_name'] == 'q151-extension-' + str(e['run_id']) + '-' + str(e['attempt']) + '-' + e['case'] and
            arc['archive_id'] == 16309951806 and arc['archive_bytes'] == 3207020 and
            arc['archive_sha256'] == '51fc7aac988dedf22af2a78bf01503c142ed09cb44e37583bbcf776c2a09654b',
            'Different actual complete-W production or archive')
    require(actual['read_complete'] is True and actual['accepted_count'] == 48 and
            actual['original_pending_unchanged'] is True and actual['new_material_integrations'] == 0 and
            actual['new_equilibria'] == 0 and actual['new_hessian_integrations'] == 0 and
            actual['full_W']['shape'] == [657, 650] and actual['full_W']['raw'] == FULL_RAW and
            frame['arrays']['W_sync']['shape'] == [639, 632] and
            frame['arrays']['W_sync']['raw_sha256'] == EXPECTED['W639'] and
            frame['owner']['parent_matrices']['W_sync'] == EXPECTED['W627'],
            'Different saved matrix or original registration')
    a.grid_dir.mkdir(parents=True, exist_ok=True)
    a.out.mkdir(parents=True, exist_ok=True)
    archive = a.grid_dir / ('original_complete_W_' + str(arc['archive_id']) + '.zip')
    executed = transport.original_download(p, archive)
    require(executed['name'] == e['case'] and archive.stat().st_size == arc['archive_bytes'] and
            digest(archive.read_bytes()) == arc['archive_sha256'], 'Different actual W source job or ZIP')
    with ZipFile(archive) as z:
        names = z.namelist()
        require(len(names) == len(set(names)), 'Duplicate original matrix member')
        for name in names:
            path = PurePosixPath(name)
            require(not path.is_absolute() and '..' not in path.parts and '\\' not in name and
                    path.as_posix() == name.rstrip('/'), 'Unsafe original member')
        stored_actual = member(z, [Path(ACTUAL[0]).name, len(actual_body), ACTUAL[1]], 100000)
        require(stored_actual == actual_body, 'Different original matrix readback in the signed archive')
        full_body = member(z, actual['full_W']['source'], 5000000)
    with np.load(BytesIO(full_body), allow_pickle=False) as f:
        require(set(f.files) == {'metadata', 'W'}, 'Different complete-W array inventory')
        meta = json.loads(f['metadata'].item())
        W = f['W'].copy()
    require(meta == actual['full_W']['metadata'] and W.shape == (657, 650) and
            W.dtype.str == '<f8' and np.isfinite(W).all() and raw(W) == FULL_RAW and
            meta['payload'] == {'W': FULL_RAW}, 'Different saved complete-W values or owner')
    matrices = {'W639': np.ascontiguousarray(W[:639, :632]),
                'W627': np.ascontiguousarray(W[:627, :620])}
    seen.update(full_W_raw=raw(W), actual_extracted_raw={k: raw(v) for k, v in matrices.items()},
                original_expected_raw=EXPECTED,
                added_rows_of_639_old_columns_are_zero=bool(not np.any(W[639:, :632])),
                added_rows_of_627_old_columns_are_zero=bool(not np.any(W[627:, :620])))
    require(seen['actual_extracted_raw'] == EXPECTED and seen['added_rows_of_639_old_columns_are_zero'] and
            seen['added_rows_of_627_old_columns_are_zero'], 'Extracted old basis does not match its original raw identity')
    execution = dict(run_id=int(os.environ['GITHUB_RUN_ID']), source_commit=os.environ['GITHUB_SHA'],
                     attempt=int(os.environ['GITHUB_RUN_ATTEMPT']), case=CASE)
    proof = dict(schema=SCHEMA, entry=own, request=request, execution=execution,
                 original_execution=executed, original_archive=arc, actual=ACTUAL, original_frame=FRAME,
                 embedding_sources=EMBEDDINGS, source_array=actual['full_W']['source'],
                 source_owner=meta, original_639_array=frame['arrays']['W_sync'],
                 original_627_raw=frame['owner']['parent_matrices']['W_sync'], observations=seen,
                 new_material_integrations=0, new_hessian_integrations=0, new_equilibria=0,
                 original_accepted_fields_reopened=False, original_zip_reconstructed=False,
                 original_compressed_matrix_bytes_reconstructed=False,
                 original_A_and_H0_recovered=False, original_matrix_raw_verified=True)
    outputs = {}
    for key, value in matrices.items():
        name = 'H080_original_sync_' + key + '_from_saved657.npz'
        metadata = dict(schema=SCHEMA + '/array', entry=own, request=request, execution=execution,
                        source_archive=arc, source_array=actual['full_W']['source'], original_frame=FRAME,
                        matrix=key, row_stop=value.shape[0], column_stop=value.shape[1],
                        original_raw_sha256=EXPECTED[key], payload={'values': raw(value)})
        outputs[key] = array_file(a.out, name, value, metadata)
    write(a.out / actual['full_W']['source'][0], full_body)
    write(a.out / 'original_complete_W_readback.json', actual_body)
    write(a.out / 'original_sync639_frame_registration.json', frame_body)
    proof['arrays'] = outputs
    proof['preserved_complete_W'] = actual['full_W']['source']
    proof['preserved_source_documents'] = [
        ['original_complete_W_readback.json', len(actual_body), digest(actual_body)],
        ['original_sync639_frame_registration.json', len(frame_body), digest(frame_body)]]
    save(a.out / REPORT, proof)
    print(json.dumps(dict(event='original_sync_bases_extracted', arrays=outputs,
                          new_material_integrations=0, new_equilibria=0)), flush=True)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    for name in ('plan', 'grid-dir', 'out'):
        cli.add_argument('--' + name, required=True, type=Path)
    cli.add_argument('--plan-sha256', required=True)
    args = cli.parse_args()
    observations = {}
    try:
        run(args, observations)
    except Exception as exc:
        save(args.out / STOP, dict(schema=SCHEMA + '/stop', type=type(exc).__name__, message=str(exc),
                                  trace=traceback.format_exc()[-6000:], observations=observations,
                                  new_material_integrations=0, new_hessian_integrations=0, new_equilibria=0))
        raise
