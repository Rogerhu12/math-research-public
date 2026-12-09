"""Bounded input-only attempts to identify the original M28 numeric dispatch."""
from argparse import ArgumentParser
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import time

import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io

HERE = Path(__file__).resolve()
SCHEMA = 'q151-H060-M28-four-numeric-input-profiles-v1'
RESULT = 'H060_M28_four_numeric_input_profiles.json'
CONTEXT = ['parameters/contact_H060_F51_from_the_complete_545_point_with_the_original_M28_process_4f20805d.json',
           '025e173520e5cd797b85969a3120a3272623839e894e543fbc719959417ba407']
HELPER = ['scripts/restore_H060_M28_reference_in_the_original_process_and_grid_4f20805d.py',
          '8ed53ad285a7f2301f352cb394ee706e91da845e654c53c61f5cef7a9e241f04']
EXPECTED = dict(A_sha256='d071877045664d7197ae115be3936cb402fb1a18504281f9609f854223568376',
                H0_sha256='2f45233884373a56529cc5150bdaffd98efe507b2cadf0c52b003c8c00d1a808',
                W_sha256='d90a3a57986e8e3f41cb9fb598c3fcbc465db3bacb07a302bb701ac30f41d42b')
PROFILES = [
    dict(name='haswell', core='Haswell', disable=None),
    dict(name='sandybridge', core='Sandybridge', disable=None),
    dict(name='nehalem', core='Nehalem', disable=None),
    dict(name='haswell_numpy_avx2_fma3_disabled', core='Haswell', disable='AVX2,FMA3'),
]


def run(a):
    started = time.monotonic()
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    request = [a.plan.resolve().relative_to(io.BASE).as_posix(), a.plan_sha256]
    p = io.doc(request)
    io.require(p['schema'] == SCHEMA and p['entry'] == [HERE.relative_to(io.BASE).as_posix(), io.digest(HERE)]
               and p['context'] == CONTEXT and p['helper'] == HELPER and p['expected'] == EXPECTED
               and p['profiles'] == PROFILES and p['per_profile_seconds'] == 300,
               'Different bounded input-only request')
    context = io.doc(CONTEXT)
    io.FIXED = {row['path']: row for row in context['fixed_sources']}
    io.CACHE = a.grid_dir/'registered_git'
    original = context['historical_M28']
    io.require(original['helper'] == HELPER and original['dimensions'] == [24,24,28],
               'Different historical M28 constructor')
    helper_path = io.signed(HELPER)
    helper = io.module(HELPER)
    workflow = helper.exact_workflow(original['workflow'])
    summary = io.doc(context['M28_summary'])
    historical_run = io.doc(original['run_receipt'])
    target = summary['target_frame_identity']
    members = summary['terminal_arrays']['files']
    io.require(target == EXPECTED and historical_run['source_sha'] == original['workflow']['commit']
               and str(historical_run['run_id']) == '47213375578'
               and historical_run['script_sha256'] == original['worker'][1]
               and historical_run['solver_step'] == 'success'
               and members['A']['path'] == 'reference_arrays/A.npz'
               and historical_run['outputs'][members['A']['path']]['sha256'] == members['A']['npz_sha256']
               and historical_run['outputs'][members['A']['path']]['npy_raw_payload_sha256']['values.npy'] == EXPECTED['A_sha256'],
               'Different original matrix registrations')
    io.require(all(("      " + k + ": '1'") in workflow for k in original['workflow_threads']),
               'Different original workflow thread declaration')
    earlier = io.doc(context['original_request'])
    manifest = io.doc(earlier['frozen_model'])
    freezer = io.module(earlier['freezer'])
    params = io.doc(context['seed_model'])['original_parameters']
    native = summary['parent']['registered_control']
    previous = io.doc(original['failed_pose_rows'])
    producer_path = io.signed(original['worker'])
    row_storage = io.signed(original['row_storage'])
    io.require((params['h'],params['nr'],params['nt'],params['K'],params['M']) == (.6,16,128,12,8)
               and (native['K'],native['radial'],native['angular'],native['penalty'],native['theta_deg']) == (24,96,3072,256,80),
               'Different original plain shell parameters')
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    owner = dict(request=request, entry=p['entry'], run_id=int(os.environ['GITHUB_RUN_ID']),
                 source_commit=os.environ['GITHUB_SHA'], attempt=int(os.environ['GITHUB_RUN_ATTEMPT']),
                 case=os.environ['CASE'], original_context=CONTEXT, original_helper=HELPER)
    report = dict(schema=SCHEMA, producer=owner, expected=EXPECTED, profiles_requested=PROFILES,
                  profiles=[], diagnostic_complete=False, original_matrices_recovered=False,
                  original_W_recovered=False, new_current_field_integrations=0, new_equilibria=0,
                  interpretation='Input diagnosis only. A matching raw A permits the unchanged original helper to assemble H0. No force, energy, strain, source or 2% gate is changed.')
    def flush():
        report['elapsed_seconds'] = time.monotonic()-started
        io.save(a.out/RESULT,report)
    flush()
    with TemporaryDirectory(prefix='q151_M28_profiles_',dir=a.grid_dir) as temporary:
        frozen, _ = freezer.freeze(Path(temporary),manifest)
        for index, profile in enumerate(PROFILES):
            directory = a.out/profile['name']
            directory.mkdir()
            fresh = Path(temporary)/profile['name']
            fresh.mkdir()
            environment = os.environ.copy()
            inherited = {k:environment.get(k) for k in original['dispatch_keys']}
            for key in original['dispatch_keys']:
                environment.pop(key,None)
            environment.update(original['workflow_threads'])
            environment['OPENBLAS_CORETYPE'] = profile['core']
            if profile['disable'] is not None:
                environment['NPY_DISABLE_CPU_FEATURES'] = profile['disable']
            cfg = dict(workflow=original['workflow'],run=original['run_receipt'],
                       registered_worker=original['worker'],physical_input=context['current'],
                       model=earlier['frozen_model'],frozen=str(frozen),
                       required_sources=manifest['source_files_sha256'],source_fields=manifest['source_fields_sha256'],
                       cache=str(a.cache),grid=str(fresh/'q151-grid'),out=str(directory),params=params,native=native,
                       owner=dict(owner,profile=profile),expected=target,previous_rows=previous,
                       original_A_file=historical_run['outputs'][members['A']['path']],
                       producer=str(producer_path),historical_matrix_worker=str(row_storage),
                       parent_env=inherited,env_keys=original['dispatch_keys'],
                       expected_env={k:environment.get(k) for k in original['dispatch_keys']})
            config = fresh/'request.json'
            io.save(config,cfg)
            observed = dict(profile=profile, returncode=None, timeout=False, construction=None)
            try:
                process = subprocess.run([sys.executable,str(helper_path),'--child',str(config)],
                                         cwd=io.BASE,env=environment,timeout=p['per_profile_seconds'])
                observed['returncode'] = process.returncode
            except subprocess.TimeoutExpired:
                observed['timeout'] = True
            construction = directory/'original_M28_target'/'construction.json'
            if construction.exists():
                body = construction.read_bytes()
                io.require(0 < len(body) < 100000, 'Oversized profile receipt')
                note = json.loads(body)
                io.require(note['owner'] == cfg['owner'] and note['expected'] == EXPECTED
                           and note['new_equilibria'] == note['current_field_material_integrations'] == 0,
                           'Different profile construction owner')
                observed['construction'] = [construction.relative_to(a.out).as_posix(),len(body),sha256(body).hexdigest()]
                observed['A'] = note.get('A')
                observed['H0'] = note.get('H0')
                observed['error'] = note.get('error')
                observed['natural_reference_matrix_reconstruction_called'] = note['natural_reference_matrix_reconstruction_called']
                if note.get('complete'):
                    io.require(observed['returncode'] == 0 and note['A']['raw'] == EXPECTED['A_sha256']
                               and note['H0']['raw'] == EXPECTED['H0_sha256'],
                               'Incomplete original input match')
                    report['original_matrices_recovered'] = True
            report['profiles'].append(observed)
            flush()
            if report['original_matrices_recovered']:
                report['remaining_profiles_not_needed'] = PROFILES[index+1:]
                break
    report['diagnostic_complete'] = True
    flush()


if __name__ == '__main__':
    parser=ArgumentParser(description=__doc__)
    for name in ('plan','cache','grid-dir','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    arguments=parser.parse_args()
    try:
        run(arguments)
    except Exception as error:
        arguments.out.mkdir(parents=True,exist_ok=True)
        io.save(arguments.out/'H060_M28_numeric_profile_stop.json',
                dict(type=type(error).__name__,error=str(error),
                     new_current_field_integrations=0,new_equilibria=0))
        raise
