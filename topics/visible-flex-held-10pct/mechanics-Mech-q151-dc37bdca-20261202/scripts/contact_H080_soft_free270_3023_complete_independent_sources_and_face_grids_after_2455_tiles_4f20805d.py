"""Complete the independent material and face measurements of the accepted 3023-direction field."""
import argparse
from copy import copy
import hashlib
from io import BytesIO
import json
import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import traceback
from unittest.mock import patch
from zipfile import ZipFile

import contact_soft_free270_from_retained_4096_trial_integrals_4f20805d as continuation

BASE=Path(__file__).resolve().parents[1]
check=continuation.require
REPORT='actual_3023_soft_free270_terminal_material_rules_and_face_grids.json'
G3_CURSOR='peak_field/source_comparisons/g3t4096/current_source_partial.npz'
RULES=((3,4096,16),(5,2048,32))


def signed(ref):
    return continuation.signed(BASE/ref[0],ref[1])


def digest(b):
    return hashlib.sha256(b).hexdigest()


def save(path,data):
    path.parent.mkdir(exist_ok=True,parents=True)
    tmp=path.with_suffix('.tmp')
    tmp.write_text(json.dumps(data,allow_nan=False,separators=(',',':'))+'\n')
    tmp.replace(path)


def restore(a,p,proof,registration,scratch,frame_out):
    import numpy as np
    import read_H080_soft_free270_actual_3023_field_after_the_changed_material_group_at_tile_2752_4f20805d as reader
    check(digest(Path(reader.__file__).read_bytes())==p['reader'][1], 'Changed numerical readback')
    inputs=reader.signed_input(registration)
    check(proof['archive']==registration['archive'] and proof['entry']==registration['worker']
          and proof['request']==registration['worker_plan'], 'Different registered terminal archive')
    archive=scratch/'measured.zip'
    reader.read.transport.archive_download(proof['archive'],archive)
    check(archive.stat().st_size==proof['archive']['archive_bytes'] and
          digest(archive.read_bytes())==proof['archive']['archive_sha256'],'Different physical archive bytes')
    with ZipFile(archive) as z:
        reader.collect(z,registration,scratch,*inputs)
        check(json.loads((scratch/reader.OUTPUT).read_bytes())==proof,'Different physical terminal or material cursors')
        cur,end=proof['last_current'],proof['terminal']
        check(proof['stationarity'] is True and end['stage']=='real source field' and end['final']==cur['actual']
              and end['endpoint_sha256']==cur['state_sha256'] and cur['shape']==[3027,3021,2]
              and all(g['done']==g['total']==4436 for g in proof['actual_joint_groups'])
              and len(proof['actual_joint_groups'])==3 and set(proof['independent_sources'])=={'g3t4096'},
              'Different source-stationary field or prior trial bank')
        rows={name:(size,sha) for name,size,sha in proof['source_members']}
        def member(name):
            data=z.read(name)
            check((len(data),digest(data))==rows[name],'Different archive member '+name)
            return data
        terminal=json.loads(member('peak_field/terminal.json'))
        pointer=json.loads(member('peak_field/progress.json'))
        comparison=json.loads(member('measured_free270_six_surface_curvature_directions.json'))
        check(terminal['origin']==pointer['origin']==cur['origin'] and terminal['gradient_arrays']==end['gradient_arrays']
              and terminal['operator']==cur['actual']['operator_identity'] and comparison['current']==end['final']
              and comparison['current_face']==proof['same_field_faces']['current_face'],'Different terminal or faces')
        state='peak_field/'+end['endpoint']
        with np.load(BytesIO(member(state)),allow_pickle=False) as saved:
            x,d=saved['x'].copy(),saved['d'].copy()
            meta=json.loads(saved['metadata'].item())
        contract=pointer['model_contract']
        check(meta['model_contract']==contract and meta['origin']==cur['origin'] and meta['observed']==cur['actual']
              and (reader.prior.raw(x),reader.prior.raw(d))==(cur['x'],cur['d'])
              and (x.shape,d.shape)==((3027,),(2,)) and terminal['endpoint_sha256']==rows[state][1],
              'Different accepted coordinates, spring travels or frame')
        forces={}
        for key,ref in end['gradient_arrays'].items():
            name='peak_field/'+ref['path']
            with np.load(BytesIO(member(name)),allow_pickle=False) as bank:
                v=bank['values'].copy()
            check(list(v.shape)==ref['shape'] and reader.prior.raw(v)==ref['raw_sha256'] and
                  rows[name][1]==ref['npz_sha256'],'Different terminal force '+key)
            forces[key]=v
        frames=[name for name in rows if name.startswith(('new_natural_frame/','new_material_work/'))]
        check(len(frames)==9,'Different native frame or support work')
        for name in frames:
            target=frame_out/name
            target.parent.mkdir(exist_ok=True,parents=True);target.write_bytes(member(name))
        completed=proof['independent_sources']['g3t4096']
        check(completed['done']==2455 and completed['tiles']==2614 and 'response' not in completed and
              rows[G3_CURSOR]==(completed['cursor_member']['bytes'],completed['cursor_member']['sha256']),
              'Different independent material progress')
        # Retain the accepted field and all five physical gradients for a subsequent read or restart.
        for name in (state,'peak_field/progress.json','peak_field/terminal.json',
                     *('peak_field/'+r['path'] for r in end['gradient_arrays'].values())):
            path=a.out/name
            path.parent.mkdir(exist_ok=True,parents=True);path.write_bytes(member(name))
        partial=member(G3_CURSOR)
        with np.load(BytesIO(partial),allow_pickle=False) as bank:
            head=json.loads(bank['metadata'].item());identity=json.loads(head['identity'])
        check(head['next_tile']==2455 and head['payload']==completed['stored_arrays'] and
              (identity['x'],identity['travel'],identity['endpoint'],identity['operator'],identity['origin'])==
              (cur['x'],cur['d'],end['endpoint_sha256'],cur['actual']['operator_identity'],cur['origin']) and
              identity['W']==contract['W'] and identity['A']==contract['A'] and identity['source']==completed['rule'],
              'Different independent G3 checkpoint owner')
        target=a.out/G3_CURSOR
        target.parent.mkdir(exist_ok=True,parents=True)
        if not target.is_file():target.write_bytes(partial)
        else:
            with np.load(target,allow_pickle=False) as bank:
                new=json.loads(bank['metadata'].item())
                check(new['identity']==head['identity'] and 2455<=new['next_tile']<=2614 and
                      new['payload']==[reader.prior.raw(bank[k]) for k in ('sums','gradient','peaks')] and
                      (new['next_tile']!=2455 or new['payload']==head['payload']),
                      'Different local G3 material checkpoint')
    return x,d,forces,contract,terminal


def face_checks(a,ctrl,x,d,terminal,guard,base,result,output):
    from contact_F15_held_face_peaks_4f20805d import read_level,envelope
    from contact_H040_strain_peak_material_windows_4f20805d import compare
    group=result['face_grids']
    check(base['grid']==[48,512],'Different archived face grid')
    group['48x512']=base
    _,_,_,_,contact=ctrl.cp.value(x,ctrl.theta,d,ctrl.p.penalty)
    states=[('loaded',terminal['origin']['index'],{'fingers':contact['fingers']},x,d)]
    for nr,nt in ((96,512),(48,1024)):
        key='%dx%d'%(nr,nt)
        location=a.out/'terminal_face_grids'/(key+'.json')
        identity=dict(endpoint=terminal['endpoint_sha256'],operator=ctrl.operator_identity,
                      x=result['x'],d=result['d'],grid=[nr,nt])
        if location.is_file():
            record=json.loads(location.read_bytes())
            check(record['identity']==identity,'Different saved face field')
        else:
            guard()
            level=read_level(ctrl.shell,states,nr,nt)[0]
            record=dict(identity=identity,grid=[nr,nt],envelope=envelope(level),coordinates=level['extrema'])
            save(location,record)
        delta={k:compare(base['envelope'][k],v) for k,v in record['envelope'].items()}
        signed_peaks={}
        for layer in ('middle','exterior','interior'):
            for sign in ('min','max'):
                k=layer+'_'+sign
                signed_peaks[k]=compare(base['coordinates'][k]['strain'],record['coordinates'][k]['strain'])
        group[key]=dict(record,versus_48x512=delta,signed_principal_strains=signed_peaks)
        save(output,result)


def examine(a,physical,proof,data,ctrl,high,origin,contract,guard,make):
    import numpy as np
    from contact_F15_native_frame_replay_4f20805d import preserve_arrays
    x,d,forces,expected,terminal=data
    actual=terminal['final'];frame=proof['last_current']['frame']
    check(ctrl.soft and ctrl.stiffness==1. and ctrl.p.end=='free' and ctrl.shell.h==.8 and
          ctrl.p.gtol==2.e-5 and origin==terminal['origin'] and origin['index']==54 and
          np.isclose(ctrl.theta,1.5*np.pi) and contract==expected and ctrl.operator_identity==terminal['operator'] and
          ctrl.A.shape==(6,3027) and ctrl.W.shape==(3027,3021) and
          [physical.raw(v) for v in (ctrl.A,ctrl.W,ctrl.shell._reference)]==[frame[k] for k in ('A','W','H0')],
          'Different reconstructed terminal material space or fixture')
    count=high.traversals
    high.bind_signed(x,1000*actual['shell_J'],forces['shell_gradient'],{k:actual[k] for k in physical.retained.PARTS})
    energy,projected,observed=ctrl.read(high,x,d)
    _,cg,dg,_,_=ctrl.cp.value(x,ctrl.theta,d,ctrl.p.penalty)
    check(high.traversals==count and ctrl.allowed(observed) and np.isclose(energy/1000,actual['total_potential_J']) and
          all(np.allclose(v,forces[k],rtol=2e-7,atol=2e-8) for k,v in [('projected_total',projected),
          ('contact_gradient',cg),('contact_travel_gradient',dg),('spring_gradient',ctrl.stiffness*d)]) and
          np.allclose(observed['finger_N'],actual['finger_N'],rtol=2e-8,atol=2e-10),
          'Different terminal source, equilibrium or two-spring contact reaction')
    output=a.out/REPORT
    result=dict(endpoint=terminal['endpoint_sha256'],x=actual['x_sha256'],d=actual['d_sha256'],origin=origin,
        operator=ctrl.operator_identity,coordinates=[3027,3021,2],archive=proof['archive'],primary=actual,
        primary_force_arrays=terminal['gradient_arrays'],same_field_space_comparison=proof['same_field_faces']['comparison'],
        incoming_g3=proof['independent_sources']['g3t4096'],face_grids={},independent_sources={},new_equilibria=0)
    save(output,result)
    face_checks(a,ctrl,x,d,terminal,guard,proof['same_field_faces']['current_face'],result,output)
    folder=a.out/'peak_field'
    def keep_forces(folder,label,gs,gg):
        refs=preserve_arrays(folder/'source_comparisons'/label,dict(shell_gradient=gs,projected_total=gg))
        check(refs['shell_gradient']['raw_sha256']==physical.raw(gs) and
              refs['projected_total']['raw_sha256']==physical.raw(gg),'Different saved source forces')
        save(folder/'source_comparisons'/label/'terminal_force_arrays.json',refs)
    for order,nt,cap in RULES:
        label='g%dt%d'%(order,nt)
        target=folder/'source_comparisons'/label
        if not (target/'response.json').is_file():
            measured=physical.translated(physical.measured_sources,[
                ('for order,nt,cap in ((3,4096,16),(5,2048,32)):','for order,nt,cap in requested:'),
                ("            save(folder/'source_comparisons'/label/'response.json',",
                 "            keep_forces(folder,label,gs,gg)\n            save(folder/'source_comparisons'/label/'response.json',")],
                requested=((order,nt,cap),),keep_forces=keep_forces)
            measured(folder,ctrl,x,d,terminal,make)
        response=json.loads((target/'response.json').read_bytes())
        refs=json.loads((target/'terminal_force_arrays.json').read_bytes())
        obs=response['actual']
        with np.load(target/'current_source_partial.npz',allow_pickle=False) as bank:
            head=json.loads(bank['metadata'].item());ident=json.loads(head['identity'])
            sums,grad,peaks=(bank[k].copy() for k in ('sums','gradient','peaks'))
        check(ident['endpoint']==terminal['endpoint_sha256'] and ident['origin']==origin and
              ident['x']==actual['x_sha256'] and ident['travel']==actual['d_sha256'] and
              ident['source']['order']==order and ident['source']['nt']==nt and
              ident['W']==frame['W'] and ident['A']==frame['A'] and ident['operator']==ctrl.operator_identity and
              (obs['x_sha256'],obs['d_sha256'],obs['operator_identity'],obs['source_rule'])==
              (actual['x_sha256'],actual['d_sha256'],ctrl.operator_identity,label) and
              head['payload']==[physical.raw(v) for v in (sums,grad,peaks)] and head['next_tile']==ident['tiles'] and
              np.allclose(sums[:2],[1000*obs['membrane_J'],1000*obs['bending_J']]) and
              response['gradient_sha256']==physical.raw(grad)==refs['shell_gradient']['raw_sha256'] and
              response['projected_force_sha256']==refs['projected_total']['raw_sha256'] and
              response['stationary']==bool(ctrl.allowed(obs)), 'Different completed independent source')
        for k,size in [('shell_gradient',3027),('projected_total',3023)]:
            ref=refs[k];path=target/ref['path']
            check(physical.digest(path)==ref['npz_sha256'],'Different independent gradient file')
            with np.load(path,allow_pickle=False) as bank:v=bank['values'].copy()
            check(v.shape==(size,) and physical.raw(v)==ref['raw_sha256'],'Different independent gradient')
            if k=='projected_total':
                check(np.isclose(np.max(np.abs(v)),obs['projected_inf'],rtol=2e-7,atol=2e-10),'Different projected residual')
        result['independent_sources'][label]=dict(response,gradient_arrays=refs,completed=head['next_tile'],
                                                  schedule=ident['schedule'],tiles=ident['tiles'])
        save(output,result)
    result['all_sources_stationary']=all(row['stationary'] for row in result['independent_sources'].values())
    save(output,result)


class SourcesComplete(Exception):
    pass


def run(a):
    profile={'OPENBLAS_CORETYPE':'Zen','OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1','MKL_NUM_THREADS':'1',
             'BLIS_NUM_THREADS':'1','NPY_DISABLE_CPU_FEATURES':'AVX512F,AVX512CD,AVX512_SKX,AVX512_CLX,AVX512_CNL,AVX512_ICL,AVX512_SPR'}
    if any(os.environ.get(k)!=v for k,v in profile.items()):
        env=os.environ.copy();env.update(profile)
        os.execve(sys.executable,[sys.executable,str(Path(__file__).resolve()),*sys.argv[1:]],env)
    import contact_H080_soft_free270_curvature_at_two_measured_surface_extrema_4f20805d as physical
    p=continuation.signed(a.plan,a.plan_sha256)
    registration=signed(p['reader_plan']);proof=signed(p['receipt']);request=signed(proof['request'])
    check(proof['archive']==registration['archive'] and digest(Path(physical.__file__).read_bytes())==request['producer'][1]
          and digest(Path(continuation.__file__).read_bytes())==p['continuation'][1],
          'Different registered curvature operator or material continuation')
    a.grid_dir.mkdir(parents=True,exist_ok=True);a.out.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        scratch=Path(tmp)
        child=copy(a);child.out=scratch/'replay_3023'
        data=restore(a,p,proof,registration,scratch,child.out)
        cur=proof['last_current']
        state={'current':dict(cur,material_frame=data[3])}
        # Reconstruct the verified footprint operators, then stop at the terminal control before any optimizer.
        translate=physical.translated
        def enter(fn,edits,**bindings):
            if fn is physical.SOLVER:
                return lambda: receive_terminal
            return translate(fn,edits,**bindings)
        def receive_terminal(folder,ctrl,high,start,seed,origin,contract,guard,make,old_face,axes):
            check(folder==child.out/'peak_field' and axes==[], 'Different final material dispatch')
            examine(a,physical,proof,data,ctrl,high,origin,contract,guard,make)
            raise SourcesComplete()
        restart=dict(request,expected_x=cur['x'],expected_endpoint=cur['state_sha256'],
                     expected_material_gradient=cur['saved_shell_gradient']['raw'],expected_travel=cur['d'])
        with patch.object(physical,'translated',enter):
            try:continuation.continue_material(child,restart,state)
            except SourcesComplete:return 0
        raise ValueError('The registered 3023-direction terminal control was not reached')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('cache','grid-dir','out','plan'):parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--tile-rings',type=int,default=2)
    parser.add_argument('--kernel-cache-mib',type=float,default=14000.)
    args=parser.parse_args()
    try:raise SystemExit(run(args))
    except Exception as exc:
        save(args.out/'actual_3023_terminal_source_stop.json',
             dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-6000:]))
        raise
