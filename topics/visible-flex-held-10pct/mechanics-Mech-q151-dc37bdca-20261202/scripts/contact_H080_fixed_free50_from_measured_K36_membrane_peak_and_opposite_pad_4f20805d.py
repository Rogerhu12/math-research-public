"""Retain the actual K36 fixed-gap field and add two local Cartesian membrane windows."""
import argparse
from copy import copy
from hashlib import sha256
from io import BytesIO
import inspect
import json
from pathlib import Path
import traceback
from types import FunctionType
from zipfile import ZipFile

import numpy as np

import contact_H080_fixed_free50_measured_phase_K32_K36_4f20805d as parent
from contact_F15_30deg_fine_4f20805d import BASE,check,digest,raw,save
import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as download

HERE=Path(__file__).resolve()
PARTS=('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')


def verified_archive(a,p,work):
    path=a.grid_dir/'actual_K36_endpoint.zip'
    receipt=p['archive']
    if not path.is_file() or digest(path)!=receipt['archive_sha256']:
        download.archive_download(receipt,path)
    check(path.stat().st_size==receipt['archive_bytes'] and digest(path)==receipt['archive_sha256'],
          'Different K36 physical archive')
    name,signature=p['formal']
    check(digest(BASE/name)==signature,'Different original K36 receipt')
    formal=json.loads((BASE/name).read_bytes())
    prod=formal['producer']
    check((prod['artifact_id'],prod['zip_bytes'],prod['zip_sha256'],prod['source_sha'])==
          (receipt['archive_id'],receipt['archive_bytes'],receipt['archive_sha256'],receipt['source_commit']),
          'Different K36 publication and physical source')
    with ZipFile(path) as z:
        names=z.namelist()
        check(len(names)==len(set(names)),'Duplicate source member')
        def member(n):
            b=z.read(n)
            check(sha256(b).hexdigest()==p['members'][n],'Changed K36 '+n)
            return b
        t=json.loads(member('field/terminal.json'));ptr=json.loads(member('field/progress.json'))
        sm=json.loads(member('radial_space_summary.json'));frame=json.loads(member('natural_radial_frame.json'))
        name='field/'+t['endpoint']
        with np.load(BytesIO(member(name)),allow_pickle=False) as f:
            x,d=f['x'].copy(),f['d'].copy()
            m=json.loads(f['metadata'].item())
        check(t['stage']==sm['stage']=='complete' and t['full_allowed']==1857 and
              t['final']==ptr['observed']==m['observed']==sm['final']==formal['held'] and
              p['members'][name]==t['endpoint_sha256']==ptr['state_sha256']==formal['endpoint']['sha256'] and
              (x.shape,d.shape)==((1863,),(2,)) and not d.any() and
              (raw(x),raw(d))==(formal['endpoint']['x'],formal['endpoint']['d']) and
              ptr['model_contract']==m['model_contract'] and m['origin']==ptr['origin']==t['origin'] and
              t['face']['grid']==formal['matched_surface_grid']==[48,512] and
              t['face']['coordinates']==formal['face_locations'] and t['face']['envelope']==formal['face_envelope'],
              'Different original K36 equilibrium, contact or common-grid peak')
        for n in ['natural_radial_frame.json']+[v['path'] for v in frame['files'].values()]:
            dst=work/n
            dst.parent.mkdir(parents=True,exist_ok=True)
            dst.write_bytes(member(n))
        arrays={}
        for k,r in t['gradient_arrays'].items():
            n='field/'+r['path']
            check(r==formal['terminal_gradient_arrays'][k] and p['members'][n]==r['npz_sha256'],'Different saved force')
            with np.load(BytesIO(member(n)),allow_pickle=False) as f:v=f['values'].copy()
            check(list(v.shape)==r['shape'] and raw(v)==r['raw_sha256'],'Different force array '+k)
            arrays[k]=v
    return t,ptr,x,d,arrays


def peak_windows(sh,t):
    from contact_H040_strain_peak_material_windows_4f20805d import PeakWindows
    face=t['face']; peak=face['coordinates']['middle_min']; pads=t['hand']['fingers']
    check(abs(peak['strain'])==face['envelope']['middle_max_abs_strain'] and
          (peak['chart'],peak['side'],peak['q'],peak['u_rad'])==('shoulder',-1,.0047696571707992776,.7790917979361407),
          'Different measured global membrane extremum')
    pressure=[p['peak_material'] for p in pads]
    check(len(pressure)==2 and all(p['chart']=='shoulder' and p['side']==peak['side'] for p in pressure) and
          abs(abs(pressure[1]['u']-pressure[0]['u'])-np.pi)<1e-12 and
          abs(pressure[0]['u']-peak['u_rad'])<np.pi/2,'Different physical pad azimuths')
    # Shift both measured pad azimuths by the offset of the governing strain peak from its near pad.
    centers=[peak['u_rad'],float((peak['u_rad']+pressure[1]['u']-pressure[0]['u'])%(2*np.pi))]
    points=[dict(label='K36_membrane_'+str(j),area_mm2=pads[j]['active_area_mm2'],
                 pressure_peak_material=dict(chart=peak['chart'],side=peak['side'],q=peak['q'],u=u)) for j,u in enumerate(centers)]
    added=PeakWindows.from_pressure(sh,points,(2.5,))
    trial=added.scalar_jets('shoulder',np.full(2,peak['q']),np.array(centers),-1)[0]
    check(added.size==6 and trial.shape==(2,2) and np.linalg.matrix_rank(trial)==2,'Unresolved independent physical windows')
    return added,dict(strain_extremum=peak,pressure_anchors=pressure,window_centers=centers,values=trial.tolist())


def correct(folder,control,high,start,seed,origin,contract,guard,build,face):
    from contact_H080_fixed_free50_phase_K36_equilibrium_4f20805d import stationary_field
    body=inspect.getsource(stationary_field)
    end="    if terminal['stage']!='accepted source, independent rules and peaks':"
    dim='N==1863 and n==1857 and nf==0'
    check(body.count(end)==body.count(dim)==1,'Changed K36 deformed-field correction')
    body=body.split(end)[0]+'    return terminal\n'
    scope=dict(stationary_field.__globals__)
    exec(compile(body.replace(dim,'N==1869 and n==1863 and nf==0'),
                 inspect.getsourcefile(stationary_field)+'::six_peak_directions','exec'),scope)
    return scope['stationary_field'](folder,control,high,start,seed,origin,contract,guard,build,face)


def measure(a,p,arc,ctrl,contract,sp,guard):
    from amplitude_radial_equilibrium_4f20805d import RadialRule
    from contact_footprint_shell_embedding_4f20805d import augmented_shell,augmented_contact
    from contact_footprint_source_work_4f20805d import shell_terms,contact_terms
    from contact_H040_M16_pressure_footprint_correct_4f20805d import saved,frame
    from contact_H040_strain_peak_material_windows_4f20805d import compare
    from contact_material_phase_on_pressure_footprints_4f20805d import PhasePressureStream
    from contact_parent_stream_rule_4f20805d import StreamedShell
    from contact_source_predict_correct_4f20805d import ShellRule
    from contact_F15_held_face_peaks_4f20805d import read_level,envelope
    from contact_source_fixed_tile_cache_4f20805d import attach
    import contact_H040_soft_free270_three_measured_peaks_next_displacement_space_4f20805d as restart
    FunctionType(restart.restore.__code__,dict(restart.restore.__globals__,HERE=HERE))(a,p)
    t,ptr,x,d,arrays=arc
    bulk,A0,W0,H0=ctrl.shell,ctrl.A,ctrl.W,ctrl.shell._reference
    close=lambda x,y:np.allclose(x,y,rtol=2e-7,atol=2e-8)
    check(contract==ptr['model_contract'] and ctrl.operator_identity==t['operator'] and
          (bulk.size,bulk.K,bulk.M,bulk.h,len(bulk.basis.extra))==(1863,36,8,.8,27) and
          W0.shape==(1863,1857) and A0.shape==(6,1863) and
          [raw(a) for a in (A0,W0,H0)]==[contract[k] for k in ('A','W','H0')] and
          not ctrl.soft and ctrl.p.end=='free' and ctrl.p.penalty==256. and ctrl.theta==np.deg2rad(50.),
          'Different restored K36 coordinates or hand')
    f=t['final']; parts={k:f[k] for k in PARTS}
    old=ShellRule(None,'g5t512');old.bind_signed(x,1000*f['shell_J'],arrays['shell_gradient'],parts)
    pre=ctrl.read(old,x,d)
    check(old.traversals==0 and ctrl.allowed(pre[2]) and close(pre[1],arrays['projected_total']) and
          close(pre[2]['finger_N'],f['finger_N']) and close(pre[2]['drive_torque_Nm'],f['drive_torque_Nm']),
          'Different original projected force at the measured equilibrium')
    added,sites=peak_windows(bulk,t)
    shell=augmented_shell(bulk,added);cp=augmented_contact(ctrl.cp,shell,added)
    parent_key=dict(endpoint=t['endpoint_sha256'],x=raw(x),d=raw(d),operator=ctrl.operator_identity,
        source='g5t512',material_windows=added.patches,A=raw(A0),W=raw(W0),H0=raw(H0),plan=a.plan_sha256)
    def work():
        vector=np.cos(.713*(1+np.arange(6)));vector/=np.linalg.norm(vector)
        g,gram,local,test=shell_terms(bulk,x,added,RadialRule(sp.geometry,5,512,32),512,vector)
        fd=test['central_shell_action_Nmm'];exact=test['source_action_Nmm']
        check(abs(exact-fd[-1])<=5*abs(fd[0]-fd[-1])+1e-6*max(1.,abs(exact)),'Different six physical virtual works')
        return dict(g=g,gram=gram,source_map=local),test
    values,work_check=saved(a.out/'new_material_work',parent_key,work)
    mats,native=saved(a.out/'new_natural_frame',parent_key,lambda:frame(shell,bulk,added,A0,W0,H0,values['source_map'],guard))
    H=np.block([[H0,mats['cross']],[mats['cross'].T,mats['small']]])
    W=np.block([[W0,mats['top']],[np.zeros((6,1857)),mats['local']]])
    A=np.column_stack((A0,np.zeros((6,6))))
    check(W.shape==(1869,1863) and H.shape==(1869,1869) and np.array_equal(W[:1863,:1857],W0) and
          np.array_equal(H[:1863,:1863],H0) and np.max(abs((A/np.linalg.norm(A,axis=1)[:,None])@W))<1.e-7,
          'Changed the accepted six-row K36 subspace')
    shell._reference=H
    def whitening(rows):
        check(rows.shape==A.shape and max(np.linalg.norm(rows-A,axis=1)/np.linalg.norm(A,axis=1))<2.e-10,
              'Different six polar controls after adding waist support')
        return W
    shell.whitener=whitening
    try:ex=type(ctrl.ex)(shell,None,ctrl.p)
    finally:del shell.whitener
    ex.W=ex.Wrel=W;ex.constraint_rows=A;ex.contact=cp
    measured_contract=dict(parent=parent_key,A=raw(A),W=raw(W),H0=raw(H),source='g5t512')
    ident=sha256(json.dumps(measured_contract,sort_keys=True).encode()).hexdigest()
    control=type(ctrl)(shell,ex,cp,W,ctrl.p,ctrl.theta,ident)
    z=np.r_[x,np.zeros(6)]
    localg,contact_check=contact_terms(ctrl.cp,x,ctrl.theta,d,ctrl.p,added)
    _,gc,gd,torque,st=cp.value(z,ctrl.theta,d,ctrl.p.penalty)
    check(close(gc[:1863],arrays['contact_gradient']) and close(gc[1863:],localg) and
          close(gd,arrays['contact_travel_gradient']) and not arrays['fixed_gap_travel'].any() and
          [r['active_nodes'] for r in st['fingers']]==[r['active_nodes'] for r in t['hand']['fingers']],
          'Different pad work or active set at the original field')
    class Source(PhasePressureStream):
        def __init__(self,order,nt,cap):
            StreamedShell.__init__(self,bulk,sp,None,'source',nt,None,cap,order,a.grid_dir/'peak_source',0.,a.tile_rings,guard)
            self.foot=added;self.size=1869;self.calibrated=set()
            def event(row):
                with (a.out/'peak_tangent.jsonl').open('a',encoding='utf8') as log:log.write(json.dumps(row)+'\n')
            self.record=event
    def rule(order,nt,cap,share):return ShellRule(Source(order,nt,cap),'g%dt%d'%(order,nt))
    for name in ('peak_source','cache_peak_source'):(a.grid_dir/name).mkdir(parents=True,exist_ok=True)
    high=rule(5,512,32,1.)
    native=dict(native,scope='Retained complete K36 natural matrix with six waist coefficients.')
    report=dict(parent=parent_key,sites=sites,material_virtual_work=work_check,contact_virtual_work=contact_check,
        natural_frame=native,allowed_dimensions=[1857,1863],physical_dimensions=[1863,1869],source=f['source_rule'],
        original_response=f,original_face=t['face'])
    dest=a.out/'actual_50_membrane_displacement_comparison.json'
    try:
        stats=attach(high.stream,a.grid_dir/'cache_peak_source',a.kernel_cache_mib,dict(plan=a.plan_sha256,operator=ident),guard)
        high.bind_signed(z,1000*f['shell_J'],np.r_[arrays['shell_gradient'],values['g']],parts)
        start=control.read(high,z,d)
        check(high.traversals==0 and close(start[1][:1857],pre[1]) and
              close(start[2]['total_potential_J'],f['total_potential_J']) and close(start[2]['finger_N'],f['finger_N']),
              'Different original equilibrium after six zero coefficients')
        report.update(stage='measured added material work',initial=start[2],new_projected_work=start[1][1857:].tolist())
        save(dest,report)
        end=correct(a.out/'peak_field',control,high,start,(z,d),t['origin'],measured_contract,guard,rule,t['face'])
        report.update(stage=end['stage'],current=end['final'],endpoint=end['endpoint_sha256'])
        if end['stage']=='real source field':
            with np.load(a.out/'peak_field'/end['endpoint'],allow_pickle=False) as st:
                xx,dd=st['x'].copy(),st['d'].copy()
            check(raw(xx)==end['final']['x_sha256'] and raw(dd)==end['final']['d_sha256'],'Different accepted six-column field')
            moved=not np.array_equal(xx,z)
            if moved:
                level=read_level(shell,[('loaded',10,{'fingers':end['hand']['fingers']},xx,dd)],*t['face']['grid'])[0]
                faces=dict(grid=t['face']['grid'],envelope=envelope(level),coordinates=level['extrema'])
            else:
                faces={k:t['face'][k] for k in ('grid','envelope','coordinates')}
            delta={k:compare(t['face']['envelope'][k],faces['envelope'][k]) for k in
                   ('middle_max_abs_strain','exterior_max_abs_strain','interior_max_abs_strain')}
            for k in ('membrane_J','bending_J','shell_J','contact_J','finger_J','total_potential_J','amplitude_ratio',
                      'upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm'):
                delta[k]=compare(f[k],end['final'][k],near_zero=k.endswith('_Nm'))
            delta['finger_N']=[compare(v,w) for v,w in zip(f['finger_N'],end['final']['finger_N'],strict=True)]
            report.update(stage='adjacent displacement space measured',material_field_moved=moved,current_face=faces,
                comparison=delta,source_and_face_scope='G5/512 and 48 by 512 common face grid with material peak searches.')
        save(dest,report)
    finally:
        if 'stats' in locals():save(a.out/'fixed_source_cache.json',stats)
        high.stream.close()
    return report


def run(a):
    check(digest(a.plan)==a.plan_sha256,'Different six-direction request')
    p=json.loads(a.plan.read_bytes())
    for name,expected in p['operators'].items():check(digest(BASE/name)==expected,'Changed '+name)
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    work=a.grid_dir/'accepted_K36_frame';work.mkdir(parents=True,exist_ok=True)
    archive=verified_archive(a,p,work)
    def registered(name):
        path,expected=p[name];path=BASE/path
        check(digest(path)==expected,'Different original registration '+name)
        return path
    oldplan=registered('K36_registration');weight=registered('K36_weight_source')
    rec=json.loads(oldplan.read_bytes())
    original_profile=BASE/rec['pad_profile']
    check(digest(original_profile)==rec['pad_profile_sha256'],'Different signed K36 physical pad profile')
    child=copy(a);child.out=work;child.resume=None;child.weight_source=weight
    child.registration=oldplan;child.registration_sha256=p['K36_registration'][1]
    child.stage='execute';child.profile='registered_arrays';child.weight_source_sha256=p['K36_weight_source'][1]
    fn=parent.execute;code=inspect.getsource(fn)
    marker="        report=dict(stage='embedded actual parent',registration=a.registration_sha256"
    check(code.count(marker)==1,'Changed original K36 constrained source setup')
    code=code.split(marker)[0]+'        return take_accepted(c,contract,SimpleNamespace(geometry=geom),guard)\n'
    scope=dict(fn.__globals__,take_accepted=lambda c,co,sp,guard:measure(a,p,archive,c,co,sp,guard))
    exec(compile(code,inspect.getsourcefile(fn)+'::accepted_K36_source','exec'),scope)
    result=scope['execute'](child,rec,json.loads(original_profile.read_bytes()))
    return 0 if result['stage']=='adjacent displacement space measured' else 2


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','out','grid-dir','cache'):parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True);parser.add_argument('--resume',type=Path);parser.add_argument('--resume-sha256')
    parser.add_argument('--kernel-cache-mib',type=float,default=12000.);parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--minutes',type=float,default=268.)
    a=parser.parse_args()
    try:raise SystemExit(run(a))
    except Exception as exc:
        a.out.mkdir(parents=True,exist_ok=True)
        save(a.out/'failure_membrane_50.json',dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-5000:]))
        raise
