#!/usr/bin/env python3
"""Prepare the original owned same-M fixed-g execution from a genuine parent.

The parent is either the actual accepted inner DN anchor or an accepted own
fixed return. No numerical model, lift, native process or prospective child is
created here. Complete original port/baseline bytes can be copied into the
same work tree; the original parent references remain unchanged. A fresh
runtime changes only traceFile, initialCheckpoint and chordMaxCorrections.
"""
from __future__ import annotations

import argparse
import copy
import ctypes
import gzip
import hashlib
import importlib.util
import json
import math
import os
from pathlib import Path
import shutil
import stat
import sys

HERE = Path(__file__).resolve().parent
BASE = HERE.parent
ANALYTIC = BASE/'analytic'
REPO = HERE.parents[4]
SCHEMA = 'true-parent-ordinary-same-mode-own-fixed-owner-command-preparation-v1'
PINS = {
    'analytic/qr_fixed_support_actual_model.py': 'b91f99d95856ba918adb1a23f9155376d7994213381dfb0f37517358f68a477c',
    'analytic/qr_fixed_support_actual_step.py': '9db738160112574974d8eb98878c006598eddd1df9659d6f36d41d75d6195bcf',
    'analytic/qr_fixed_support_actual_acceptance.py': 'c6725635805af27b9ef31ff7f0be2f2169dc58126d17711488d0803417f5284f',
    'analytic/run_qr_fixed_support_actual_once.py': 'cc484dc4e637963ee6eac4249e74053707958d24fcc649c8d1d26d3d31f8d4de',
    'analytic/qr_fixed_support_actual_complete_jacobian_resources.py': 'ac0ff359567eadbec433c4ab8e5e1be4d59d5a9ff6398c0ae565facff564803d',
    'analytic/fixed_support_complete_jacobian_memory_budget.py': 'e952080b78630980f744c0785487f7f04552219d120f63911cef70b016208c12',
    'tail/native_complete_memory.py': 'bcc23f6d18f55a7410fb098fd5085b7fed503cc79cd897bb5daebba1940befb6',
    'tail/native_request_write_budget.py': 'bfb6af9243b507630500f0a2feb166fb5c36a1149df73d168c2b5bc27a89eaac',
}
FIRST_ROLE = 'accepted_original_support_qr_chord_design_actual_return'
OWN_ROLE = 'accepted_original_support_qr_anchor_fixed_metric_actual_return'


def ref(path):
    path=Path(path).resolve(strict=True)
    digest=hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda:stream.read(1024*1024),b''):
            digest.update(block)
    return dict(path=str(path),sha256=digest.hexdigest())


def read(path):
    return json.loads(Path(path).read_text())


def write_new(path,value):
    path=Path(path)
    with path.open('x') as stream:
        json.dump(value,stream,indent=2,allow_nan=False)
        stream.write('\n');stream.flush();os.fsync(stream.fileno())


def checked(item):
    if ref(item['path']) != item:
        raise ValueError('A true parent input changed: '+item['path'])
    return Path(item['path']).resolve()


def inside(work,path,label):
    path=Path(path).resolve()
    if work not in path.parents:
        raise ValueError(label+' must be below the same explicit work tree')
    return path


def ordinary_work_contract(work,expected_owner_sha256):
    root=work.parent
    owner_path=root/'execution-root-owner.json'
    owner_ref=ref(owner_path)
    if owner_ref['sha256']!=expected_owner_sha256:
        raise ValueError('The actual ordinary execution-root owner changed')
    owner=read(owner_path)
    libc=ctypes.CDLL(None,use_errno=True)
    statfs=libc.statfs
    statfs.argtypes=(ctypes.c_char_p,ctypes.c_void_p)
    statfs.restype=ctypes.c_int
    buffer=ctypes.create_string_buffer(256)
    if statfs(os.fsencode(work),ctypes.byref(buffer))!=0:
        code=ctypes.get_errno()
        raise OSError(code,os.strerror(code),str(work))
    magic=int(ctypes.c_long.from_buffer(buffer).value)
    if (magic!=0xEF53 or owner.get('kind')!='exclusive_local_temporary_execution_root'
            or owner.get('temporary_reproducible_execution_storage') is not True
            or owner.get('exclusive_new_directory')!=str(root)
            or root.stat().st_dev!=owner.get('mount_device')
            or work.stat().st_dev!=root.stat().st_dev):
        raise ValueError('Use the genuinely owned ordinary ext4 work, without tmpfs RAM credits')
    return dict(execution_root=str(root),work=str(work),owner=owner_ref,
                filesystem_magic=magic,device=work.stat().st_dev,
                source_or_scientific_files_removed=False)


def source_contract():
    sources={}
    for name,wanted in PINS.items():
        found=ref(BASE/name)
        if found['sha256'] != wanted:
            raise ValueError('A reviewed original execution source changed: '+name)
        sources[name]=found
    return dict(schema=SCHEMA,source=ref(__file__),sources=sources,
        original_owner=ref(ANALYTIC/'run_qr_fixed_support_actual_once.py'),
        original_step=ref(ANALYTIC/'qr_fixed_support_actual_step.py'),
        target_resource_mode='complete-jacobian',
        true_anchor_or_true_own_parent_required=True,
        same_mode_only=True,unchanged_finite_mean=True,
        tighter_tolerance_required=True,
        complete_source_knots_and_physical_PPoly_left_to_original_prepare=True,
        original_parent_references_preserved=True,
        actual_owned_ordinary_ext4_work_required=True,
        only_port_and_baseline_may_be_exactly_copied=True,
        runtime_changes=['traceFile','chordMaxCorrections','initialCheckpoint'],
        full_native_state_Jacobian_H_mean_and_outer_gates_unchanged=True,
        producer_never_calls_factory_model_lift_native_or_solver=True,
        prospective_command_requires_real_accepted_input=True,
        actual_input_or_child_command_generated=False)


def load_model():
    sys.path[:0]=[str(ANALYTIC),str(HERE)]
    import qr_fixed_support_actual_model as model
    if ref(model.__file__) != ref(ANALYTIC/'qr_fixed_support_actual_model.py'):
        raise ValueError('The actual own model was already imported from another tree')
    return model


def copy_or_reuse(work,source,destination,label):
    original=ref(source)
    source=Path(original['path'])
    info=source.stat()
    if not stat.S_ISREG(info.st_mode):
        raise ValueError('Only ordinary complete input bytes may be copied')
    if work in source.parents:
        return source,dict(role=label,action='original_same_work_file_reused',
                           original=original,selected=original,bytes=info.st_size)
    if destination.exists() or destination.is_symlink():
        raise FileExistsError('An exact-copy target is not fresh')
    with source.open('rb') as src,destination.open('xb') as dst:
        shutil.copyfileobj(src,dst,1024*1024)
        dst.flush();os.fsync(dst.fileno())
    os.chmod(destination,0o600)
    copied=ref(destination)
    if (ref(source)!=original or copied['sha256']!=original['sha256']
            or destination.stat().st_size!=info.st_size or destination.is_symlink()):
        raise ValueError('The complete input copy did not retain the original bytes')
    return destination,dict(role=label,action='ordinary_complete_byte_copy',
        original=original,selected=copied,bytes=info.st_size,
        old_reference_or_source_record_rewritten=False,source_removed=False)


def prepare(args):
    contract=source_contract()
    repo,work,out=(Path(p).resolve() for p in (args.repo,args.work,args.outdir))
    source_path=inside(work,args.source_run,'The genuine accepted parent run')
    if repo != REPO or repo==work or repo in work.parents:
        raise ValueError('Use the executing repository and a separate actual work tree')
    ordinary=ordinary_work_contract(work,args.execution_root_owner_sha256)
    inside(work,out,'The fresh metadata/output scope')
    if (out.exists() or args.radial_refine<1 or args.max_nodes<2
            or args.angular is not None and args.angular<1):
        raise ValueError('Require a fresh scope and positive complete resolutions')
    if os.environ.get('GITHUB_ACTIONS')=='true' and not args.inherit_owned_session:
        raise ValueError('CI must explicitly inherit its existing owned session')
    model=load_model()
    parent_ref=ref(source_path)
    provisional=read(source_path)
    own=provisional.get('model_kind')==model.KIND
    if own:
        if args.coupling_summary is not None or args.origin_repo is not None:
            raise ValueError('An own parent already binds its exact original anchor')
        context=model.accepted_input(source_path,repo=repo)
    else:
        if args.coupling_summary is None or args.origin_repo is None:
            raise ValueError('The real first DN anchor needs its actual inner summary and origin repository')
        summary_path=inside(work,args.coupling_summary,'The accepted inner DN summary')
        context=model.accepted_input(source_path,repo=repo,
            origin_repo=args.origin_repo,coupling_summary=summary_path)
    if context['role'] not in (FIRST_ROLE,OWN_ROLE):
        raise ValueError('No other parent/source kind may enter an actual fixed refinement')
    parent=context['record']
    M=parent['modes']
    if type(M) is not int or not 1<=M<=64:
        raise ValueError('Retain every original mode and the current native ABI scope')
    target_gates=dict(tol=args.tol,
        bc_tol=context['gates']['bc_tol'] if args.bc_tol is None else args.bc_tol,
        physical_bc_tol=context['gates']['physical_bc_tol'] if args.physical_bc_tol is None else args.physical_bc_tol)
    for key,maximum in (('tol',1e-6),('bc_tol',1e-7),('physical_bc_tol',2e-9)):
        value=target_gates[key]
        if (type(value) not in (int,float) or not math.isfinite(value)
                or not 0<value<=min(maximum,context['gates'][key])):
            raise ValueError('An original finite acceptance gate cannot be relaxed: '+key)
    if target_gates['tol']>=context['gates']['tol']:
        raise ValueError('The actual radial tolerance must strictly decrease')
    if args.max_nodes<parent['raw_return']['nodes']:
        raise ValueError('The original complete parent nodes already exceed the proposed ceiling')
    parent_port=checked(context['port'])
    parent_baseline=checked(context['base_tail_settings'])
    parent_runtime=checked(context['tail_settings'])
    final_packet=inside(work,checked(context['final_packet']),'The genuine final physical-H packet')
    baseline,runtime,port_record=map(read,(parent_baseline,parent_runtime,parent_port))
    keys=set(model.RUNTIME_CONFIG_KEYS)
    if (keys!={'traceFile','chordMaxCorrections','initialCheckpoint'}
            or any(k in baseline for k in keys)
            or {k:v for k,v in runtime.items() if k not in keys}!=baseline
            or runtime.get('chordMaxCorrections')!=3
            or baseline['modes']!=M or runtime['modes']!=M
            or port_record['modes']!=[3*j for j in range(1,M+1)]
            or port_record['source']['config_sha256']!=ref(parent_baseline)['sha256']):
        raise ValueError('The true parent port/baseline/runtime contract is not the unchanged same-M problem')
    if context['role']==FIRST_ROLE:
        summary=read(checked(context['coupling_summary']))
        native_manifest=checked(summary['native']['manifest'])
    else:
        native_manifest=checked(parent['native_manifest'])
    native_manifest=inside(work,native_manifest,'The actually prepared same-M native manifest')
    if native_manifest.name!='native-manifest.json':
        raise ValueError('The actual native scope must retain its manifest name')
    native=native_manifest.parent
    if args.native_source is not None and Path(args.native_source).resolve()!=native:
        raise ValueError('This same-M builder reuses the actual parent native scope; a new scope needs explicit preparation')
    memory=model.module('_same_M_owner_command_native_memory',HERE/'native_complete_memory.py')
    native_preparation=memory.verify_prepared_native(native_manifest)
    memory_manifest=Path(native_preparation['manifest']['path']).resolve()
    if memory_manifest!=native/'native-complete-memory.json':
        raise ValueError('The actual prepared complete-memory sidecar belongs to another native scope')
    manifest=read(native_manifest)
    wanted_scope=dict(M=M,spacing=3,quadrature=runtime['quadrature'],steps=runtime['steps'],
                      projectionFloor=.05,orientation=1,cuspAwareFlow=True)
    if manifest['fixed_scope']!=wanted_scope or manifest['execution_provider']['workers'] not in (2,4):
        raise ValueError('The complete same-M native numerical scope differs from its actual parent')
    with gzip.open(final_packet,'rt') as stream:
        packet=json.load(stream)
    parent_native_source_transition=memory.verify_parent_packet_sources(packet['source_sha256'],native_manifest)
    del packet

    # This is only a finite byte-copy reserve, not a BVP/native-history budget.
    pending_copy=sum(p.stat().st_size for p in (parent_port,parent_baseline) if work not in p.parents)
    copy_spare=32*1024*1024
    if shutil.disk_usage(work).free<pending_copy+copy_spare:
        raise OSError('The ordinary input-copy bytes and explicit 32 MiB preparation spare are unavailable')
    out.mkdir(parents=True,exist_ok=False)
    port,port_copy=copy_or_reuse(work,parent_port,out/'same-complete-port.json','complete_original_port')
    base,base_copy=copy_or_reuse(work,parent_baseline,out/'same-complete-baseline.json','complete_original_baseline')
    prepared_runtime=copy.deepcopy(runtime)
    prepared_runtime.update(initialCheckpoint=str(final_packet),
        traceFile=str(out/'fixed-actual-native-trace.jsonl'),chordMaxCorrections=3)
    if {k:v for k,v in prepared_runtime.items() if k not in keys}!=baseline:
        raise ValueError('A complete physical or numerical baseline field changed')
    runtime_path=out/'fixed-actual-runtime.json'
    write_new(runtime_path,prepared_runtime)
    selected_angular=max(parent['angular'],32*M,args.angular or 0)
    owner=ANALYTIC/'run_qr_fixed_support_actual_once.py'
    child_out=out/'fixed-actual'
    owner_mode='--inherit-owned-session' if args.inherit_owned_session else '--own-child-session'
    command=[sys.executable,'-u',str(owner),
        '--process-record',str(out/'actual-process.json'),
        '--console',str(out/'actual-console.log'),owner_mode,'--',
        '--repo',str(repo),'--work',str(work),'--source-run',str(source_path),
        '--native-source',str(native),'--native-memory-manifest',str(memory_manifest),
        '--base-tail-config',str(base),'--tail-config',str(runtime_path),
        '--port',str(port),'--outdir',str(child_out),'--modes',str(M),
        '--angular',str(selected_angular),'--tol',str(target_gates['tol']),
        '--bc-tol',str(target_gates['bc_tol']),
        '--physical-bc-tol',str(target_gates['physical_bc_tol']),
        '--radial-refine',str(args.radial_refine),'--max-nodes',str(args.max_nodes),
        '--verbose',str(args.verbose),'--resource-mode','complete-jacobian']
    if context['role']==FIRST_ROLE:
        command.extend(['--origin-repo',str(Path(args.origin_repo).resolve()),
                        '--coupling-summary',context['coupling_summary']['path']])
    full_refs=[parent_ref,context['raw'],context['physical'],context['final_packet'],
               context['final_height_binding'],context['port'],context['base_tail_settings'],
               context['tail_settings'],ref(native_manifest),ref(memory_manifest),
               ref(port),ref(base),ref(runtime_path)]
    if context['role']==FIRST_ROLE:
        full_refs.extend([context['coupling_summary'],context['anchor_gate']])
    else:
        full_refs.extend(context['record']['fixed_problem'][key] for key in
            ('actual_anchor','coupling_summary','anchor_raw','anchor_physical',
             'anchor_final_physical_height_binding','anchor_final_physical_packet',
             'anchor_port','original_anchor_gate'))
    resources=model.module('_same_M_owner_command_complete_resources',
        ANALYTIC/'qr_fixed_support_actual_complete_jacobian_resources.py')
    source_hashes={item['path']:item['sha256'] for item in contract['sources'].values()}
    source_hashes.update(resources.sources())
    for p in [Path(__file__),*model.reviewed_source_paths(),*memory.source_files()]:
        source_hashes[str(p.resolve())]=ref(p)['sha256']
    for item in full_refs:
        if ref(item['path'])!=item:
            raise ValueError('A true complete input changed during command preparation')
    if ref(source_path)!=parent_ref or source_contract()!=contract:
        raise ValueError('The real parent or the frozen preparation sources changed')
    if ordinary_work_contract(work,args.execution_root_owner_sha256)!=ordinary:
        raise ValueError('The explicitly owned ordinary work changed during preparation')
    record=dict(schema=SCHEMA,status='true_parent_same_M_original_owner_command_prepared',
        source=ref(__file__),source_hashes=source_hashes,
        ordinary_work=ordinary,
        source_run=parent_ref,parent_role=context['role'],
        anchor_source_kind=context['anchor_source_kind'],
        actual_parent_raw=context['raw'],actual_parent_physical=context['physical'],
        actual_parent_final_physical_height_binding=context['final_height_binding'],
        actual_parent_final_physical_packet=context['final_packet'],
        complete_input_references=full_refs,ordinary_input_copies=[port_copy,base_copy],
        original_parent_references_or_source_records_rewritten=False,
        selected_baseline=ref(base),selected_port=ref(port),selected_runtime=ref(runtime_path),
        original_runtime=context['tail_settings'],
        runtime_execution_fields=list(model.RUNTIME_CONFIG_KEYS),
        changed_runtime_fields={k:dict(before=runtime.get(k),after=prepared_runtime[k]) for k in model.RUNTIME_CONFIG_KEYS},
        actual_native_manifest=ref(native_manifest),
        actual_native_memory_manifest=ref(memory_manifest),
        actual_native_memory_preparation=native_preparation,
        actual_parent_native_source_transition=parent_native_source_transition,
        source_modes=M,target_modes=M,source_angular=parent['angular'],
        target_angular=selected_angular,source_mean_nodes=context['mean_nodes'],
        same_complete_finite_mean_and_physical_metric=True,
        source_gates=context['gates'],target_gates=target_gates,
        radial_refinement=args.radial_refine,preserved_source_node_count=parent['raw_return']['nodes'],
        proposed_maximum_nodes=args.max_nodes,
        original_complete_lift_and_new_grid_not_yet_evaluated=True,
        actual_owner_argv=command,actual_process_record=str(out/'actual-process.json'),
        actual_fixed_run=str(child_out/'run.json'),
        prepared_copy_bytes=pending_copy,input_copy_spare_bytes=copy_spare,
        copy_reserve_is_not_a_prefix_native_or_full_execution_memory_budget=True,
        original_per_phase_complete_prefix_and_per_request_native_gates_still_execute=True,
        factory_core_lift_native_matrix_or_BVP_called=False,
        numerical_child_or_waiter_started=False,
        actual_fixed_g_candidate_accepted=False,
        space_frequency_time_convergence_or_README_completion_claimed=False)
    write_new(out/'command.json',record)
    summary=dict(schema=SCHEMA,status=record['status'],source=ref(__file__),
        command=ref(out/'command.json'),parent_role=context['role'],
        source_run=parent_ref,prepared_runtime=ref(runtime_path),
        numerical_child_started=False,actual_fixed_g_accepted=False)
    write_new(out/'summary.json',summary)
    print(json.dumps(dict(status=summary['status'],summary=ref(out/'summary.json'),
                         command=ref(out/'command.json'))),flush=True)
    return summary


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    commands=parser.add_subparsers(dest='action',required=True)
    commands.add_parser('describe')
    item=commands.add_parser('prepare')
    for name in ('repo','work','source-run','outdir'):
        item.add_argument('--'+name,type=Path,required=True)
    for name in ('origin-repo','coupling-summary','native-source'):
        item.add_argument('--'+name,type=Path)
    item.add_argument('--execution-root-owner-sha256',required=True)
    item.add_argument('--tol',type=float,required=True)
    item.add_argument('--bc-tol',type=float)
    item.add_argument('--physical-bc-tol',type=float)
    item.add_argument('--angular',type=int)
    item.add_argument('--radial-refine',type=int,default=1)
    item.add_argument('--max-nodes',type=int,default=6000)
    item.add_argument('--verbose',type=int,default=2)
    ownership=item.add_mutually_exclusive_group(required=True)
    ownership.add_argument('--own-child-session',action='store_true')
    ownership.add_argument('--inherit-owned-session',action='store_true')
    args=parser.parse_args()
    if args.action=='describe':
        print(json.dumps(source_contract(),indent=2,allow_nan=False),flush=True)
    else:
        prepare(args)


if __name__=='__main__':
    main()

