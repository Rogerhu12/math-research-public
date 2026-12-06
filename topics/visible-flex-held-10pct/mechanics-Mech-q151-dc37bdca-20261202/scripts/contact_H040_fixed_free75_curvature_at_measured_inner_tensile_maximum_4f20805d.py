"""Refine the measured inner tensile maximum of the 0.4 mm fixed-gap free-yaw grip at 75 degrees."""
import argparse
from copy import copy
from hashlib import sha256
import inspect
import json
import os
from pathlib import Path
import traceback
from types import FunctionType

for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[key]='1'
os.environ['OPENBLAS_CORETYPE']='Zen'
os.environ['NPY_DISABLE_CPU_FEATURES']='AVX512F,AVX512CD,AVX512_SKX,AVX512_CLX,AVX512_CNL,AVX512_ICL,AVX512_SPR'

import numpy as np
import contact_H040_out75_two_measured_phase_fields_radial96_4f20805d as faces
from contact_F15_30deg_fine_4f20805d import BASE,check,digest,raw,save
from contact_source_path_inputs_4f20805d import archive,member,raw_arrays

HERE=Path(__file__).resolve()
PARTS=('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')


def signed(reference):
    name,h=reference
    file=BASE/name
    check(digest(file)==h,'Different registered input '+name)
    return json.loads(file.read_bytes())


def parent(a,p,frame_dir):
    cfg=signed(p['face_registration'])
    table=signed(p['matched_faces'])['fixed_free_outgoing_75']
    row=table['fields'][1]
    reg=cfg['fields'][1]
    previous=a.grid_dir/'signed_fields'
    x,d,t,frame=faces.source(reg,previous)
    check(reg['M']==row['M']==12 and reg['artifact_id']==p['archive_id'] and reg['zip_sha256']==p['archive_sha256'] and
          row['owner']==[p['face_registration'][1],reg['receipt_sha256'],t['endpoint_sha256'],raw(x),raw(d)] and
          row['field']==t['final'] and row['grid']==[96,512] and row['old_48_by_512']==t['face']['envelope'] and
          row['principal_coordinates']['interior_max']==p['inner_tensile_maximum'] and
          row['new_envelope']['interior_max_abs_strain']==p['inner_tensile_maximum']['strain'] and
          raw(x)==p['x_sha256'] and t['operator']==p['operator'] and t['full_allowed']==1821,
          'Different actual 75-degree inner-face field or material chart')
    rr,pack=archive(reg,previous)
    with pack as z:
        ptr=json.loads(member(z,rr,'field/progress.json'))
        for name in ['phase_frame.json']+[ref['path'] for ref in frame['arrays'].values()]:
            file=frame_dir/name
            file.parent.mkdir(exist_ok=True,parents=True)
            file.write_bytes(member(z,rr,name))
        forces={}
        for name,ref in t['gradient_arrays'].items():
            key='field/'+ref['path']
            values=raw_arrays(z,rr,key)['values']
            check(raw(values)==ref['raw_sha256'] and list(values.shape)==ref['shape'] and
                  rr['outputs'][key]['sha256']==p['force_members'][key]==ref['npz_sha256'],
                  'Different signed terminal force '+name)
            forces[name]=values
        check(set(forces)=={'shell_gradient','contact_gradient','contact_travel_gradient','fixed_gap_travel','projected_total'} and
              ptr['model_contract']['frame_sha256']==digest(frame_dir/'phase_frame.json') and
              all(frame[k]==ptr['model_contract'][k] for k in ('A','W','H0')),
              'Different registered force or natural frame')
    return x,d,t,ptr,forces,row,cfg,frame


def curvature_window(shell,x,t,peak):
    from contact_readback_4f20805d import Sample
    from contact_material_footprint_ritz_4f20805d import Footprints
    from contact_H040_strain_peak_material_windows_4f20805d import PeakWindows
    from q151_ritz import forms,L
    class PrincipalWindow(PeakWindows):
        def scalar_jets(self,chart,q,u,side):
            jets=Footprints.scalar_jets(self,chart,q,u,side)
            coeff=np.asarray(self.patches[0]['principal_quadratic_coefficients'])
            return (jets[...,3:6]@coeff)[...,None]

    q,u,side=peak['q'],peak['u_rad'],peak['side']
    check((peak['chart'],side,peak['strain'])==('shoulder',-1,.006152309251961542),'Different true tensile peak')
    s=Sample(shell,'shoulder',side,np.array([q]),np.array([u]))
    a,b,_,_=forms(s.field.jets(x))
    e=np.asarray(s.components([(v-w)/2 for v,w in zip(a,s.a)]))
    k=np.asarray(s.components([v-w for v,w in zip(b,s.b)]))
    e00,e01,e11=(e+s.offset*k).reshape(3)
    vals,V=np.linalg.eigh([[e00,e01],[e01,e11]])
    check(np.isclose(vals[1],peak['strain'],rtol=2e-8,atol=2e-11),'Archived inner tensile eigenvalue did not replay')
    pads=t['hand']['fingers']
    distance=[abs(np.angle(np.exp(1j*(pad['peak_material']['u']-u)))) for pad in pads]
    near=int(np.argmin(distance));area=pads[near]['active_area_mm2']
    point=dict(label='inner_tensile_principal_curvature',area_mm2=area,
               pressure_peak_material=dict(chart='shoulder',side=side,q=q,u=u))
    ref=s.field.grid.y0
    gq=side*ref[1,0,0];gu=ref[2,0,0]
    aq,au,bb=float(gq@gq),float(gu@gu),float(gq@gu)
    disk=np.sqrt(area/np.pi)
    # Keep the established 2.5-equivalent-disk convention within this shoulder chart.
    joint_distance=(L-abs(q))*np.sqrt(aq-bb*bb/au)
    width=min(2.5*disk,.95*joint_distance)
    check(width>0 and area==t['final']['finger_area_mm2'][near],'Different measured support width')
    site=Footprints.from_pressure(shell,[point],(width/disk,)).patches[0]
    dq=float(s.t11.item()*V[0,1]);du=float(s.t21.item()*V[0,1]+s.t22.item()*V[1,1])
    n=np.array([side*np.sqrt(aq)*dq+bb/np.sqrt(aq)*du,np.sqrt(au-bb*bb/aq)*du])
    check(abs(float(n@n)-1)<1e-8,'Different unit principal direction on the reference shoulder')
    nx,ny=n/np.linalg.norm(n)
    site['principal_quadratic_coefficients']=[float(nx*nx),float(2*nx*ny),float(ny*ny)]
    window=PrincipalWindow([site]);jets=window.scalar_jets('shoulder',np.array([q]),np.array([u]),side)
    check(window.size==3 and jets.shape==(6,1,1) and np.max(abs(jets[:3]))<1.e-9 and np.linalg.norm(jets[3:])>0,
          'Missing curvature at the tensile extremum')
    return window,dict(peak=peak,eigenvalues=vals.tolist(),unit_material_direction=n.tolist(),pad_index=near,
        active_area_mm2=area,distance_to_shoulder_joint_mm=joint_distance,window=site,jets_at_peak=jets.ravel().tolist())


def correct(folder,ctrl,high,start,seed,origin,contract,guard,make):
    from contact_H080_fixed_free50_phase_K36_equilibrium_4f20805d import stationary_field
    s=inspect.getsource(stationary_field)
    finish="    if terminal['stage']!='accepted source, independent rules and peaks':"
    original="N==1863 and n==1857 and nf==0 and ctrl.p.end=='free' and ctrl.shell.M==8 and ctrl.shell.K==36 and ctrl.shell.h==.8"
    check(s.count(finish)==1 and s.count(original)==1,'Changed original held-source corrector')
    s=s.split(finish)[0].replace(original,"N==1830 and n==1824 and nf==0 and ctrl.p.end=='free' and ctrl.shell.M==12 and ctrl.shell.K==24 and ctrl.shell.h==.4")+'    return terminal\n'
    env=dict(stationary_field.__globals__)
    exec(compile(s,str(HERE)+'::correct','exec'),env)
    return env['stationary_field'](folder,ctrl,high,start,seed,origin,contract,guard,make,None)


def measure(a,p,source,ctrl,co,sp,guard):
    from amplitude_radial_equilibrium_4f20805d import RadialRule
    from contact_footprint_shell_embedding_4f20805d import augmented_contact
    from contact_footprint_source_work_4f20805d import shell_terms,contact_terms
    from contact_H040_M16_pressure_footprint_correct_4f20805d import saved,frame
    from contact_H040_strain_peak_material_windows_4f20805d import compare
    from contact_material_phase_on_pressure_footprints_4f20805d import PhasePressureStream
    from contact_parent_stream_rule_4f20805d import StreamedShell
    from contact_source_predict_correct_4f20805d import ShellRule
    from contact_F15_held_face_peaks_4f20805d import read_level,envelope
    from contact_source_fixed_tile_cache_4f20805d import attach
    from contact_H080_fixed_free50_half_radius_at_measured_membrane_peak_4f20805d import observed_shell
    from contact_H040_soft_free270_three_measured_peaks_next_displacement_space_4f20805d import restore
    FunctionType(restore.__code__,dict(restore.__globals__,HERE=HERE))(a,p)
    x,d,t,ptr,g,row,_,_=source
    bulk,A0,W0,H0=ctrl.shell,ctrl.A,ctrl.W,ctrl.shell._reference
    check(co==ptr['model_contract'] and ctrl.operator_identity==t['operator'] and
          (bulk.size,bulk.K,bulk.M,bulk.h,W0.shape,A0.shape)==(1827,24,12,.4,(1827,1821),(6,1827)) and
          [raw(v) for v in (A0,W0,H0)]==[co[k] for k in ('A','W','H0')] and not ctrl.soft and
          ctrl.p.end=='free' and ctrl.p.penalty==256. and ctrl.theta==np.deg2rad(75.),
          'Different parent controls or fixed-gap free-yaw hand')
    f=t['final'];parts={k:f[k] for k in PARTS}
    close=lambda lhs,rhs:np.allclose(lhs,rhs,rtol=2e-7,atol=2e-8)
    old=ShellRule(None,'g5t512');old.bind_signed(x,1000*f['shell_J'],g['shell_gradient'],parts)
    pre=ctrl.read(old,x,d)
    check(old.traversals==0 and ctrl.allowed(pre[2]) and close(pre[1],g['projected_total']) and
          close(pre[2]['finger_N'],f['finger_N']),'Old force or stationary residual changed')
    foot,site=curvature_window(bulk,x,t,p['inner_tensile_maximum'])
    # Replay the already measured C/S rows and independently calculate the added three ring columns.
    code=inspect.getsource(observed_shell)
    check('rebuilt.shape==(2,1872)' in code and 'signed.shape==(2,1869)' in code,'Changed equator check')
    env=dict(observed_shell.__globals__)
    exec(compile(code.replace('1872','1830').replace('1869','1827'),str(HERE)+'::ring_rows','exec'),env)
    shell=env['observed_shell'](a,bulk,foot,x,t);cp=augmented_contact(ctrl.cp,shell,foot)
    owner=dict(operator=t['operator'],endpoint=t['endpoint_sha256'],x=raw(x),d=raw(d),rule='g5t512',
               site=site['window'],old_matrices=[raw(A0),raw(W0),raw(H0)],plan=a.plan_sha256)
    def work():
        v=np.cos(.713*(1+np.arange(3)));v/=np.linalg.norm(v)
        force,gram,local,test=shell_terms(bulk,x,foot,RadialRule(sp.geometry,5,512,32),512,v)
        fd=test['central_shell_action_Nmm'];ex=test['source_action_Nmm']
        check(abs(ex-fd[-1])<=5*abs(fd[0]-fd[-1])+1e-6*max(1.,abs(ex)),'Different measured virtual work')
        return dict(g=force,gram=gram,source_map=local),test
    v,work_check=saved(a.out/'new_material_work',owner,work)
    mat,native=saved(a.out/'new_natural_frame',owner,lambda:frame(shell,bulk,foot,A0,W0,H0,v['source_map'],guard))
    H=np.block([[H0,mat['cross']],[mat['cross'].T,mat['small']]])
    W=np.block([[W0,mat['top']],[np.zeros((3,1821)),mat['local']]])
    A=np.column_stack((A0,np.zeros((6,3))))
    check(W.shape==(1830,1824) and H.shape==(1830,1830) and np.array_equal(W[:1827,:1821],W0) and
          np.array_equal(H[:1827,:1827],H0) and np.max(abs((A/np.linalg.norm(A,axis=1)[:,None])@W))<1e-7,
          'Original material frame changed')
    shell._reference=H
    def whitening(rows):
        check(rows.shape==A.shape and max(np.linalg.norm(rows-A,axis=1)/np.linalg.norm(A,axis=1))<2e-10,
              'Different six upper-polar controls')
        return W
    shell.whitener=whitening
    try:ex=type(ctrl.ex)(shell,None,ctrl.p)
    finally:del shell.whitener
    ex.W=ex.Wrel=W;ex.constraint_rows=A;ex.contact=cp
    contract=dict(parent=owner,A=raw(A),W=raw(W),H0=raw(H),source='g5t512')
    ident=sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest()
    c=type(ctrl)(shell,ex,cp,W,ctrl.p,ctrl.theta,ident)
    z=np.r_[x,np.zeros(3)]
    added_g,ct=contact_terms(ctrl.cp,x,ctrl.theta,d,ctrl.p,foot)
    _,gc,gd,_,st=cp.value(z,ctrl.theta,d,ctrl.p.penalty)
    check(close(gc[:1827],g['contact_gradient']) and close(gc[1827:],added_g) and close(gd,g['contact_travel_gradient'])
          and not g['fixed_gap_travel'].any() and [v['active_nodes'] for v in st['fingers']]==
          [v['active_nodes'] for v in t['hand']['fingers']],'Different fixed-gap contact work or active nodes')
    class Source(PhasePressureStream):
        def __init__(self,order,nt,cap):
            StreamedShell.__init__(self,bulk,sp,None,'source',nt,None,cap,order,a.grid_dir/'peak_source',0.,a.tile_rings,guard)
            self.foot=foot;self.size=1830;self.calibrated=set()
            def record(row):
                with (a.out/'peak_tangent.jsonl').open('a',encoding='utf8') as log:log.write(json.dumps(row)+'\n')
            self.record=record
    def make(order,nt,cap,share):return ShellRule(Source(order,nt,cap),'g%dt%d'%(order,nt))
    for name in ('peak_source','cache_peak_source'):(a.grid_dir/name).mkdir(parents=True,exist_ok=True)
    high=make(5,512,32,1.);dst=a.out/'out75_inner_face_adjacent_material.json'
    report=dict(parent=owner,physical_dimensions=[1827,1830],allowed_dimensions=[1821,1824],actual_site=site,
        material_virtual_work=work_check,contact_virtual_work=ct,natural_frame=native,original=f,
        old_faces={'48':t['face'],'96':dict(grid=[96,512],envelope=row['new_envelope'],coordinates=row['principal_coordinates'])})
    try:
        stats=attach(high.stream,a.grid_dir/'cache_peak_source',a.kernel_cache_mib,dict(plan=a.plan_sha256,operator=ident),guard)
        high.bind_signed(z,1000*f['shell_J'],np.r_[g['shell_gradient'],v['g']],parts)
        start=c.read(high,z,d)
        check(high.traversals==0 and close(start[1][:1821],pre[1]) and
              close(start[2]['total_potential_J'],f['total_potential_J']),'Different embedded stationary field')
        report.update(stage='measured added work',embedded=start[2],added_projected_work=start[1][1821:].tolist())
        save(dst,report)
        end=correct(a.out/'peak_field',c,high,start,(z,d),t['origin'],contract,guard,make)
        report.update(stage=end['stage'],current=end['final'],endpoint=end['endpoint_sha256'])
        if end['stage']=='real source field':
            with np.load(a.out/'peak_field'/end['endpoint'],allow_pickle=False) as state:
                xx,dd=state['x'].copy(),state['d'].copy()
            check(raw(xx)==end['final']['x_sha256'] and raw(dd)==end['final']['d_sha256'],'Different terminal displacements')
            fields=[('loaded',15,{'fingers':end['hand']['fingers']},xx,dd)]
            out={}
            for nr in (48,96):
                guard();r=read_level(shell,fields,nr,512)[0]
                out[str(nr)]=dict(grid=[nr,512],envelope=envelope(r),coordinates=r['extrema'],von_mises_coordinates=r['von_mises_MPa'])
            new=out['96'];before=report['old_faces']['96']
            changes={k:compare(before['coordinates'][k]['strain'],now['strain']) for k,now in new['coordinates'].items()}
            grid={k:compare(out['48']['coordinates'][k]['strain'],now['strain']) for k,now in new['coordinates'].items()}
            measures={k:compare(f[k],end['final'][k],near_zero=k.endswith('_Nm')) for k in
                      ('membrane_J','bending_J','shell_J','contact_J','finger_J','total_potential_J','amplitude_ratio',
                       'upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm')}
            measures['finger_N']=[compare(i,j) for i,j in zip(f['finger_N'],end['final']['finger_N'],strict=True)]
            report.update(stage='measured adjacent 75-degree field',faces=out,signed_face_space_changes=changes,
                         signed_face_grid_changes=grid,response_changes=measures,inner_tensile_comparison=changes['interior_max'])
        save(dst,report)
    finally:
        if 'stats' in locals():save(a.out/'fixed_source_cache.json',stats)
        high.stream.close()
    return report


def run(a):
    check(digest(a.plan)==a.plan_sha256,'Different inner-face refinement plan');p=json.loads(a.plan.read_bytes())
    for key,h in p['implementations'].items():check(digest(BASE/key)==h,'Changed '+key)
    a.out.mkdir(exist_ok=True,parents=True);a.grid_dir.mkdir(exist_ok=True,parents=True)
    work=a.grid_dir/'registered_1827_frame';work.mkdir(exist_ok=True,parents=True)
    state=parent(a,p,work)
    x,d,t,ptr,g,row,cfg,frame=state
    from contact_H020_fixed90_last_G5_secants_4f20805d import native
    from contact_K24_retained_geometry_phase_columns_4f20805d import install_material_columns
    import contact_H040_from_actual_G3_to_enriched_G5_4f20805d as base
    labels,arrays=native(cfg['capture'],a.grid_dir/'capture',a.grid_dir,frame)
    child=copy(a);child.out=work;child.plan=BASE/p['physical_plan'][0];child.plan_sha256=p['physical_plan'][1];child.resume=None
    def captured(old,fine,geom,progress):
        install_material_columns(old,fine,geom,labels,arrays);return dict(appended_order=labels[15:])
    s=inspect.getsource(base.run);cut='        budget=min(a.kernel_cache_mib'
    check(s.count(cut)==1,'Changed parent construction of the six controls before source evaluation')
    s=s.split(cut)[0]+'        return measured(ctrl,contract,SimpleNamespace(geometry=geom),guard)\n'
    env=dict(base.run.__globals__,build=captured,measured=lambda ctrl,co,sp,guard:measure(a,p,state,ctrl,co,sp,guard))
    exec(compile(s,str(HERE)+'::registered_M12','exec'),env)
    result=env['run'](child)
    return 0 if result['stage']=='measured adjacent 75-degree field' else 2


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ('plan','out','grid-dir','cache'):ap.add_argument('--'+k,type=Path,required=True)
    ap.add_argument('--plan-sha256',required=True);ap.add_argument('--resume',type=Path);ap.add_argument('--resume-sha256')
    ap.add_argument('--kernel-cache-mib',type=float,default=10000.);ap.add_argument('--tile-rings',type=int,default=4)
    ap.add_argument('--minutes',type=float,default=268.);a=ap.parse_args()
    try:raise SystemExit(run(a))
    except Exception as exc:
        a.out.mkdir(exist_ok=True,parents=True)
        save(a.out/'failure_inner_tensile_75.json',dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-5000:]))
        raise
