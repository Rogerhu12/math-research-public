"""Refine the two measured pressure footprints on the held 0.4 mm return-105 degree field."""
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

import contact_measured_synchronous_pad_penalty_exact_weights_4f20805d as parent
from contact_F15_30deg_fine_4f20805d import BASE,check,digest,raw,save
import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as download

HERE=Path(__file__).resolve()
PARTS=('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')


def verified_archive(a,p,work):
    path=a.grid_dir/'actual_return-105_endpoint.zip'
    receipt=p['archive']
    if not path.is_file() or digest(path)!=receipt['archive_sha256']:
        download.archive_download(receipt,path)
    check(path.stat().st_size==receipt['archive_bytes'] and digest(path)==receipt['archive_sha256'],
          'Different return-105 physical archive')
    name,signature=p['formal']
    check(digest(BASE/name)==signature,'Different original return-105 receipt')
    formal=json.loads((BASE/name).read_bytes())
    prod=formal['artifact']
    check((prod['id'],prod['bytes'],prod['zip_sha256'],formal['source_sha'])==
          (receipt['archive_id'],receipt['archive_bytes'],receipt['archive_sha256'],receipt['source_commit']),
          'Different return-105 publication and physical source')
    with ZipFile(path) as z:
        names=z.namelist()
        check(len(names)==len(set(names)),'Duplicate source member')
        def member(n):
            b=z.read(n)
            check(sha256(b).hexdigest()==p['members'][n],'Changed return-105 '+n)
            return b
        t=json.loads(member('field/terminal.json'));ptr=json.loads(member('field/progress.json'))
        sm=json.loads(member('penalty_summary.json'))
        name='field/'+t['endpoint']
        with np.load(BytesIO(member(name)),allow_pickle=False) as f:
            x,d=f['x'].copy(),f['d'].copy()
            m=json.loads(f['metadata'].item())
        check(t['stage']==sm['stage']=='complete' and t['full_allowed']==632 and
              t['final']==ptr['observed']==m['observed']==sm['final']==formal['current_equilibrium'] and
              p['members'][name]==t['endpoint_sha256']==ptr['state_sha256']==formal['current_endpoint'] and
              (x.shape,d.shape)==((639,),(2,)) and not d.any() and
              (raw(x),raw(d))==(formal['current_vectors']['x_sha256'],formal['current_vectors']['d_sha256']) and
              ptr['model_contract']==m['model_contract'] and m['origin']==ptr['origin']==t['origin'] and
              t['face']['grid']==formal['face_grid']==[48,512] and
              t['face']['coordinates']==formal['peak_material_positions'] and t['face']['envelope']==formal['face_envelope'],
              'Different original return-105 equilibrium, contact or common-grid peak')
        arrays={}
        for k,r in t['gradient_arrays'].items():
            n='field/'+r['path']
            check(r==formal['current_gradient_members'][k] and p['members'][n]==r['npz_sha256'],'Different saved force')
            with np.load(BytesIO(member(n)),allow_pickle=False) as f:v=f['values'].copy()
            check(list(v.shape)==r['shape'] and raw(v)==r['raw_sha256'],'Different force array '+k)
            arrays[k]=v
    return t,ptr,x,d,arrays


def peak_windows(sh,t):
    from contact_H040_strain_peak_material_windows_4f20805d import PeakWindows
    fingers=t['hand']['fingers']
    pressure=[finger['peak_material'] for finger in fingers]
    check(len(pressure)==2 and all(r['chart']=='shoulder' and r['side']==-1 for r in pressure) and
          [r['q'] for r in pressure]==[.003320801162726951]*2 and
          [r['u'] for r in pressure]==[5.988660995905543,2.8470683423157497] and
          [f['active_nodes'] for f in fingers]==[124,124], 'Different signed contact maxima')
    points=[dict(label=label,area_mm2=f['active_area_mm2'],pressure_peak_material=loc)
            for label,f,loc in zip(('plus_pad','minus_pad'),fingers,pressure,strict=True)]
    added=PeakWindows.from_pressure(sh,points,(2.5,))
    positions=np.array([v['u'] for v in pressure])
    samples=added.scalar_jets('shoulder',np.array([v['q'] for v in pressure]),positions,-1)[0]
    check(added.size==6 and samples.shape==(2,2) and np.linalg.matrix_rank(samples)==2,
          'Unresolved pressure-supported physical directions')
    return added,dict(pressure_anchors=pressure,values=samples.tolist(),old_fingers=fingers)

def correct(folder,control,high,start,seed,origin,contract,guard,build,face):
    from contact_H080_fixed_free50_phase_K36_equilibrium_4f20805d import stationary_field
    body=inspect.getsource(stationary_field)
    end="    if terminal['stage']!='accepted source, independent rules and peaks':"
    dim="N==1863 and n==1857 and nf==0 and ctrl.p.end=='free' and ctrl.shell.M==8 and ctrl.shell.K==36 and ctrl.shell.h==.8"
    check(body.count(end)==body.count(dim)==1,'Changed K36 deformed-field correction')
    body=body.split(end)[0]+'    return terminal\n'
    scope=dict(stationary_field.__globals__)
    exec(compile(body.replace(dim,"N==645 and n==638 and nf==0 and ctrl.p.end=='sync' and ctrl.shell.M==8 and ctrl.shell.K==12 and ctrl.shell.h==.4"),
                 inspect.getsourcefile(stationary_field)+'::six_peak_directions','exec'),scope)
    return scope['stationary_field'](folder,control,high,start,seed,origin,contract,guard,build,face)


def measure(a,p,arc,ctrl,contract,sp,guard):
    from amplitude_radial_equilibrium_4f20805d import RadialRule
    from contact_footprint_shell_embedding_4f20805d import augmented_contact
    from contact_footprint_source_work_4f20805d import shell_terms,contact_terms
    from contact_H080_sync_return310_M24_pressure36_4f20805d import saved,frame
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
          (bulk.size,bulk.K,bulk.M,bulk.h,len(bulk.basis.extra))==(639,12,8,.4,27) and
          W0.shape==(639,632) and A0.shape==(7,639) and
          [raw(a) for a in (A0,W0,H0)]==[p['original_frame'][k] for k in ('A_sync','W_sync','H0')] and
          not ctrl.soft and ctrl.p.end=='sync' and ctrl.p.penalty==256. and ctrl.theta==np.deg2rad(t['origin']['theta_deg']) and t['origin']['index']==123,
          'Different restored return-105 coordinates or hand')
    f=t['final']; parts={k:f[k] for k in PARTS}
    old=ShellRule(None,'g5t512');old.bind_signed(x,1000*f['shell_J'],arrays['shell_gradient'],parts)
    pre=ctrl.read(old,x,d)
    check(old.traversals==0 and ctrl.allowed(pre[2]) and close(pre[1],arrays['projected_total']) and
          close(pre[2]['finger_N'],f['finger_N']) and close(pre[2]['drive_torque_Nm'],f['drive_torque_Nm']),
          'Different original projected force at the measured equilibrium')
    added,sites=peak_windows(bulk,t)
    shell=joined_shell(a,bulk,added,x,t);cp=augmented_contact(ctrl.cp,shell,added)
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
    W=np.block([[W0,mats['top']],[np.zeros((6,632)),mats['local']]])
    A=np.column_stack((A0,np.zeros((7,6))))
    check(W.shape==(645,638) and H.shape==(645,645) and np.array_equal(W[:639,:632],W0) and
          np.array_equal(H[:639,:639],H0) and np.max(abs((A/np.linalg.norm(A,axis=1)[:,None])@W))<1.e-7,
          'Changed the accepted seven-row return-105 subspace')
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
    z=np.r_[x,np.zeros(6)]
    localg,contact_check=contact_terms(ctrl.cp,x,ctrl.theta,d,ctrl.p,added)
    _,gc,gd,torque,st=cp.value(z,ctrl.theta,d,ctrl.p.penalty)
    check(close(gc[:639],arrays['contact_gradient']) and close(gc[639:],localg) and
          close(gd,arrays['contact_travel_gradient']) and not arrays['fixed_gap_travel'].any() and
          [r['active_nodes'] for r in st['fingers']]==[r['active_nodes'] for r in t['hand']['fingers']],
          'Different pad work or active set at the original field')
    class Source(PhasePressureStream):
        def __init__(self,order,nt,cap):
            StreamedShell.__init__(self,bulk,sp,None,'source',nt,None,cap,order,a.grid_dir/'peak_source',0.,a.tile_rings,guard)
            self.foot=added;self.size=645;self.calibrated=set()
            def event(row):
                with (a.out/'peak_tangent.jsonl').open('a',encoding='utf8') as log:log.write(json.dumps(row)+'\n')
            self.record=event
    def rule(order,nt,cap,share):return ShellRule(Source(order,nt,cap),'g%dt%d'%(order,nt))
    for name in ('peak_source','cache_peak_source'):(a.grid_dir/name).mkdir(parents=True,exist_ok=True)
    high=rule(5,512,32,1.)
    native=dict(native,scope='Retained complete return-105 natural matrix with six waist coefficients.')
    report=dict(parent=parent_key,sites=sites,material_virtual_work=work_check,contact_virtual_work=contact_check,
        natural_frame=native,allowed_dimensions=[632,638],physical_dimensions=[639,645],source=f['source_rule'],
        original_response=f,original_face=t['face'])
    dest=a.out/'actual_105_pressure_displacement_comparison.json'
    try:
        stats=attach(high.stream,a.grid_dir/'cache_peak_source',a.kernel_cache_mib,dict(plan=a.plan_sha256,operator=ident),guard)
        high.bind_signed(z,1000*f['shell_J'],np.r_[arrays['shell_gradient'],values['g']],parts)
        start=control.read(high,z,d)
        check(high.traversals==0 and close(start[1][:632],pre[1]) and
              close(start[2]['total_potential_J'],f['total_potential_J']) and close(start[2]['finger_N'],f['finger_N']),
              'Different original equilibrium after six zero coefficients')
        report.update(stage='measured added material work',initial=start[2],new_projected_work=start[1][632:].tolist())
        save(dest,report)
        end=correct(a.out/'peak_field',control,high,start,(z,d),t['origin'],measured_contract,guard,rule,t['face'])
        report.update(stage=end['stage'],current=end['final'],endpoint=end['endpoint_sha256'])
        if end['stage']=='real source field':
            with np.load(a.out/'peak_field'/end['endpoint'],allow_pickle=False) as st:
                xx,dd=st['x'].copy(),st['d'].copy()
            check(raw(xx)==end['final']['x_sha256'] and raw(dd)==end['final']['d_sha256'],'Different accepted six-column field')
            moved=not np.array_equal(xx,z)
            if moved:
                level=read_level(shell,[('loaded',123,{'fingers':end['hand']['fingers']},xx,dd)],*t['face']['grid'])[0]
                faces=dict(grid=t['face']['grid'],envelope=envelope(level),coordinates=level['extrema'])
            else:
                faces={k:t['face'][k] for k in ('grid','envelope','coordinates')}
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
                original_fingers=t['hand']['fingers'],current_fingers=end['hand']['fingers'],current_vectors=vectors,
                comparison=delta,source_and_face_scope='G5/512 and 48 by 512 common face grid with material peak searches.')
        save(dest,report)
    finally:
        if 'stats' in locals():save(a.out/'fixed_source_cache.json',stats)
        high.stream.close()
    return report


def ring_columns(grid,rings,foot):
    values=np.zeros((len(rings),len(grid.u),3,foot.size))
    for i,r in enumerate(rings):
        side=int(grid.side[r])
        q=np.asarray([grid.q[r]])
        if grid.dq[r]<0 and foot.support_rows('shoulder',q,side):
            values[i]=foot.cartesian_columns('shoulder',q[:,None],grid.u[None,:],side)[0,0]
    return values


def restore_rows(a,old,foot,shell,columns,rebuilt,x,terminal):
    signed=old.observables
    grid=old.grid
    rings=np.asarray(old.rings)
    kept=np.arange(627);added=np.arange(627,639)
    check(old.K==12 and old.M==8 and old.h==.4 and signed.shape==(2,639) and
          rebuilt.shape==(2,645) and foot.size==6 and x.shape==(639,) and
          len(rings)==2 and set(grid.side[rings])=={-1,1},'Different measured return105 shell or material rings')
    independent=ring_columns(grid,rings,foot)
    sampled=columns[0,rings]
    check(independent.shape==sampled.shape==(2,len(grid.u),3,6),
          'Different local Cartesian ring positions')
    radial=np.stack((np.cos(grid.u),np.sin(grid.u),np.zeros_like(grid.u)),axis=-1)
    new_rows=[]
    for trig in (np.cos,np.sin):
        weights=radial*(2*trig(2*grid.u)/(len(grid.u)*len(rings)))[:,None]
        new_rows.append(np.einsum('uc,rucj->j',weights,independent,optimize=False))
    new_rows=np.asarray(new_rows)
    joined=np.column_stack((signed,new_rows))
    difference=rebuilt[:,:639]-signed
    def group(indices):
        d=difference[:,indices]
        return dict(columns=len(indices),exact=np.array_equal(d,np.zeros_like(d)),
                    unequal_values=int(np.count_nonzero(d)),
                    max_abs_by_CS=np.max(abs(d),axis=1).tolist())
    endpoint=terminal['final']
    observed=np.array([endpoint['projected_C_mm'],endpoint['projected_S_mm']])
    original_read=old.natural_observables+signed@x
    extended_read=shell.natural_observables+joined@np.r_[x,np.zeros(6)]
    gate=dict(original_return105_row_replay=bool(np.allclose(rebuilt[:,:639],signed,rtol=2e-10,atol=2e-11)),
              direct_ring_positions=bool(np.allclose(independent,sampled,rtol=2e-12,atol=2e-13)),
              direct_new_rows=bool(np.allclose(new_rows,rebuilt[:,639:],rtol=2e-12,atol=2e-13)),
              unchanged_old_rows=np.array_equal(joined[:,:639],signed),
              actual_old_CS=bool(np.allclose(original_read,observed,rtol=2e-7,atol=2e-8)),
              embedded_actual_CS=bool(np.allclose(extended_read,observed,rtol=2e-7,atol=2e-8)))
    save(a.out/'return105_two_ring_cartesian_observations.json',dict(
        original_endpoint=terminal['endpoint_sha256'],operator=terminal['operator'],x=raw(x),
        original_rows=raw(signed),rebuilt_original_rows=raw(rebuilt[:,:639]),
        prior_627_columns=group(kept),added_phase_columns=group(added),
        rings=rings.tolist(),sides=grid.side[rings].tolist(),native_q=grid.q[rings].tolist(),
        native_u_sha256=raw(grid.u),independent_ring_positions_sha256=raw(independent),
        native_ring_positions_sha256=raw(sampled),independent_new_rows=new_rows.tolist(),
        rebuilt_new_rows=rebuilt[:,639:].tolist(),
        native_minus_direct_max=float(np.max(abs(sampled-independent))),
        original_CS=observed.tolist(),signed_return105_CS=original_read.tolist(),
        rebuilt_original_CS=(old.natural_observables+rebuilt[:,:639]@x).tolist(),
        embedded_CS=extended_read.tolist(),joined_rows_sha256=raw(joined),checks=gate))
    check(all(gate.values()),'Different original return105 coordinate rows or material-ring response')
    return joined


def joined_shell(a,bulk,added,x,terminal):
    import contact_footprint_shell_embedding_4f20805d as embedding
    operator=embedding.augmented_shell
    before="""    shell.observables = np.asarray(obs)
    if not np.array_equal(original.observables,shell.observables[:,:original.size]):
        raise ValueError('Embedding changed the old material equator observables')"""
    code=inspect.getsource(operator)
    check(code.count(before)==1,'Changed original material-ring assembly')
    def complete(original,foot,shell,columns,rebuilt):
        return restore_rows(a,original,foot,shell,columns,rebuilt,x,terminal)
    scope=dict(operator.__globals__,complete=complete)
    body=code.replace(before,'    shell.observables=complete(original,foot,shell,columns,np.asarray(obs))')
    exec(compile(body,embedding.__file__+'::actual_105_ring_rows','exec'),scope)
    return scope['augmented_shell'](bulk,added)


def run(a):
    check(digest(a.plan)==a.plan_sha256,'Different six-direction pressure registration')
    p=json.loads(a.plan.read_bytes())
    for name,expected in p['operators'].items():check(digest(BASE/name)==expected,'Different '+name)
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    work=a.grid_dir/'physical_return105';work.mkdir(parents=True,exist_ok=True)
    arc=verified_archive(a,p,work)
    def registered(key):
        name,wanted=p[key]
        path=BASE/name
        check(digest(path)==wanted,'Different '+key)
        return path
    reg=registered('original_registration');weight=registered('weight_source')
    child=copy(a);child.out=work;child.registration=reg;child.registration_sha256=p['original_registration'][1]
    child.weight_source=weight;child.weight_source_sha256=p['weight_source'][1];child.profile='registered_arrays'
    child.stage='execute'
    original=parent.execute;code=inspect.getsource(original)
    marker="            report=dict(stage='same-field penalty replay',registration=a.registration_sha256,parent=reg['parent'],"
    check(code.count(marker)==1,'Changed the original synchronous seven-row control setup')
    code=code.replace(marker,'            return take_accepted(ctrl,contract,SimpleNamespace(geometry=geom),guard)\n'+marker)
    scope=dict(original.__globals__,take_accepted=lambda ctrl,co,sp,guard:measure(a,p,arc,ctrl,co,sp,guard))
    exec(compile(code,inspect.getsourcefile(original)+'::accepted_return105_control','exec'),scope)
    result=scope['execute'](child,json.loads(reg.read_bytes()))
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
        save(a.out/'failure_pressure_105.json',dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-5000:]))
        raise
