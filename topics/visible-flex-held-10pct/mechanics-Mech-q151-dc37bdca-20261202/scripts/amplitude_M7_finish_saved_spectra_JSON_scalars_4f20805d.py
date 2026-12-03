"""Finish two saved M7 spectra after a NumPy-scalar JSON failure; preserve four accepted records."""
import argparse
from copy import copy
import hashlib
import json
import math
import os
from pathlib import Path
import shutil
import tempfile
import time
from types import FunctionType,SimpleNamespace

import numpy as np

import amplitude_actual_M7_deformed_sections_4f20805d as original
import amplitude_saved_section_coordinates_4f20805d as recovery

radial=original.radial
require=original.require


def bind(fn,**overrides):
    return FunctionType(fn.__code__,dict(fn.__globals__,**overrides),fn.__name__,fn.__defaults__,fn.__closure__)


def blob_sha1(raw):
    return hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()


def json_scalars(value):
    """Normalize scalar types only; never change numerical arrays or physical values."""
    if isinstance(value,np.generic):
        return value.item()
    if isinstance(value,dict):
        return {key:json_scalars(item) for key,item in value.items()}
    if isinstance(value,(list,tuple)):
        return [json_scalars(item) for item in value]
    return value


def scalar_atomic_json(path,value):
    original.sections.atomic_json(path,json_scalars(value))


def work(a,p,tmp):
    original_plan=original.signed_text(a,p['original_plan']['path'],p['original_plan']['sha256'])
    require(radial.sha(Path(original.__file__))==p['original_entry_sha256'] and
            radial.sha(Path(original.sections.__file__))==p['original_core_sha256'] and
            radial.sha(Path(recovery.__file__))==p['coordinate_recovery_sha256'],
            'A signed original physical implementation or recovery implementation changed')
    formal_plan_sha=a.plan_sha
    formal_script_sha=radial.sha(Path(__file__))
    restore_audit={}
    def restore(arg,signature,temp):
        source=arg.resume or p['completed_source']['producer']
        run,att,case,_,_=source.split('/')
        path=arg.base/'results'/'runs'/run/f'extension-{att}-{case}'/'run.json'
        raw=path.read_bytes()
        mf=json.loads(raw)
        if arg.resume:
            require(mf['script_sha256']==formal_script_sha,'Different coordinate-recovery runner on resume')
        else:
            expected=p['completed_source']['manifest']
            require(len(raw)==expected['bytes'] and blob_sha1(raw)==expected['git_blob_sha1'] and
                    mf['script_sha256']==p['completed_source']['entry_sha256'] and
                    mf['source_sha']==p['completed_source']['source_commit'] and mf['solver_step']=='failure' and
                    radial.sha(path)==expected['sha256'],
                    'Different signed completed-spectrum parent manifest')
        names=[n for n in mf['outputs'] if n.startswith(('tangents/','original_failure_receipts/')) or
               n in ('source.json','summary.json','recovery.json')]
        # Failed atomic JSON writes leave named temporary text files in run.json.
        # They are not physical arrays, signed canonical records or ZIP inputs.
        # Exclude only the two exact, signed remnants of the original failure.
        omitted={}
        if not arg.resume:
            for name,expected_temp in p['completed_source']['omitted_atomic_JSON_temporary_members'].items():
                require(name in names and mf['outputs'][name]==expected_temp and
                        name.startswith(('tangents/well30/G3/tmp','tangents/well30/G5/tmp')) and
                        name.endswith('.tmp'), 'A named atomic JSON remnant changed')
                omitted[name]=mf['outputs'][name]
            names=[name for name in names if name not in omitted]
        require(not any(name.endswith('.tmp') for name in names),
                'An unregistered temporary file cannot be silently excluded')
        folder,proof=original.spectra.fetch_members(arg,source,names,temp)
        source_doc=json.loads((folder/'source.json').read_bytes())
        require(source_doc['contract']==signature==p['physical_source_contract'],
                'Different actual physical fields, rules or complete sections')
        if arg.resume:
            prior=json.loads((folder/'recovery.json').read_bytes())
            require(prior['recovery_plan_sha256']==formal_plan_sha and
                    prior['recovery_script_sha256']==formal_script_sha,
                    'Different saved coordinate recovery')
        else:
            require(proof['members']['source.json']==p['completed_source']['source_json_sha256'] and
                    proof['members']['summary.json']==p['completed_source']['summary_json_sha256'],
                    'Different original source and failure summary')
            for spec in p['sections']:
                root='tangents/'+spec['case']+'/'+spec['rule']+'/'
                for name,sha in spec['signed_documents'].items():
                    require(proof['members'][root+name]==sha,'Different completed section receipt '+root+name)
                complete=json.loads((folder/root/'complete_spectrum.json').read_bytes())
                require(complete['binding']==spec['binding'] and complete['all_modes'] and
                        complete['npz_sha256']==proof['members'][root+'complete_spectrum.npz'],
                        'The saved all-mode diagonalization is missing or differs')
        copied=linked=0
        for name in names:
            dst=arg.out/name
            if name.startswith('tangents/') and name.endswith('/failure.json'):
                dst=arg.out/'original_failure_receipts'/name
            dst.parent.mkdir(parents=True,exist_ok=True)
            src=folder/name
            if dst.exists():
                dst.unlink()
            if src.suffix in ('.npz','.npy'):
                try:
                    os.link(src,dst)
                    linked+=1
                    continue
                except OSError:
                    pass
            shutil.copyfile(src,dst)
            copied+=1
        restore_audit.update(producer=source,manifest_sha256=radial.sha(path),
            manifest_git_blob_sha1=blob_sha1(raw),archive_receipt_sha256=proof['receipt_sha256'],
            restored_members=len(names),copied_members=copied,hardlinked_immutable_arrays=linked,
            omitted_atomic_JSON_temporary_members=omitted,
            canonical_records_and_numerical_array_members_excluded=0)
        radial.save(arg.out/'recovery.json',dict(
            recovery_plan_sha256=formal_plan_sha,recovery_script_sha256=formal_script_sha,
            recovery_module_sha256=radial.sha(Path(recovery.__file__)),
            physical_source_contract=signature,original_physical_code_unchanged=True,
            coordinate_map_and_JSON_scalar_types_recovered_only=True,
            numpy_scalars_converted_for_JSON_only=True,restoration=restore_audit,
            all_original_reconstruction_and_spectral_gates_retained=True))
    low=bind(original.sections.lowest_specific,physical_coefficients=recovery.coefficients)
    zero=bind(original.sections.zero_schur,physical_coefficients=recovery.coefficients)
    def no_new_full_block():
        raise ValueError('A sealed complete physical tangent was not fully restored; no new shell block is allowed')
    def saved_tiles(q,phase,x,vectors,acc,guard,update):
        chosen=no_new_full_block if phase=='full_section' else guard
        return original.sections.tiles(q,phase,x,vectors,acc,chosen,update)
    assembly=bind(original.sections.complete_assembly,tiles=saved_tiles)
    inner=bind(original.sections.inspect,lowest_specific=low,zero_schur=zero,
               complete_assembly=assembly,atomic_json=scalar_atomic_json)
    sealed={entry['binding']['identity']:entry for entry in p['sections']}
    def inspect(*args,**kwargs):
        folder=Path(args[1])
        meta,file=folder/'complete_spectrum.json',folder/'complete_spectrum.npz'
        require(meta.is_file() and file.is_file(),
                'A sealed complete spectrum is missing; no new full diagonalization is allowed')
        spec=sealed[args[8]]
        receipt=json.loads(meta.read_bytes())
        require(receipt['binding']==spec['binding'] and receipt['all_modes'] and
                radial.sha(file)==receipt['npz_sha256'],
                'The sealed complete spectrum changed before inspection')
        accepted=spec.get('accepted_tangent_sha256')
        tangent=folder/'tangent.json'
        if accepted:
            require(tangent.is_file() and radial.sha(tangent)==accepted,
                    'An accepted section record changed; do not recompute it')
            saved=json.loads(tangent.read_bytes())
            require(saved.get('complete') and saved['identity']==args[8] and
                    saved['x_sha256']==spec['binding']['x_sha256'] and
                    saved['generalized']['all_modes_assembled'],
                    'The signed accepted record is not a complete matching section')
            return saved
        recovery.begin(folder)
        result=json_scalars(inner(*args,**kwargs))
        if result.get('complete'):
            require(result['completed_spectral_cache']['reused_completed_diagonalization'],
                    'A completed old spectrum was unexpectedly diagonalized again')
            source_phases=result.get('source_phase_times',[])
            old_sections=[entry for entry in source_phases if entry.get('phase')=='full_section']
            require(len(old_sections)==1 and old_sections[0]['new_completed_blocks']==0 and
                    old_sections[0]['restored_blocks']==old_sections[0]['total_blocks'],
                    'An already complete physical section was not fully restored without new integration')
            trace=Path(args[1])/'physical_coordinate_recovery.json'
            result['coordinate_recovery']=dict(
                implementation='scripts/amplitude_saved_section_coordinates_4f20805d.py',
                implementation_sha256=radial.sha(Path(recovery.__file__)),
                receipt=trace.name,receipt_sha256=radial.sha(trace) if trace.exists() else None,
                gates_unchanged=True,physical_H_and_all_eigenvalues_restored=True,
                numpy_scalars_converted_for_JSON_only=True)
            radial.save(Path(args[1])/'tangent.json',result)
        return result
    proxy=SimpleNamespace(**vars(original.sections))
    proxy.inspect=inspect
    # Keep the ORIGINAL physical contract for the sealed H, g, probes and
    # all-mode spectra. The new numerical coordinate operation is separately
    # signed in recovery.json and the outer Actions run's true script hash.
    arg=copy(a)
    arg.plan=arg.base/p['original_plan']['path']
    arg.plan_sha=p['original_plan']['sha256']
    try:
        bind(original.work,sections=proxy,resume=restore)(arg,original_plan,tmp)
    finally:
        source=a.out/'source.json'
        if source.exists():
            doc=json.loads(source.read_bytes())
            doc['numerical_coordinate_and_JSON_recovery']=dict(
                script_sha256=formal_script_sha,plan_sha256=formal_plan_sha,
                module_sha256=radial.sha(Path(recovery.__file__)),
                original_source_contract=p['physical_source_contract'],receipt='recovery.json',
                numpy_scalars_converted_for_JSON_only=True,
                accepted_sections_reused_byte_for_byte=[entry['case']+'/'+entry['rule']
                    for entry in p['sections'] if entry.get('accepted_tangent_sha256')])
            radial.save(source,doc)


def main():
    q=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','cache','grid-dir','out'):
        q.add_argument('--'+name,type=Path,required=True)
    q.add_argument('--plan-sha',required=True)
    q.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    q.add_argument('--minutes',type=float,default=270.)
    q.add_argument('--resume')
    a=q.parse_args()
    if not a.plan.is_absolute():a.plan=a.base/a.plan
    require(radial.sha(a.plan)==a.plan_sha and math.isfinite(a.minutes) and a.minutes>0,'Wrong signed recovery request')
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.deadline=time.monotonic()+60*a.minutes
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as t:
            work(a,json.loads(a.plan.read_bytes()),Path(t))
    except TimeoutError as exc:
        radial.save(a.out/'incomplete.json',dict(status='time_budget',reason=str(exc)))
    except Exception as exc:
        radial.save(a.out/'incomplete.json',dict(status='failed',exception=type(exc).__name__,reason=str(exc)))
        raise


if __name__=='__main__':
    main()
