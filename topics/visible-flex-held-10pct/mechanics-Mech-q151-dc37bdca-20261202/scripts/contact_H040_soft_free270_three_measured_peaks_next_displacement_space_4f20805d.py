"""Refine the measured H.4 spring-held 270-degree displacement peaks at the original 4096 angular source."""
import argparse
import hashlib
from io import BytesIO
import json
from pathlib import Path
import traceback
from unittest.mock import patch
from zipfile import ZipFile

import contact_H040_pressure_2435_source4096_4f20805d as owner
import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,check,digest,raw,save
import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as transport

HERE=Path(__file__).resolve()
PARTS=('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')


def archived_parent(a,p):
    rec=p['archive']
    path=a.grid_dir/'accepted270.zip'
    if not path.exists() or digest(path)!=rec['archive_sha256']:
        transport.archive_download(rec,path)
    check(digest(path)==rec['archive_sha256'] and path.stat().st_size==rec['archive_bytes'],'Different accepted 270-degree archive')
    formal_path,sha=p['parent_result']
    check(digest(BASE/formal_path)==sha,'Different measured 2435 response')
    result=json.loads((BASE/formal_path).read_bytes())
    def owned(z,name):
        b=z.read(name)
        check(hashlib.sha256(b).hexdigest()==p['members'][name],'Different archived material '+name)
        return b
    with ZipFile(path) as z:
        check(len(z.namelist())==len(set(z.namelist())),'Duplicate original member')
        t=json.loads(owned(z,'field/terminal.json'));ptr=json.loads(owned(z,'field/progress.json'))
        name='field/'+t['endpoint']
        with np.load(BytesIO(owned(z,name)),allow_pickle=False) as data:
            x,d=data['x'].copy(),data['d'].copy();meta=json.loads(data['metadata'].item())
        check(ptr['file']==t['endpoint'] and meta['model_contract']==ptr['model_contract']
              and t['operator']==result['operator'] and ptr['observed']==meta['observed']==t['final']==result['final_g5t4096']
              and t['face']==result['face'] and t['full_allowed']==2435 and ptr['rule']==meta['rule']=='g5t4096'
              and t['origin']==meta['origin']==ptr['origin'] and t['origin']['index']==54 and t['origin']['theta_deg']==270
              and p['members'][name]==ptr['state_sha256']==t['endpoint_sha256']==result['endpoint_sha256']
              and t['final']['x_sha256']==raw(x) and t['final']['d_sha256']==raw(d),
              'Different field, spring configuration, source or peak measurement')
        arrays={}
        for key,m in t['gradient_arrays'].items():
            check(m==result['gradient_arrays'][key] and m['npz_sha256']==p['members']['field/'+m['path']],
                  'Different original force registration')
            with np.load(BytesIO(owned(z,'field/'+m['path'])),allow_pickle=False) as q:
                values=q['values'].copy()
            check(values.shape==tuple(m['shape']) and raw(values)==m['raw_sha256'],'Different original force array')
            arrays[key]=values
    return x,d,arrays,t,ptr,result


def restore(a,p):
    if a.resume is None:return
    check(digest(a.resume)==a.resume_sha256,'Different recovery request')
    from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
    from contact_source_path_inputs_4f20805d import member
    rec=json.loads(a.resume.read_bytes());rr,zz=branch_archive(rec,a.grid_dir/'restart')
    with zz as z:
        check(rr['script_sha256']==digest(HERE) and rr['job']['args'][:4]==['--plan','{task}/'+p['plan_path'],
              '--plan-sha256',a.plan_sha256],'Different peak correction producer')
        for name in rr['outputs']:
            path=Path(name)
            if '..' in path.parts or path.is_absolute():
                raise ValueError('Invalid source path')
            if path.parts[0] in ('new_material_work','new_natural_frame','peak_field') and path.suffix in ('.json','.npz'):
                dst=a.out/path;dst.parent.mkdir(exist_ok=True,parents=True);dst.write_bytes(member(z,rr,name))


def run(a):
    from contact_F15_30deg_fine_4f20805d import check
    check(digest(a.plan)==a.plan_sha256,'Different displacement correction plan')
    p=json.loads(a.plan.read_bytes())
    for name,sha in p['operators'].items():
        check(digest(BASE/name)==sha,'Different registered operator '+name)
    a.grid_dir.mkdir(parents=True,exist_ok=True);a.out.mkdir(parents=True,exist_ok=True)
    x,d,arrays,t,ptr,result=archived_parent(a,p)
    restore(a,p)
    status_path=a.out/'actual_peak_displacement_comparison.json'
    report=dict(original_field=t['endpoint_sha256'],original_x=raw(x),original_d=raw(d),
                original_operator=t['operator'],primary_rule='g5t4096',coarse_grid=t['face']['grid'],
                physical_parent=result['archive'],status='restored original 2435 field')
    save(status_path,report)
    class Replayed(Exception):
        pass

    def dispatch(folder,ctrl,old_rule,start,seed,origin,contract,guard,unused_make,earlier_face,source_axes):
        from amplitude_radial_equilibrium_4f20805d import RadialRule
        from contact_footprint_shell_embedding_4f20805d import augmented_shell,augmented_contact
        from contact_footprint_source_work_4f20805d import shell_terms,contact_terms
        from contact_H040_M16_pressure_footprint_correct_4f20805d import saved,frame
        from contact_H040_strain_peak_material_windows_4f20805d import windows,JoinedWindows,PeakStream,correct_and_read,compare
        from contact_source_predict_correct_4f20805d import ShellRule
        from contact_source_fixed_tile_cache_4f20805d import attach
        old=old_rule.stream
        check(ctrl.operator_identity==t['operator'] and contract==ptr['model_contract'] and
              origin==t['origin'] and old_rule.name=='g5t4096' and
              [raw(ctrl.A),raw(ctrl.W),raw(ctrl.shell._reference)]==[result['frame'][k] for k in ('A','W','H0')]
              and (ctrl.soft,ctrl.stiffness,ctrl.p.end,ctrl.p.h,ctrl.p.contact_radial,ctrl.p.contact_angular,ctrl.p.penalty)==
                  (True,1.,'free',.4,96,3072,128.),'Different six rows, source field or compliant fingers')
        f=t['final'];parts={key:f[key] for key in PARTS}
        old_rule.bind_signed(x,1000*f['shell_J'],arrays['shell_gradient'],parts)
        previous=old_rule.traversals
        replay=ctrl.read(old_rule,x,d)
        close=lambda v,w:np.allclose(v,w,rtol=2e-7,atol=2e-8)
        check(old_rule.traversals==previous and ctrl.allowed(replay[2]) and
              close(replay[1],arrays['projected_total']) and close(replay[2]['finger_N'],f['finger_N']) and
              close(replay[2]['total_potential_J'],f['total_potential_J']),'Different restored 4096 force or balance')
        added,hits=windows(old.old,old.foot,t['face'])
        all_windows=JoinedWindows(old.foot,added)
        sh=augmented_shell(old.old,all_windows)
        cp0=type(ctrl.cp)(old.old,96,3072,10.)
        cp=augmented_contact(cp0,sh,all_windows)
        parent=dict(field=t['endpoint_sha256'],x=raw(x),d=raw(d),old_operator=ctrl.operator_identity,
                    original_windows=old.foot.patches,new_windows=added.patches,new_scalar_shapes='C3 bump',
                    old_A=raw(ctrl.A),old_W=raw(ctrl.W),old_H0=raw(ctrl.shell._reference),
                    rule_radial_hashes=old.rule['radial_node_and_weight_hashes'],u=raw(old.u),plan=a.plan_sha256)
        def work():
            direction=np.cos(.713*(1+np.arange(added.size)));direction/=np.linalg.norm(direction)
            g,G,W,details=shell_terms(ctrl.shell,x,added,RadialRule(old.sp.geometry,5,4096,32),4096,direction)
            fd=details['central_shell_action_Nmm'];value=details['source_action_Nmm']
            check(abs(value-fd[-1])<=5*abs(fd[0]-fd[-1])+1e-6*max(1.,abs(value)),'Different directional material work')
            return dict(g=g,gram=G,source_map=W),details
        partial,witness=saved(a.out/'new_material_work',parent,work)
        mats,native=saved(a.out/'new_natural_frame',parent,lambda:frame(sh,ctrl.shell,added,ctrl.A,ctrl.W,
                                    ctrl.shell._reference,partial['source_map'],guard))
        native=dict(native,scope='Retain all 2439 original coordinates and append twelve independent localized components.')
        H=np.block([[ctrl.shell._reference,mats['cross']],[mats['cross'].T,mats['small']]])
        W=np.block([[ctrl.W,mats['top']],[np.zeros((12,2433)),mats['local']]])
        A=np.column_stack((ctrl.A,np.zeros((6,12))))
        check(W.shape==(2451,2445) and np.array_equal(W[:2439,:2433],ctrl.W) and
              np.array_equal(H[:2439,:2439],ctrl.shell._reference) and np.max(abs((A/np.linalg.norm(A,axis=1)[:,None])@W))<1e-7,
              'Changed retained coordinates or gauge')
        sh._reference=H
        def whiten(rows):
            check(rows.shape==A.shape and max(np.linalg.norm(rows-A,axis=1)/np.linalg.norm(A,axis=1))<2e-10,
                  'Different original held rows')
            return W
        sh.whitener=whiten
        try:experiment=type(ctrl.ex)(sh,None,ctrl.p)
        finally:del sh.whitener
        experiment.W=experiment.Wrel=W;experiment.constraint_rows=A
        new_contract=dict(parent=parent,A=raw(A),W=raw(W),H0=raw(H),source='g5t4096')
        operator=hashlib.sha256(json.dumps(new_contract,sort_keys=True).encode()).hexdigest()
        fresh=type(ctrl)(sh,experiment,cp,W,ctrl.p,ctrl.theta,operator)
        def record(row):
            with (a.out/'peak_tangent.jsonl').open('a',encoding='utf-8') as stream:
                stream.write(json.dumps(row)+'\n')
        (a.grid_dir/'new_source').mkdir(parents=True,exist_ok=True)
        (a.grid_dir/'peak_cache').mkdir(parents=True,exist_ok=True)
        def make(order,nt,cap,share):
            stream=PeakStream(old.old,all_windows,record,old.sp,None,'source',nt,None,cap,order,
                              a.grid_dir/'new_source',0.,a.tile_rings,guard)
            return ShellRule(stream,'g%dt%d'%(order,nt))
        z=np.r_[x,np.zeros(12)]
        g_contact,contact_witness=contact_terms(ctrl.cp,x,ctrl.theta,d,ctrl.p,added)
        _,gc,gd,_,_=cp.value(z,ctrl.theta,d,ctrl.p.penalty)
        check(close(gc[:2439],arrays['contact_gradient']) and close(gc[2439:],g_contact) and
              close(gd,arrays['contact_travel_gradient']),'Changed pressure forces or independent spring travel work')
        high=make(5,4096,32,1.)
        try:
            cache_stats=attach(high.stream,a.grid_dir/'peak_cache',a.kernel_cache_mib,
                   dict(registration=a.plan_sha256,operator=fresh.operator_identity),guard)
            high.bind_signed(z,1000*f['shell_J'],np.r_[arrays['shell_gradient'],partial['g']],parts)
            initial=fresh.read(high,z,d)
            check(high.traversals==0 and close(np.r_[initial[1][:2433],initial[1][-2:]],replay[1]) and
                  close(initial[2]['total_potential_J'],f['total_potential_J']),'Zero embedding changed the physical field')
            report.update(status='new material and contact gradients measured',source=parent,current_operator=fresh.operator_identity,
                full_allowed=[2435,2447],new_physical_coefficients=12,old_peak_coverage=hits,native_frame=native,
                material_work=witness,contact_work=contact_witness,original_field_source=f,initial=initial[2],
                added_projected_work=initial[1][2433:2445].tolist())
            save(status_path,report)
            terminal,face=correct_and_read(original_solver,a.out/'peak_field',fresh,high,initial,(z,d),origin,new_contract,guard,make,t['face'])
            report.update(status=terminal['stage'],endpoint=terminal['endpoint_sha256'],observed=terminal['final'])
            if face is not None:
                now=terminal['final'];prior=t['face']['envelope'];current=face['envelope']
                delta={k:compare(prior[k],current[k]) for k in ('middle_max_abs_strain','exterior_max_abs_strain','interior_max_abs_strain')}
                for k in ('total_potential_J','shell_J','membrane_J','bending_J','contact_J','finger_J','amplitude_ratio',
                          'upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm'):
                    delta[k]=compare(f[k],now[k],near_zero=k.endswith('_Nm'))
                for k in ('finger_N','finger_travel_mm'):
                    delta[k]=[compare(v,w) for v,w in zip(f[k],now[k],strict=True)]
                report.update(status='adjacent displacement space measured',actual_face=face,old_face=t['face'],
                    comparison=delta,material_field_changed=not face['same_physical_surface_as_parent'],
                    qualification='The comparisons apply to these two displacement spaces at the same 270-degree control and face sampling.')
            save(status_path,report)
        finally:
            if 'cache_stats' in locals():save(a.out/'fixed_source_cache.json',cache_stats)
            high.stream.close()
        raise Replayed()

    physical,sha=p['assembly']
    check(digest(BASE/physical)==sha,'Different signed 4096 assembly')
    args=argparse.Namespace(**vars(a))
    args.plan,args.plan_sha256=BASE/physical,sha
    args.out=a.grid_dir/'original4096';args.grid_dir=a.grid_dir/'assembly';args.resume=args.resume_sha256=None
    args.kernel_cache_mib=0.
    import contact_H040_pressure4096_correct_4f20805d as method
    original_solver=method.stationary_field
    with patch.object(method,'stationary_field',dispatch):
        try:owner.run(args)
        except Replayed:pass
    check(report['status'] in ('adjacent displacement space measured','source residual unresolved'),
          'Original 4096 assembly did not reach its registered current-field operator')
    return 0 if report['status']=='adjacent displacement space measured' else 2


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('cache','grid-dir','out','plan'):parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True);parser.add_argument('--resume',type=Path);parser.add_argument('--resume-sha256')
    parser.add_argument('--minutes',type=float,default=270.);parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--kernel-cache-mib',type=float,default=12000.)
    a=parser.parse_args()
    try:raise SystemExit(run(a))
    except Exception as exc:
        a.out.mkdir(parents=True,exist_ok=True)
        save(a.out/'failure_peak_field.json',dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-5000:]))
        raise
