"""Resume the signed H060 K12 matrices and replay the K16 reference constructor."""
import argparse
from hashlib import sha256
import importlib
import inspect
import json
import os
from pathlib import Path
import sys
import tempfile
import textwrap
from types import FunctionType
from zipfile import ZipFile

HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
ENTRY_SCHEMA = 'q151-H060-K16-from-verified-K12-reference-input-v1'
SEED_WORKER = ["scripts/record_H060_original_seed_matrices_and_loaded_sources_before_reference_validation_4f20805d.py","a07cd54b37999501f9a27f798a51648b4705081448a8e4576660a5e2a7391560"]
SEED_REQUEST = ["parameters/record_H060_original_seed_matrices_and_loaded_sources_before_reference_validation_4f20805d.json","29b3743fd845eb2e0eef5ce181356ce0cbf2e2e3f59cfab8e543e3a8155697a7"]
FIRST_BUNDLE = {"archive":{"run_id":48238457698,"job_id":148079356067,"source_commit":"0a525079b7afa9ec5786033477fac1d4853b0159","archive_id":16253833476,"archive_name":"q151-extension-48238457698-1-observe-H060-original-seed-matrices-and-runtime-before-reference-validation","archive_bytes":12055666,"archive_sha256":"cf40ffb61306f6cc3c1dd4d74d998624badc24ae1ba74b66d88623c18636e75d"},"catalog":{"file":"H060_reference_matrix_recovery.json","bytes":2167,"sha256":"db9c1a81b37d56b1c2060d86b5fa4f636f03c0d79c1ed3cc2a0ba8b24d4d2a43"},"request":["parameters/record_H060_original_seed_matrices_and_loaded_sources_before_reference_validation_4f20805d.json","29b3743fd845eb2e0eef5ce181356ce0cbf2e2e3f59cfab8e543e3a8155697a7"]}
SEED_STAGE = json.loads("{\"complete\":true,\"index\":{\"bytes\":11370,\"file\":\"reference_frames/K12_M8/index.json\",\"sha256\":\"4630c78b59d9f2c1f796c1f53bcde4e52237cfd9ec111c7741ed15f7251a407a\"},\"matrices\":{\"A\":\"06292176e1179d78cb337977f3c3bc928a37000a1b27bd13ac270f38bc6150d9\",\"H0\":\"0ed75a1edc7fef8766bc6cc8cc040355bab04310f4a2eba7d87ec6fa036b784b\",\"W\":\"d12542811b033438f8ecee3c6a7ffc1a59207d192ead65766cb3b9f49299a093\"},\"stage\":\"K12_M8\"}")
SEED_RUNTIME = {"file":"H060_original_seed_loaded_sources_and_runtime.json","bytes":1075,"sha256":"dc829377b40e4613bcc192d4286d26ebb2d6f2ab850aa6b8be54f060b32e419b"}
SEED_RUNTIME_MEMBER = {"bytes":5983,"file":"input_recovery_observations/seed_runtime_evidence.npz","sha256":"0ec7d6caf73edc93b16b3a0e490c136277c1af819bb2746c58e69056a2d76489"}
SEED_RUNTIME_JSON = [35486,"9932f36c2fbb73c59e06662f166c21762778c67b50620f2a65ba2895f106c2e4"]
ORIGINAL_K16_WORKER = ["scripts/contact_F15_80_fine_penalty_ritz_4f20805d.py",14878,"a45303e6130134850f8bd00e815cb96f9fb876f4a2684dffc35ad3247454d336"]
ORIGINAL_MAP_FUNCTIONS = {"coordinate_indices":"63f25ca61b4db1a8e4baeb27c7e7469b787930fbb3068f48578d7258230bc376","nested_tangent":"8c2fae53949a03653039014efb86ba2b0645196acbfadb29190da483295050c8","_relative":"b98ae9ab36ffc4c07f36619025cd251333d22a3a1c0a5273891d526830379a9a","_raw":"56d84e90c9d75d8d5afa5dbbcf67208491dad43f26d6a4369c1667abbbabc6e3","embed":"fcd4554527e88a8350d903b73bd3b503e3dec364ed606f67fa1a1f99a689c0d4"}
RUNTIME_COPY = 'verified_537_seed_runtime_and_sources.json'
DELIVERY = 'H060_verified_K12_and_original_K16_reference_input.json'
OBS = 'H060_K16_reference_matrix_observations.json'


def digest(path):
    value = sha256()
    with Path(path).open('rb') as stream:
        for piece in iter(lambda: stream.read(1 << 20), b''):
            value.update(piece)
    return value.hexdigest()


seed_path = BASE / SEED_WORKER[0]
if digest(seed_path) != SEED_WORKER[1]:
    raise ValueError('Different registered 537 matrix input program')
seed = importlib.import_module(seed_path.stem)
if Path(seed.__file__).resolve() != seed_path:
    raise ValueError('Different loaded 537 matrix input program')
old = seed.original
cloned = seed.cloned
SCHEMA, CATALOG, WORK = old.SCHEMA, old.CATALOG, old.WORK
MAX_TEXT, MAX_ARRAY_FILE = old.MAX_TEXT, old.MAX_ARRAY_FILE
Checkpoint, member, put_original = old.Checkpoint, old.member, old.put_original
check, canonical, document, save = old.check, old.canonical, old.document, old.save


def self_ref():
    return [str(HERE.relative_to(BASE)), digest(HERE)]


def request(ref):
    q = document(ref)
    check(q['schema'] == ENTRY_SCHEMA and q['entry'] == self_ref() and
          q['seed_worker'] == SEED_WORKER and q['seed_request'] == SEED_REQUEST and
          q['original_verified_seed'] == FIRST_BUNDLE and q['continued'],
          'Different reference input or original numerical contract')
    p = seed.request(SEED_REQUEST)
    prior = q['continued']
    if prior['request'] != SEED_REQUEST:
        prev = document(prior['request'])
        check(prev['entry'] == self_ref() and prev['seed_worker'] == SEED_WORKER and
              prev['original_verified_seed'] == FIRST_BUNDLE and prev['seed_request'] == SEED_REQUEST,
              'Different continuing K16 reference input')
    else:
        check(prior == FIRST_BUNDLE, 'Different first verified original K12 bundle')
    return dict(p, entry=self_ref(), continued=prior)


def core_contract(p):
    # Preserve the numerical row ownership of the immutable K12 chunks. Each
    # index generation and the catalog record the actual executing outer entry.
    return old.core_contract(dict(p, entry=SEED_WORKER))


def fixed_537_runtime(archive, names):
    from io import BytesIO
    import numpy as np
    metadata = json.loads(member(archive, names, SEED_RUNTIME, MAX_TEXT))
    check(metadata['producer'] == SEED_WORKER and metadata['request'] == SEED_REQUEST and
          metadata['execution']['source_commit'] == FIRST_BUNDLE['archive']['source_commit'] and
          int(metadata['execution']['run_id']) == FIRST_BUNDLE['archive']['run_id'] and
          metadata['full_evidence_member'] == SEED_RUNTIME_MEMBER and
          [metadata['full_json_bytes'], metadata['full_json_sha256']] == SEED_RUNTIME_JSON,
          'Different registered 537 source and runtime evidence')
    payload = member(archive, names, SEED_RUNTIME_MEMBER, MAX_ARRAY_FILE)
    with np.load(BytesIO(payload), allow_pickle=False) as pack:
        data = pack['utf8_json']
        check(set(pack.files) == {'utf8_json'} and data.dtype == np.uint8 and
              data.shape == (SEED_RUNTIME_JSON[0],), 'Different 537 runtime container')
        return data.tobytes()


def restore(a, p, contract, guard, remaining):
    link = p['continued']
    first = link['request'] == SEED_REQUEST
    source = SEED_WORKER if first else self_ref()
    lookup = seed.request if first else request
    # The archive creator is the previous source. No old marker, index or
    # container is relabelled. New catalog/indices use this job and request.
    original_restore = cloned(old.restore_bundle, request=lookup, core_contract=core_contract)
    result = original_restore(a, dict(p, entry=source), contract, guard, remaining)
    archive_path = a.grid_dir / 'reference_matrix_bundles' / (str(link['archive']['archive_id']) + '.zip')
    with ZipFile(archive_path) as archive:
        names = archive.namelist()
        catalog = json.loads(member(archive, names, link['catalog'], MAX_TEXT))
        check(catalog['stages'] and catalog['stages'][0] == SEED_STAGE and
              catalog['entry'] == source and catalog['execution']['source_commit'] == link['archive']['source_commit'] and
              str(catalog['execution']['run_id']) == str(link['archive']['run_id']) and
              link['archive']['archive_name'] == 'q151-extension-%d-%d-%s' %
              (link['archive']['run_id'], int(catalog['execution']['attempt']), catalog['execution']['case']),
              'Different previous K12 matrix checkpoint or execution')
        if first:
            text = fixed_537_runtime(archive, names)
        else:
            text = member(archive, names, dict(file=RUNTIME_COPY, bytes=SEED_RUNTIME_JSON[0],
                                             sha256=SEED_RUNTIME_JSON[1]), MAX_TEXT)
    check(len(text) == SEED_RUNTIME_JSON[0] and sha256(text).hexdigest() == SEED_RUNTIME_JSON[1],
          'Different complete original 537 runtime/source body')
    json.loads(text.decode('utf-8'))
    put_original(a.out, RUNTIME_COPY, text)
    index = json.loads((a.out / SEED_STAGE['index']['file']).read_bytes())
    check(old.file_record(a.out / SEED_STAGE['index']['file'], a.out) == SEED_STAGE['index'] and
          index['complete'] is True and set(index['matrices']) == {'A','W','H0'} and
          {key: len(value['parts']) for key, value in index['matrices'].items()} == {'A':1,'W':5,'H0':5},
          'Different restored original K12 index')
    # old.restore_bundle copied each chunk with its exact container hash; the
    # unchanged run calls Checkpoint.get on all three before using them.
    save(a.out / DELIVERY, dict(schema=ENTRY_SCHEMA, original_bundle=FIRST_BUNDLE, actual_bundle=link,
         retained_seed_index=SEED_STAGE['index'], original_537_runtime=old.file_record(a.out / RUNTIME_COPY, a.out),
         previous_numerical_contract=contract, previous_entry=source, actual_entry=self_ref(),
         seed_stage_recomputed=False, new_equilibria=0, new_material_source_tiles=0))
    return result

def measured_rows(out, name, value, observed, ref):
    """Keep attempted K16 values in separate diagnostic NPZs, even on failure."""
    import numpy as np
    folder = out / 'K16_reference_observations'
    folder.mkdir(parents=True, exist_ok=True)
    pieces = []
    for first in range(0, len(value), old.ROW_CHUNK):
        block = np.ascontiguousarray(value[first:first + old.ROW_CHUNK])
        owner = dict(schema=ENTRY_SCHEMA, role='actual K16 constructor output', matrix=name,
                     first=first, shape=list(block.shape), raw_sha256=old.raw(block),
                     matrix_raw_sha256=observed['raw_sha256'], entry=self_ref(), request=ref,
                     execution=old.execution())
        file = folder / (name + '_rows_' + str(first) + '.npz')
        with tempfile.NamedTemporaryFile(dir=folder, delete=False) as stream:
            tmp = Path(stream.name)
            np.savez_compressed(stream, metadata=canonical(owner).decode(), values=block)
            stream.flush()
            os.fsync(stream.fileno())
        try:
            check(0 < tmp.stat().st_size < MAX_ARRAY_FILE, 'Oversize K16 witness block')
            with np.load(tmp, allow_pickle=False) as ar:
                check(set(ar.files) == {'metadata','values'} and json.loads(ar['metadata'].item()) == owner and
                      ar['values'].shape == block.shape and ar['values'].dtype == block.dtype and
                      old.raw(ar['values']) == owner['raw_sha256'], 'Different retained K16 witness')
            tmp.replace(file)
        finally:
            tmp.unlink(missing_ok=True)
        pieces.append(dict(old.file_record(file, out), first=first, raw_sha256=owner['raw_sha256']))
    return pieces


def replay_k16(a, cp, p, ref, radial, target, previous, frame, D, profile, guard):
    import numpy as np
    from contact_cycle_4f20805d import FreeShell, Experiment
    from q151_geometry import Q151Geometry
    stage = radial['stages'][0]
    check(stage['worker'] == ORIGINAL_K16_WORKER and previous == radial['seed'] and
          target == stage['target'] and all(frame[k] is not None for k in ('A','W','H0')),
          'Different original K12 parent or K16 target')
    stage_request = document(stage['request'])
    check(stage_request['target_K'] == target['k'], 'Different original K16 request')
    reg = stage_request['anchor']['registered_control']
    check(reg['K'] == 12 and reg['M'] == 8 and reg['theta_deg'] == 80 and
          reg['radial'] == 96 and reg['angular'] == 3072 and reg['penalty'] == 256 and
          reg['A_sha256'] == old.raw(frame['A']) and reg['W_sha256'] == old.raw(frame['W']),
          'Different signed K16 frame parent')
    control = argparse.Namespace(**radial['original_parameters'])
    control.contact_radial, control.contact_angular, control.penalty = 96, 3072, 256.
    indices = old.module(stage['indices'])
    op = old.module(stage['map'])
    shared = old.source(radial['shared_map_primitives'])
    check(all(Path(fn.__code__.co_filename).resolve() == shared for fn in (op._raw, op._relative, op.embed)),
          'Different radial arithmetic primitives')
    for name, expected in ORIGINAL_MAP_FUNCTIONS.items():
        fn = getattr(indices if name == 'coordinate_indices' else op, name)
        check(sha256(inspect.getsource(fn).strip().encode()).hexdigest() == expected,
              'Different original K16 mapping function ' + name)
    text = old.source(ORIGINAL_K16_WORKER).read_text()
    begin = '        geom=Q151Geometry.from_cache(a.cache)\n'
    end = "        W,inc=nested_tangent(coarse,fine,frame['A'],W0,A,kept,add)"
    check(text.count(begin) == text.count(end) == 1, 'Different original K16 constructor bounds')
    start = text.index(begin)
    body = text[start:text.index(end, start)+len(end)]
    line = '        A=fine.frame(((fine.grid.d<=.1*D)&(fine.grid.side>0))[:,None])'
    check(body.count(line) == 1, 'Different original K16 A observation point')
    # Keep the whole original constructor contiguous. Its live frame stays in
    # context, including the fresh coarse comparison and any partial result.
    body = textwrap.dedent(body)
    witnessed = {}
    info = dict(schema=ENTRY_SCHEMA, entry=self_ref(), request=ref, execution=old.execution(),
                original_producer=ORIGINAL_K16_WORKER, original_producer_commit=stage['source_commit'],
                original_map=stage['map'], original_map_functions=ORIGINAL_MAP_FUNCTIONS,
                historical_K16_summary=stage['target']['source'],
                historical_coarse_A_relative_rows=[9.290545841089784e-17,2.8021660246995042e-18,1.4206273811874164e-15,1.0859346509721401e-17,4.488123583927247e-18,2.6052323908405685e-18],
                historical_coarse_H0_projected_relative=9.269794768712383e-13,
                seed_recovery=SEED_STAGE['index'], source_537=old.file_record(a.out / RUNTIME_COPY, a.out),
                current_runtime=profile, cpu=seed.optional(seed.cpu_info),
                mapped_numeric_libraries=seed.optional(seed.numeric_libraries),
                K16_inputs_checked_by_original_producer=False, measured=witnessed,
                new_equilibria=0, new_material_source_tiles=0)
    def observe(name, value):
        ob = old.array_observation(name, value, target)
        pieces = measured_rows(a.out, name, value, ob, ref)
        witnessed[name] = dict(observed=ob, pieces=pieces)
        save(a.out / OBS, info)
    def capture_A(A, A0, H0, reference):
        for k, shell in ((12, context['coarse']), (16, context['fine'])):
            check(shell.size == 3 * (2 * control.M + 1) * k + 15 and len(shell.enrichment) == 15 and
                  tuple(shell.angles) == tuple(radial['model']['phase_degrees']),
                  'Different original F15 physical coefficient space')
        info.update(coarse_fresh_A=old.raw(A0), coarse_registered_A=old.raw(frame['A']),
                    coarse_fresh_H0=old.raw(H0), coarse_registered_H0=old.raw(frame['H0']),
                    original_coarse_check=reference, K16_inputs_checked_by_original_producer=True)
        observe('A', A)
    save(a.out / OBS, info)
    context = dict(np=np, Q151Geometry=Q151Geometry, FreeShell=FreeShell, Experiment=Experiment, a=a, p=control,
                   frame=frame, registered=reg, r={}, D=D, check=check, raw=old.raw,
                   coordinate_indices=indices.coordinate_indices, nested_tangent=op.nested_tangent)
    guard()
    try:
        exec(compile(body, str(old.source(ORIGINAL_K16_WORKER)) + '::reference_frame_only', 'exec'), context)
    except Exception as exc:
        info['constructor_stop'] = dict(type=type(exc).__name__, error=str(exc))
        try:
            if 'A' in context:
                capture_A(context['A'], context['A0'], context['H0'], context['r']['reference'])
            cached_H = getattr(context.get('fine'), '_reference', None)
            if cached_H is not None:
                observe('H0', cached_H)
        except Exception as witness_error:
            info['partial_witness_stop'] = dict(type=type(witness_error).__name__, error=str(witness_error))
        save(a.out / OBS, info)
        raise
    fine = context['fine']
    capture_A(context['A'], context['A0'], context['H0'], context['r']['reference'])
    # nested_tangent has already obtained this reference stiffness; use the
    # same cached value, with no extra material-source or equilibrium call.
    H = fine.reference_stiffness()
    observe('H0', H)
    observe('W', context['W'])
    info['inclusion'] = context['inc']
    save(a.out / OBS, info)
    result = {'A': context['A'], 'H0': H, 'W': context['W']}
    for name in ('A','H0','W'):
        cp.put('K16_M8', name, result[name], target, profile)
    cp.finish('K16_M8', dict(original_constructor=ORIGINAL_K16_WORKER,
                             original_reference=context['r']['reference'], inclusion=context['inc'],
                             original_map=stage['map'], actual_matrix_evidence=old.file_record(a.out / OBS, a.out)))
    return result, target, fine


def run(a):
    ref = [str(a.plan.resolve().relative_to(BASE)), a.plan_sha256]
    request(ref)
    body = inspect.getsource(old.run)
    before = '                if i == 0:\n'
    check(body.count(before) == 1, 'Different original reference-stage loop')
    after = '''                if i == 0:
                    raise ValueError('The registered K12 checkpoint was not restored')
                if i == 1:
                    parent, previous, coarse = replay_k16(a, cp, p, ref, radial, target,
                                                         previous, parent, D, profile, guard)
                    continue
'''
    # A complete K12 uses the original already-verified skip branch. Never
    # substitute a newly calculated seed for any of its signed matrix parts.
    following = "                fine = factory(target['k'], target['m'])"
    check(body.count(following) == 1, 'Different original next-stage boundary')
    start, finish = body.index(before), body.index(following)
    check(start < finish, 'Different original seed stage order')
    body = body[:start] + after + body[finish:]
    scope = dict(old.run.__globals__, request=request, core_contract=core_contract, restore_bundle=restore,
                 failed_predecessor=seed.predecessor, replay_k16=replay_k16)
    exec(compile(body, str(HERE) + '::original_reference_stages', 'exec'), scope)
    return scope['run'](a)


if __name__ == '__main__':
    sys.exit(cloned(old.main, run=run)())
