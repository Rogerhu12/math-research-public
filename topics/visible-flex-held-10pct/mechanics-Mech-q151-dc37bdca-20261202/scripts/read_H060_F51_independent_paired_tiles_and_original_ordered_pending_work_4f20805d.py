"""Verify the actual original paired tile outputs and replay their original ordered accumulation."""
import argparse
from pathlib import Path
import tempfile
import json
from zipfile import ZipFile
import numpy as np
import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io

HERE=Path(__file__).resolve()
WORKER=['scripts/measure_H060_F51_independent_paired_tiles_from_a_verified_physical_cursor_4f20805d.py','c0f8198452f99fdfc3d2faa34a44e40c59df8ee96cf5f9db9ca6b890ea6ab807']
TRANSPORT=['scripts/receive_complete_JSON_outputs_of_registered_completed_jobs_4f20805d.py',
           '6d95206ab61bfdc66f497a287e39183982704b6636729c2dd8ba4485929ba8b4']
ACTUAL='actual_H060_original_paired_tile_contributions_and_pending_work.json'
RESTORE='restore_H060_original_ordered_pending_material_contributions.json'
FAIL='H060_original_paired_contribution_read_failure.json'
worker=io.module(WORKER)
tiles=worker.tiles


def verified(z,ref):
    tiles.check_ref(ref)
    io.require(ref[1]<5000000 and z.getinfo(ref[0]).file_size==ref[1], 'Different source size')
    data=z.read(ref[0])
    io.require(len(data)==ref[1] and tiles.sha(data)==ref[2], 'Different signed source '+ref[0])
    return data


def actual(z,name):
    info=z.getinfo(name)
    io.require(0<info.file_size<100000,'Unexpected original small JSON size')
    data=z.read(name)
    return json.loads(data),[name,len(data),tiles.sha(data)]


def reduction_sources(base):
    """Load only the actual saved numerical reduction and atomic functions. No shell model is imported."""
    import ast
    import hashlib
    import os
    from types import SimpleNamespace
    def functions(ref,names,scope):
        path=io.signed(ref)
        tree=ast.parse(path.read_bytes(),filename=str(path))
        selected=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in names]
        io.require(len(selected)==len(names) and {n.name for n in selected}==set(names)
                   and all(not n.decorator_list for n in selected),'Different original numerical function set')
        env=dict(scope,__file__=str(path))
        exec(compile(ast.Module(body=selected,type_ignores=[]),str(path),'exec'),env)
        return SimpleNamespace(__file__=str(path),**{n:env[n] for n in names})
    identity=functions(['scripts/contact_F15_30deg_fine_4f20805d.py',
             '98f2df37f7b7a23773708953c47c0be5d3e3b09c3a278818b0f5173a35821c73'],
             ('raw','check'),dict(np=np,hashlib=hashlib))
    atomic=functions(base.ATOMIC,('_atomic_state',),dict(Path=Path,np=np,json=json,os=os,tempfile=tempfile))
    acc=functions(base.ACCUMULATOR,('packed','unpack','shells'),
                  dict(np=np,json=json,check=identity.check,raw=identity.raw,_atomic_state=atomic._atomic_state))
    acc._atomic_state=atomic._atomic_state
    paired=functions(base.PAIRED,('paired_group',),{})
    return acc,paired


def same_arrays(accumulator, expected, saved, cursor):
    with np.load(expected,allow_pickle=False) as bank:
        idn=json.loads(bank['metadata'].item())['identity']
    values,left=accumulator.unpack(expected,idn)
    recorded,right=accumulator.unpack(saved,idn)
    io.require(left==right and left['done']==cursor and set(values)==set(recorded) and
               all(values[k].dtype==recorded[k].dtype and values[k].shape==recorded[k].shape and
                   tiles.raw(values[k])==tiles.raw(recorded[k]) for k in values),
               'Complete original ordered sums differ from the saved pending results')
    return dict(identity_sha256=tiles.sha(tiles.encoded(idn)),payload=left['payload'],done=cursor)


def run(a):
    ref=[a.plan.resolve().relative_to(io.BASE).as_posix(),a.plan_sha256]
    p=io.doc(ref)
    io.require(p['entry']==[str(HERE.relative_to(io.BASE)),io.digest(HERE)] and p['physical_entry']==WORKER
               and p['transport']==TRANSPORT, 'Different registered tile reader')
    physical=io.doc(p['physical_plan']); q=worker.binding(physical);job=io.doc(p['physical_job'])
    e=p['original_execution'];arc=p['archive']
    io.require(e['case']==job['name'] and all(e[k]==arc[k] for k in ('run_id','job_id','source_commit'))
               and p['original_step_conclusions'].keys()=={'7','10','11','12'} and
               p['original_step_conclusions']['10']==p['original_step_conclusions']['11']=='success',
               'Different actual producer/archive identity')
    marker=worker.mark(p['physical_plan'],e['run_id'],e['source_commit'],e['attempt'])
    io.require(marker['job']==p['physical_job'] and marker['entry']==WORKER and marker['case']==e['case'],
               'Different actual physical job request')
    a.grid_dir.mkdir(parents=True,exist_ok=True);a.out.mkdir(parents=True,exist_ok=True)
    io.require(not a.grid_dir.resolve().is_relative_to(a.out.resolve()),'Downloaded inputs inside reported output')
    arcpath=a.grid_dir/'actual_independent_H060_tiles.zip'
    executed=io.module(TRANSPORT).original_download(dict(original_execution=e,archive=arc,
                original_step_conclusions=p['original_step_conclusions']),arcpath)
    io.require(executed['name']==e['case'] and arcpath.stat().st_size==arc['archive_bytes'] and
               io.digest(arcpath)==arc['archive_sha256'],'Different complete actual execution or ZIP')
    who=dict(run_id=e['run_id'],source_commit=e['source_commit'],attempt=e['attempt'],
             case=e['case'],request=p['physical_plan'])
    with tempfile.TemporaryDirectory(dir=a.grid_dir) as temp, ZipFile(arcpath) as z:
        home=Path(temp); origin,oref=actual(z,worker.ORIGIN)
        io.require(origin==marker,'Different archived original origin')
        manifest,mref=actual(z,tiles.MANIFEST)
        report,rref=actual(z,worker.REPORT) if worker.REPORT in z.namelist() else (None,None)
        stop,sref=actual(z,worker.STOP) if worker.STOP in z.namelist() else (None,None)
        source=dict(path=arcpath,archive=arc,manifest=mref,execution=who)
        old=q['parent']['work']
        for inherited in [old,*q['physical_inputs'].values()]:
            io.write(home/io.safe(inherited[0]),verified(z,inherited))
        with tiles.TileReader(q['parent'],[source]) as bank:
            io.require(bank.first==q['first'] and bank.stop<=q['stop'] and
                       manifest['stop']==q['stop'] and all(x[0] in z.namelist() for x in manifest['files']),
                       'Different actual covered range')
            if report is not None:
                io.require(report['origin']==origin and report['parent']==q['parent'] and
                           report['physical_inputs']==q['physical_inputs'] and report['continued']==physical['continued']
                           and report['manifest']==mref and report['new_accepted_steps']==0 and
                           report['scientific_decision'] is None and report['first']==bank.first and
                           report['covered_stop']==bank.stop and report['new_material_tiles']==bank.stop-bank.first,
                           'Different completed physical span report')
            replay=None; verified_pending=None
            if bank.first==q['parent']['done']:
                base=worker.delegate.original.base
                accumulator,paired=reduction_sources(base)
                target=home/'replay'/'work.npz'
                replay=tiles.fold_original_partial(bank,accumulator,paired,
                       io.signed(physical['continued']['readback']),home/io.safe(old[0]),old,q['parent']['done'],
                       target,home/'fold_evidence.json',q['physical_inputs'],home)
                if report is not None and report['folded'] is not None:
                    saved=report['folded']
                    io.require(saved[0]=='ordered_work/work.npz','Different original ordered pending member')
                    path=home/io.safe(saved[0]);io.write(path,verified(z,saved))
                    result=same_arrays(accumulator,target,path,bank.stop)
                    original_fold,foldref=actual(z,worker.FOLD)
                    io.require(original_fold['done']==bank.stop and original_fold['initial_work']==old and
                               original_fold['output_work']==['work.npz',saved[1],saved[2]],
                               'Different original physical fold progress')
                    verified_pending=dict(member=saved,original_progress=foldref, state=result)
            else:
                # Every unmerged independent archive is still read in full. It has no
                # new current cursor until the preceding ranges and original base are folded.
                for m,pack in bank.spans:
                    for i,item in enumerate(m['files'],m['first']):
                        data=verified(pack,item)
                        from io import BytesIO
                        with np.load(BytesIO(data),allow_pickle=False) as v:
                            owner=json.loads(v['metadata'].item())['owner']
                        io.require(owner['index']==i and owner['parent']==q['parent'] and
                                   owner['group_identity_sha256']==m['group_identity_sha256'] and
                                   owner['input_valid']==m['input_valid'] and owner['angular']==m['schedule']['angular'],
                                   'Different unmerged tile provenance')
                        tiles.open_tile(data,owner,m['schedule']['size'])
            result=dict(schema=tiles.SCHEMA+'/readback', reader=ref,original_execution=e,archive=arc,
                        original_step_conclusions=p['original_step_conclusions'],physical_plan=p['physical_plan'],
                        physical_job=p['physical_job'],origin=oref, official_job=executed,inherited=physical['continued'],
                        physical_inputs=q['physical_inputs'], parent=q['parent'], producer_manifest=mref,
                        measured_range=[bank.first,bank.stop], full_requested_span=manifest['complete'],
                        new_material_tiles=bank.stop-bank.first, archive_read_complete=True,
                        producer_report=rref, producer_stop=sref, producer_error=stop, true_timing=report['timing'] if report else None,
                        original_order_replay=replay, pending=verified_pending, accepted_steps_added=0,
                        mathematical_trial_decision=None,stationarity=None, reader_material_integrations=0)
    io.save(a.out/ACTUAL,result)
    io.save(a.out/RESTORE,dict(schema=tiles.SCHEMA+'/continued',reader=ref,readback=
        [ACTUAL,(a.out/ACTUAL).stat().st_size,io.digest(a.out/ACTUAL)],parent=result['parent'],
        physical_inputs=result['physical_inputs'],inherited=result['inherited'],
        original_execution=e,archive=arc,original_step_conclusions=p['original_step_conclusions'],
        physical_plan=p['physical_plan'],physical_job=p['physical_job'],producer_manifest=result['producer_manifest'],
        measured_range=result['measured_range'],pending=result['pending'],accepted_steps_added=0))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','grid-dir','out'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    args=parser.parse_args()
    try:
        run(args)
    except Exception as error:
        io.save(args.out/FAIL,dict(type=type(error).__name__,error=str(error),reader_material_integrations=0))
        raise
