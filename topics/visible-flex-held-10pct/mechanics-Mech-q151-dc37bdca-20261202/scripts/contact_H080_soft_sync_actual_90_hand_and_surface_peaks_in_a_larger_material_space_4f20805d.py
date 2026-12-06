"""Measure the local displacement-space response at the actual 90-degree compliant synchronous grip."""
import argparse
import csv
import inspect
import json
import traceback
from copy import copy
from hashlib import sha256
from pathlib import Path
from types import FunctionType, SimpleNamespace
from unittest.mock import patch

import numpy as np
import contact_H080_soft_sync_actual70_to90_step2p5_4f20805d as angles
from contact_F15_30deg_fine_4f20805d import BASE, check, digest, raw, save

HERE=Path(__file__).resolve()
PARTS=('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')


def peak_windows(shell, terminal, out):
    from contact_H040_strain_peak_material_windows_4f20805d import PeakWindows
    fingers=terminal['hand']['fingers']
    pressure=[f['peak_material'] for f in fingers]
    points=[dict(label=label,area_mm2=finger['active_area_mm2'],pressure_peak_material=m)
            for label,finger,m in zip(('plus_pad','minus_pad'),fingers,pressure,strict=True)]
    check(all(r['chart']=='shoulder' for r in pressure) and all(p['area_mm2']>0 for p in points),
          'Missing measured material positions of the two active pads')
    patches=PeakWindows.from_pressure(shell,points,(2.5,))
    positions={}
    for face in ('exterior','interior'):
        extremum=max((terminal['face']['coordinates'][face+'_'+which] for which in ('min','max')),
                     key=lambda r:abs(r['strain']))
        check(abs(extremum['strain'])==terminal['face']['envelope'][face+'_max_abs_strain']
              and extremum['chart']=='shoulder','The controlling surface peak is outside the measured shoulder chart')
        p=dict(chart=extremum['chart'],side=extremum['side'],q=extremum['q'],u=extremum['u_rad'])
        value=patches.scalar_jets('shoulder',np.array([p['q']]),np.array([p['u']]),p['side'])[0,0]
        # Reuse a pressure-centred direction when its compact bump still has half its peak amplitude here.
        represented=bool(np.max(abs(value))>=.5)
        if not represented:
            distances=[abs(np.angle(np.exp(1j*(p['u']-s['u'])))) for s in pressure]
            area=fingers[int(np.argmin(distances))]['active_area_mm2']
            points.append(dict(label=face+'_peak',area_mm2=area,pressure_peak_material=p))
            patches=PeakWindows.from_pressure(shell,points,(2.5,))
        positions[face]=dict(material=extremum,existing_values=value.tolist(),added=not represented)
    registry=out/'new_material_work'/'identity.json'
    if registry.exists():
        prior=json.loads(registry.read_bytes())['owner']['material_windows']
        check(len(prior)==len(patches.patches),'Different resumed window count')
        for actual,stored in zip(patches.patches,prior,strict=True):
            check(actual.keys()==stored.keys() and actual['label']==stored['label'] and
                  actual['source_peak']==stored['source_peak'],'Different physical anchor on restart')
            for field in actual.keys()-{'label','source_peak'}:
                check(abs(actual[field]-stored[field])<=128*np.finfo(float).eps*max(1.,abs(stored[field])),
                      'Different material-window geometry on restart')
        patches=PeakWindows(prior)
    return patches,dict(pressure=pressure,face=positions,accepted_windows=patches.patches)


def correct(folder,control,high,start,seed,origin,contract,guard,build,face):
    from contact_H080_fixed_free50_phase_K36_equilibrium_4f20805d import stationary_field
    source=inspect.getsource(stationary_field)
    dimension="N==1863 and n==1857 and nf==0 and ctrl.p.end=='free' and ctrl.shell.M==8 and ctrl.shell.K==36 and ctrl.shell.h==.8"
    stop="    spec,cal=ctrl.spectrum(high,x,d,guard)"
    check(source.count(dimension)==1 and source.count(stop)==1,'Different current-field correction')
    source=source.replace(dimension,"N==size and n==size-7 and nf==2 and ctrl.p.end=='sync' and ctrl.shell.M==8 and ctrl.shell.K==12 and ctrl.shell.h==.8")
    source=source.split(stop)[0]+'    return terminal\n'
    scope=dict(stationary_field.__globals__,size=control.shell.size)
    exec(compile(source,inspect.getsourcefile(stationary_field)+'::compliant_synchronous_90','exec'),scope)
    return scope['stationary_field'](folder,control,high,start,seed,origin,contract,guard,build,face)


def local_response(a,p,old,model,W,F,sh,ex,cp,param,identity,high,old_rule,bind,guard):
    from amplitude_radial_equilibrium_4f20805d import RadialRule
    from contact_footprint_shell_embedding_4f20805d import augmented_contact
    from contact_footprint_source_work_4f20805d import shell_terms,contact_terms
    from contact_H080_sync_return310_M24_pressure36_4f20805d import saved,frame
    from contact_H040_strain_peak_material_windows_4f20805d import compare
    from contact_material_phase_on_pressure_footprints_4f20805d import PhasePressureStream
    from contact_parent_stream_rule_4f20805d import StreamedShell
    from contact_source_predict_correct_4f20805d import LoadedControl,ShellRule
    from contact_F15_held_face_peaks_4f20805d import read_level,envelope
    from contact_source_fixed_tile_cache_4f20805d import attach
    import contact_H040_soft_free270_three_measured_peaks_next_displacement_space_4f20805d as restart

    def document(spec):
        name,signature=spec
        check(digest(BASE/name)==signature,'Different original source '+name)
        return json.loads((BASE/name).read_bytes())
    receipt=document(p['accepted_19'])
    state=receipt['accepted'][18]
    full=document(p['complete_path'])
    check(old.doc['physical_model']==model==receipt['physical_model'] and
          old.doc['nodes'].keys()=={str(i) for i in range(19)} and full['accepted_count']==145 and
          full['first_return_reached'] and full['physical_archive']==p['full_archive'] and
          (param.h,param.gap,param.end,param.penalty,param.finger_stiffness)==(.8,'compliant','sync',128.,1.)
          and model['fixture']=='H080-compliant-sync' and model['pad']==[96,3072,128.,1.] and
          model['reference_weights']==[raw(b.weights) for b in cp.bands] and raw(cp.rest_centers)==model['centers'] and
          (sh.size,sh.K,sh.M,len(sh.basis.extra),W.shape)==(639,12,8,27,(639,632)) and
          [raw(z) for z in (ex.constraint_rows,W,F['H0'])]==[model[n] for n in ('A','W','H0')],
          'Different actual H080 shell, springs, contact or retained frame')
    x,d,row=old.restore(18)
    check(row['endpoint']==p['endpoint']==state['endpoint'] and row['source_predecessor']==old.restore(17)[2]['endpoint']
          and row['source_predecessor']==state['source_predecessor'] and row['theta_deg']==90.
          and row['selected_seed']=='source_predecessor' and row['stationary_on_fine_rule']
          and (raw(x),raw(d))==(state['x'],state['d']) and high.name==model['source_rule']=='g5t512',
          'Different original 90-degree equilibrium or predecessor')
    cycles,signature=p['whole_cycle_csv']
    check(digest(BASE/cycles)==signature,'Different complete 145-point measured cycle')
    with (BASE/cycles).open(newline='') as handle:rows=list(csv.DictReader(handle))
    check(len(rows)==145 and all(rows[j]['endpoint_sha256']==state['stored']['state_sha256']
          and float(rows[j]['theta_deg'])==90. for j in (18,126)),
          'Different 90-degree field on the measured outward and returning histories')
    ctrl=LoadedControl(sh,ex,cp,W,param,np.deg2rad(90.),identity)
    before=high.traversals
    bind(x)
    u,gs,parts=high(x)
    pre=ctrl.read(high,x,d)
    check(high.traversals==before and raw(gs)==state['stored']['shell_gradient_raw'] and
          raw(gs)==p['gradient'] and ctrl.operator_identity==row['operator_identity']==p['operator'] and
          ctrl.allowed(pre[2]) and np.allclose(pre[2]['finger_N'],state['open_N'],atol=2e-8,rtol=2e-7) and
          abs(pre[2]['amplitude_ratio']-state['amplitude_ratio'])<2e-8 and
          max(abs(pre[2][k]-state[j]) for k,j in [('drive_torque_Nm','drive_Nm'),
              ('upper_drive_torque_Nm','upper_Nm'),('lower_drive_torque_Nm','lower_Nm')])<2e-8,
          'Different same-field source force, opening force, amplitude or moment')
    _,gc,gd,_,stats=cp.value(x,ctrl.theta,d,param.penalty)
    level=read_level(sh,[('loaded',18,stats,x,d)],48,512)[0]
    face=dict(grid=[48,512],envelope=envelope(level),coordinates=level['extrema'])
    origin=dict(index=18,theta_deg=90.,endpoint=state['endpoint'],parent=state['source_predecessor'],
                model=identity,original_step_sha256=p['source_step'],original_639_operator=ctrl.operator_identity)
    t=dict(endpoint_sha256=state['stored']['state_sha256'],operator=ctrl.operator_identity,final=pre[2],
           face=face,origin=origin,hand=dict(fingers=stats['fingers'],fit=ex.iso.evaluate(x,ctrl.theta,stats)))
    arrays=dict(shell_gradient=gs,contact_gradient=gc,contact_travel_gradient=gd,spring_gradient=param.finger_stiffness*d)
    check(np.allclose(pre[1][-2:],gd+arrays['spring_gradient'],rtol=2e-9,atol=2e-12),'Different physical finger springs')
    check(digest(old.out/'source_step_018.json')==p['source_step'] and
          state['stored']['state_sha256']==p['endpoint'].split('/')[-1].removesuffix('.npz'),
          'The accepted 90-degree source step or endpoint identity changed')
    f=pre[2];bulk,A0,W0,H0=sh,ex.constraint_rows,W,F['H0']
    if getattr(sh,'_reference',None) is not None:
        check(raw(sh._reference)==model['H0'],'Different original natural energy matrix')
    sh._reference=H0
    close=lambda lhs,rhs:np.allclose(lhs,rhs,rtol=2e-7,atol=2e-8)
    sp=SimpleNamespace(geometry=inspect.getclosurevars(old_rule).nonlocals['geom'])
    local=copy(a);local.resume=a.material_resume;local.resume_sha256=a.material_resume_sha256
    FunctionType(restart.restore.__code__,dict(restart.restore.__globals__,HERE=HERE))(local,p)
    added,sites = peak_windows(bulk,t,a.out)
    added_count = added.size
    shell = joined_shell(a,bulk,added,x,t)
    cp = augmented_contact(ctrl.cp,shell,added)
    parent_key=dict(endpoint=t['endpoint_sha256'],x=raw(x),d=raw(d),operator=ctrl.operator_identity,
        source='g5t512',material_windows=added.patches,A=raw(A0),W=raw(W0),H0=raw(H0),plan=a.plan_sha256)
    def work():
        vector=np.cos(.713*(1+np.arange(added_count)));vector/=np.linalg.norm(vector)
        g,gram,local,test=shell_terms(bulk,x,added,RadialRule(sp.geometry,5,512,32),512,vector)
        fd=test['central_shell_action_Nmm'];exact=test['source_action_Nmm']
        check(abs(exact-fd[-1])<=5*abs(fd[0]-fd[-1])+1e-6*max(1.,abs(exact)),'Different new material virtual work')
        return dict(g=g,gram=gram,source_map=local),test
    values,work_check=saved(a.out/'new_material_work',parent_key,work)
    mats,native=saved(a.out/'new_natural_frame',parent_key,lambda:frame(shell,bulk,added,A0,W0,H0,values['source_map'],guard))
    H=np.block([[H0,mats['cross']],[mats['cross'].T,mats['small']]])
    W=np.block([[W0,mats['top']],[np.zeros((added_count,632)),mats['local']]])
    A=np.column_stack((A0,np.zeros((7,added_count))))
    check(W.shape==(639+added_count,632+added_count) and H.shape==(639+added_count,639+added_count) and np.array_equal(W[:639,:632],W0) and
          np.array_equal(H[:639,:639],H0) and np.max(abs((A/np.linalg.norm(A,axis=1)[:,None])@W))<1.e-7,
          'Changed the seven-row synchronous subspace')
    shell._reference=H
    def whitening(rows):
        if rows.shape==A[:6].shape:
            check(np.allclose(rows,A[:6],rtol=2.e-10,atol=2.e-12),'Changed upper polar rows')
            return None
        check(rows.shape==A.shape and max(np.linalg.norm(rows-A,axis=1)/np.linalg.norm(A,axis=1))<2.e-10,
              'Different six polar controls after adding waist support')
        return W
    shell.whitener=whitening
    try:ex=type(ctrl.ex)(shell,None,ctrl.p)
    finally:del shell.whitener
    ex.W=W;ex.Wrel=None;ex.constraint_rows=A;ex.contact=cp
    measured_contract=dict(parent=parent_key,A=raw(A),W=raw(W),H0=raw(H),source='g5t512')
    ident=sha256(json.dumps(measured_contract,sort_keys=True).encode()).hexdigest()
    control=type(ctrl)(shell,ex,cp,W,ctrl.p,ctrl.theta,ident)
    control.refine_contact_switch=True
    z=np.r_[x,np.zeros(added_count)]
    localg,contact_check=contact_terms(ctrl.cp,x,ctrl.theta,d,ctrl.p,added)
    _,gc,gd,torque,st=cp.value(z,ctrl.theta,d,ctrl.p.penalty)
    check(close(gc[:639],arrays['contact_gradient']) and close(gc[639:],localg) and
          close(gd,arrays['contact_travel_gradient']) and np.allclose(arrays['spring_gradient'],ctrl.stiffness*d,rtol=2e-9,atol=1e-10) and
          [r['active_nodes'] for r in st['fingers']]==[r['active_nodes'] for r in t['hand']['fingers']],
          'Different pad work or active set at the original field')
    class Source(PhasePressureStream):
        def __init__(self,order,nt,cap):
            StreamedShell.__init__(self,bulk,sp,None,'source',nt,None,cap,order,a.grid_dir/'peak_source',0.,a.tile_rings,guard)
            self.foot=added;self.size=639+added_count;self.calibrated=set()
            def event(row):
                with (a.out/'peak_tangent.jsonl').open('a',encoding='utf8') as log:log.write(json.dumps(row)+'\n')
            self.record=event
    def rule(order,nt,cap,share):return ShellRule(Source(order,nt,cap),'g%dt%d'%(order,nt))
    for name in ('peak_source','cache_peak_source'):(a.grid_dir/name).mkdir(parents=True,exist_ok=True)
    high=rule(5,512,32,1.)
    native=dict(native,scope='Retained complete 639-coordinate natural matrix; independent Cartesian material directions on the measured shoulder.')
    report=dict(parent=parent_key,sites=sites,material_virtual_work=work_check,contact_virtual_work=contact_check,
        natural_frame=native,allowed_shell_dimensions=[632,632+added_count],allowed_dimensions=[634,634+added_count],physical_dimensions=[639,639+added_count],spring_coordinates=2,source=f['source_rule'],
        original_response=f,original_face=t['face'])
    dest=a.out/'actual_soft_sync_90_material_space_comparison.json'
    try:
        stats=attach(high.stream,a.grid_dir/'cache_peak_source',max(0.,a.kernel_cache_mib),dict(plan=a.plan_sha256,operator=ident),guard)
        high.bind_signed(z,1000*f['shell_J'],np.r_[arrays['shell_gradient'],values['g']],parts)
        start=control.read(high,z,d)
        check(high.traversals==0 and close(start[1][:632],pre[1][:632]) and close(start[1][-2:],pre[1][-2:]) and
              close(start[2]['total_potential_J'],f['total_potential_J']) and close(start[2]['finger_N'],f['finger_N']),
              'Different original equilibrium after zero new material coefficients')
        report.update(stage='measured added material work',initial=start[2],new_projected_work=start[1][632:-2].tolist(),initial_spring_residual_N=start[1][-2:].tolist())
        save(dest,report)
        end=correct(a.out/'peak_field',control,high,start,(z,d),t['origin'],measured_contract,guard,rule,t['face'])
        report.update(stage=end['stage'],current=end['final'],endpoint=end['endpoint_sha256'])
        if end['stage']=='accepted source, independent rules and peaks':
            with np.load(a.out/'peak_field'/end['endpoint'],allow_pickle=False) as st:
                xx,dd=st['x'].copy(),st['d'].copy()
            check(raw(xx)==end['final']['x_sha256'] and raw(dd)==end['final']['d_sha256'],'Different accepted local field')
            moved=not np.array_equal(xx,z)
            faces=end['face']
            delta={k:compare(t['face']['envelope'][k],faces['envelope'][k]) for k in
                   ('middle_max_abs_strain','exterior_max_abs_strain','interior_max_abs_strain')}
            for k in ('membrane_J','bending_J','shell_J','contact_J','finger_J','total_potential_J','amplitude_ratio',
                      'upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm'):
                delta[k]=compare(f[k],end['final'][k],near_zero=k.endswith('_Nm'))
            delta['finger_N']=[compare(v,w) for v,w in zip(f['finger_N'],end['final']['finger_N'],strict=True)]
            from contact_held_finger_vector_4f20805d import finger_vectors
            new_hand=cp.value(xx,ctrl.theta,dd,ctrl.p.penalty)[-1]
            vectors=finger_vectors(cp,xx,ctrl.theta,dd,ctrl.p.penalty,new_hand,guard)
            report.update(stage='adjacent displacement space measured',material_field_moved=moved,current_face=faces,
                coordinate_change_l2=float(np.linalg.norm(xx-z)),
                maximum_native_position_change_mm=float(np.linalg.norm(shell.jets(xx)[0]-shell.jets(z)[0],axis=-1).max()),
                original_family_fit=t['hand']['fit'],current_family_fit=end['hand']['fit'],
                original_fingers=t['hand']['fingers'],current_fingers=end['hand']['fingers'],current_vectors=vectors,current_source_axes=end['source_axes'],original_held_actual=t['final'],
                original_two_travels_mm=d.tolist(),current_two_travels_mm=dd.tolist(),
                comparison=delta,source_and_face_scope='G5/512 and 48 by 512 common face grid with material peak searches.')
        save(dest,report)
    finally:
        if 'stats' in locals():save(a.out/'fixed_source_cache.json',stats)
        high.stream.close()
    return report


def joined_shell(a,bulk,added,x,terminal):
    from contact_H040_fixed_sync_return105_two_actual_pressure_windows_4f20805d import joined_shell as build
    from contact_H040_fixed_sync_return105_two_actual_pressure_windows_4f20805d import restore_rows as old
    code=inspect.getsource(old)
    for before,after in (('old.h==.4','old.h==.8'),
                         ('rebuilt.shape==(2,645) and foot.size==6','rebuilt.shape==(2,639+foot.size) and 6<=foot.size<=12'),
                         ('==(2,len(grid.u),3,6)','==(2,len(grid.u),3,foot.size)'),
                         ('np.zeros(6)','np.zeros(foot.size)'),
                         ("a.out/'return105_two_ring_cartesian_observations.json'",
                          "a.out/'held90_two_ring_cartesian_observations.json'")):
        check(code.count(before)==1,'Changed retained equatorial read '+before)
        code=code.replace(before,after)
    scope=dict(old.__globals__)
    exec(compile(code,inspect.getsourcefile(old)+'::measured_90_ring_rows','exec'),scope)
    apply=FunctionType(build.__code__,dict(build.__globals__,restore_rows=scope['restore_rows']))
    return apply(a,bulk,added,x,terminal)


def run(a):
    check(digest(a.plan)==a.plan_sha256 and bool(a.material_resume)==bool(a.material_resume_sha256),
          'Different local material request')
    p=json.loads(a.plan.read_bytes())
    for path,expected in p['operators'].items():
        check(digest(BASE/path)==expected,'Different material or grip operator '+path)
    check(a.segment_sha256==p['angle_registration'] and a.registration_sha256==p['grip_registration'] and
          a.resume_sha256==p['grip_resume'],'Different original H080 source request')
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    child=copy(a)
    child.out=a.grid_dir/'original_639_history'
    # Enter the already established frozen operator only after it has restored and checked its own material history.
    def received(_args,_oldplan,history,sh,ex,cp,param,identity,model,W,F,low,high,rule,bind,
                 original_read,advance,correct_field,guard,event):
        local=copy(a);local.kernel_cache_mib=_args.kernel_cache_mib
        result=local_response(local,p,history,model,W,F,sh,ex,cp,param,identity,high,rule,bind,guard)
        return 0 if result['stage']=='adjacent displacement space measured' else 2
    with patch.object(angles,'segment',received):
        return angles.run(child)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','registration','resume','segment','cache','grid-dir','out'):
        parser.add_argument('--'+key,type=Path,required=True)
    for key in ('plan','registration','resume','segment'):parser.add_argument('--'+key+'-sha256',required=True)
    parser.add_argument('--segment-resume',type=Path);parser.add_argument('--segment-resume-sha256')
    parser.add_argument('--through-index',type=int,default=144,choices=(144,))
    parser.add_argument('--kernel-cache-mib',type=float,default=-1.)
    parser.add_argument('--tile-rings',type=int,default=4);parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--material-resume',type=Path);parser.add_argument('--material-resume-sha256')
    a=parser.parse_args()
    try:raise SystemExit(run(a))
    except Exception as exc:
        a.out.mkdir(parents=True,exist_ok=True)
        save(a.out/'failure_soft_sync_90_material_comparison.json',dict(
            type=type(exc).__name__,message=str(exc)[:500],trace=traceback.format_exc()[-4500:]))
        raise
