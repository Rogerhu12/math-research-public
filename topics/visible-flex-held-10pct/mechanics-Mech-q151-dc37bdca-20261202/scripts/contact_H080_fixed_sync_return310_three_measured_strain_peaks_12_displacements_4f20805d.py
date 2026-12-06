"""Read the accepted seven-row 310-degree field and add independent displacement windows at its measured peaks."""
import argparse
from copy import copy
import hashlib
import inspect
from io import BytesIO
import json
from pathlib import Path
import traceback
from types import FunctionType
from unittest.mock import patch
from zipfile import ZipFile

import numpy as np

import contact_H080_return310_seven_row_archive_size_and_terminal_spectrum_4f20805d as parent
import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as transport
from contact_F15_30deg_fine_4f20805d import BASE,check,digest,raw,save

HERE=Path(__file__).resolve()
PARTS=('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')


def parent_data(a,p):
    rec=p['archive']
    path=a.grid_dir/'accepted_return310.zip'
    if not path.is_file() or path.stat().st_size!=rec['archive_bytes'] or digest(path)!=rec['archive_sha256']:
        transport.archive_download(rec,path)
    check(path.stat().st_size==rec['archive_bytes'] and digest(path)==rec['archive_sha256'],'Different parent archive')
    name,signature=p['accepted']
    check(digest(BASE/name)==signature,'Different accepted terminal registration')
    registered=json.loads((BASE/name).read_bytes())
    check(registered['archive']['archive_sha256']==rec['archive_sha256'] and
          registered['study']==dict(h_mm=.8,fixture='fixed/synchronous',control_deg=310,direction='decreasing',
                                    coordinates=3591,allowed=3584),'Different 310-degree field')
    with ZipFile(path) as pack:
        check(len(pack.namelist())==len(set(pack.namelist())),'Duplicate original member')
        def read(name):
            body=pack.read(name)
            check(hashlib.sha256(body).hexdigest()==p['members'][name],'Different original member '+name)
            return body
        term=json.loads(read('field/terminal.json'))
        pointer=json.loads(read('field/progress.json'))
        replay=json.loads(read('field/control_rows/control_replay.json'))
        with np.load(BytesIO(read('field/control_rows/actual_seven_rows.npz')),allow_pickle=False) as z:
            A=z['rows'].copy()
        with np.load(BytesIO(read('field/'+pointer['file'])),allow_pickle=False) as z:
            x,d=z['x'].copy(),z['d'].copy()
            metadata=json.loads(z['metadata'].item())
        check(pointer['rule']==metadata['rule']=='g5t2048' and metadata['observed']==term['final']==pointer['observed']
              and all(pointer[k]==metadata[k] for k in ('origin','model_contract','x_sha256','d_sha256'))
              and pointer['origin']==term['origin'] and pointer['x_sha256']==raw(x) and pointer['d_sha256']==raw(d) and term['operator']==registered['original_operator']
              and term['endpoint']==pointer['file'] and term['endpoint_sha256']==pointer['state_sha256']==p['members']['field/'+pointer['file']]
              and raw(x)==registered['field']==term['final']['x_sha256'] and raw(d)==registered['fingers']==term['final']['d_sha256']
              and x.shape==(3591,) and np.array_equal(d,np.zeros(2)) and term['face']['grid']==[96,512]
              and term['face']['envelope']==registered['common_faces'] and term['origin']['index']==82
              and term['origin']['theta_deg']==310 and term['origin']['direction']=='decreasing'
              and replay['operator_mapping']['2048']==[term['operator'],registered['realized_operator']]
              and raw(A)==replay['actual_model']['physical_parent']['A'] and A.shape==(7,3591),
              'Different original material field, seven rows or measured surface')
        forces={}
        for key,ref in term['gradient_arrays'].items():
            name='field/'+ref['path']
            check(ref['npz_sha256']==p['members'][name],'Different force member identity')
            with np.load(BytesIO(read(name)),allow_pickle=False) as z:
                values=z['values'].copy()
            check(tuple(ref['shape'])==values.shape and raw(values)==ref['raw_sha256'],'Different original forces')
            forces[key]=values
    return registered,term,replay,A,x,d,forces


def peak_windows(bulk,old,face,from_pressure):
    from contact_H040_strain_peak_material_windows_4f20805d import PeakWindows
    keys=('middle_max','exterior_min','interior_max')
    middle,outer,inner=(face['coordinates'][k] for k in keys)
    check(all(v['chart']=='shoulder' and v['side']==-1 for v in (middle,outer,inner)) and
          all(abs(v['strain'])==face['envelope'][k] for v,k in zip((middle,outer,inner),
              ('middle_max_abs_strain','exterior_max_abs_strain','interior_max_abs_strain'))) and
          len(old.patches)==2,'Different original synchronous shoulder extrema')
    # Use the nearer of the two actually measured face-peak azimuths for each pad.
    # The membrane-peak q is sampled on both pad meridians. All four coefficients are independent.
    inputs=[]
    assigned=[]
    for pad in old.patches:
        closest=min((outer,inner),key=lambda v:abs(np.angle(np.exp(1j*(v['u_rad']-pad['u0'])))))
        assigned.append(closest)
        radius=pad['radius_mm']/pad['radius_to_equivalent_active_disk']
        for label,q,u in (('surface',closest['q'],closest['u_rad']),('membrane',middle['q'],pad['u0'])):
            inputs.append(dict(label=pad['label']+'_'+label,area_mm2=np.pi*radius**2,
                               pressure_peak_material=dict(chart='shoulder',side=-1,q=q,u=u)))
    check(outer in assigned and inner in assigned,'Different actual pressure locations')
    added=from_pressure(PeakWindows,bulk,inputs,(2.5,))
    coverage={}
    for key,v in zip(keys,(middle,outer,inner)):
        jets=added.scalar_jets(v['chart'],np.array([v['q']]),np.array([v['u_rad']]),v['side'])
        check(np.any(jets[0]),'An original peak is outside all added shapes')
        coverage[key]=dict(position=v,shape_values=jets[0,0].tolist())
    return added,coverage


def current_solver(method):
    source=inspect.getsource(method)
    end="    if terminal['stage']!='accepted source, independent rules and peaks':"
    check(source.count(end)==1,'Different original stationary solve')
    source=source.split(end)[0]+'    return terminal\n'
    for old,new in (("(3591,3584,0,.8,24,24,'sync')","(3603,3596,0,.8,24,24,'sync')"),
                    ("ctrl.A.shape==(7,3591)","ctrl.A.shape==(7,3603)"),
                    ("start[1].shape==(3584,)","start[1].shape==(3596,)"),
                    ("source_axes==[(3,2048,16),(5,4096,32)]","source_axes==[]")):
        check(source.count(old)==1,'Changed 2048 field-solver contract')
        source=source.replace(old,new)
    scope=dict(method.__globals__)
    exec(compile(source,inspect.getsourcefile(method)+'::additional_pressure_windows','exec'),scope)
    return scope['stationary_field']


def measure(a,p,archive,ctrl,old,make_rule,guard,contract,from_pressure,solve):
    from amplitude_radial_equilibrium_4f20805d import RadialRule
    from contact_H040_strain_peak_material_windows_4f20805d import JoinedWindows,compare
    from contact_footprint_shell_embedding_4f20805d import augmented_shell,augmented_contact
    from contact_footprint_source_work_4f20805d import shell_terms,contact_terms
    from contact_H040_M16_pressure_footprint_correct_4f20805d import saved
    from contact_H080_sync_return310_M24_pressure36_4f20805d import frame
    from contact_material_phase_on_pressure_footprints_4f20805d import PhasePressureStream
    from contact_parent_stream_rule_4f20805d import StreamedShell
    from contact_source_predict_correct_4f20805d import ShellRule
    from contact_source_fixed_tile_cache_4f20805d import attach
    from contact_F15_held_face_peaks_4f20805d import read_level,envelope
    registered,t,replay,Aold,x,d,arrays=archive
    model=replay['actual_model']
    oldH=ctrl.shell._reference
    oldW=ctrl.W
    changes=parent.typed.differences(contract,model['physical_parent'],'contract')
    close=lambda v,w:np.allclose(v,w,rtol=2e-7,atol=2e-8)
    check(all(k['field']=='contract.A' for k in changes) and raw(oldH)==model['physical_parent']['H0']
          and raw(oldW)==model['physical_parent']['W'] and oldW.shape==(3591,3584)
          and max(np.linalg.norm(ctrl.A-Aold,axis=1)/np.linalg.norm(Aold,axis=1))<2e-10
          and np.max(abs((Aold/np.linalg.norm(Aold,axis=1)[:,None])@oldW))<1e-7
          and (ctrl.soft,ctrl.p.h,ctrl.p.end,ctrl.p.gap,ctrl.p.contact_radial,ctrl.p.contact_angular,ctrl.p.penalty)==
              (False,.8,'sync','fixed',96,3072,256.) and ctrl.theta==np.deg2rad(310)
          and old.name=='g5t512' and old.stream.old.size==3555 and old.stream.foot.size==36
          and model['physical_parent']['patches']==old.stream.foot.patches,'Different original pressure chart or source')
    experiment=copy(ctrl.ex)
    experiment.constraint_rows=Aold
    baseline=type(ctrl)(ctrl.shell,experiment,ctrl.cp,oldW,ctrl.p,ctrl.theta,parent.model_id(model))
    check(baseline.operator_identity==registered['realized_operator'],'Different retained seven-row operator')
    f=registered['realized_source']
    parts={k:f[k] for k in PARTS}
    rule=make_rule(5,2048,32,0.)
    primary_rule=rule.stream.rule.copy()
    primary_angular=raw(rule.stream.u)
    try:
        rule.bind_signed(x,1000*f['shell_J'],arrays['shell_gradient'],parts)
        before=rule.traversals
        measured=baseline.read(rule,x,d)
        check(rule.traversals==before and baseline.allowed(measured[2]) and close(measured[1],arrays['projected_total'])
              and all(close(measured[2][k],f[k]) for k in ('finger_N','upper_drive_torque_Nm','lower_drive_torque_Nm',
                  'drive_torque_Nm','total_potential_J','amplitude_ratio')),'Different signed terminal field or physical reaction')
    finally:
        rule.stream.close()
    bulk,foot=old.stream.old,old.stream.foot
    added,hits=peak_windows(bulk,foot,t['face'],from_pressure)
    windows=JoinedWindows(foot,added)
    sh=augmented_shell(bulk,windows)
    bare=type(ctrl.cp)(bulk,96,3072,10.)
    cp=augmented_contact(bare,sh,windows)
    origin=t['origin']
    source=dict(accepted_field=t['endpoint_sha256'],x=raw(x),d=raw(d),previous_operator=baseline.operator_identity,
                previous_H0=raw(oldH),previous_W=raw(oldW),previous_A=raw(Aold),original_windows=foot.patches,
                added_windows=added.patches,source='g5t2048',material_rule=primary_rule,
                angular=primary_angular,plan=a.plan_sha256)
    def work():
        v=np.cos(.713*(1+np.arange(12)));v/=np.linalg.norm(v)
        radial=RadialRule(old.stream.sp.geometry,5,2048,32)
        g,G,V,info=shell_terms(ctrl.shell,x,added,radial,2048,v)
        fd=info['central_shell_action_Nmm'];actual=info['source_action_Nmm']
        check(abs(actual-fd[-1])<=5*abs(fd[0]-fd[-1])+1e-6*max(1.,abs(actual)),'Different new shell virtual work')
        return dict(g=g,gram=G,source_map=V),info
    values,works=saved(a.out/'new_material_work',source,work)
    blocks,native=saved(a.out/'new_natural_frame',source,lambda:frame(sh,ctrl.shell,added,Aold,oldW,oldH,
                                        values['source_map'],guard))
    H=np.block([[oldH,blocks['cross']],[blocks['cross'].T,blocks['small']]])
    W=np.block([[oldW,blocks['top']],[np.zeros((12,3584)),blocks['local']]])
    A=np.column_stack((Aold,np.zeros((7,12))))
    check(W.shape==(3603,3596) and np.array_equal(H[:3591,:3591],oldH) and np.array_equal(W[:3591,:3584],oldW)
          and np.max(abs((A/np.linalg.norm(A,axis=1)[:,None])@W))<1e-7,'Changed retained physical coordinates')
    sh._reference=H
    def whiten(rows):
        ref=A if len(rows)==7 else A[:6]
        check(rows.shape==ref.shape and max(np.linalg.norm(rows-ref,axis=1)/np.linalg.norm(ref,axis=1))<2e-10,
              'Different six pose rows or lower synchronous yaw')
        return W if len(rows)==7 else None
    sh.whitener=whiten
    try:ex=type(ctrl.ex)(sh,None,ctrl.p)
    finally:del sh.whitener
    ex.W=W;ex.Wrel=None;ex.constraint_rows=A
    new_contract=dict(parent=source,A=raw(A),W=raw(W),H0=raw(H),source='g5t2048')
    fresh=type(ctrl)(sh,ex,cp,W,ctrl.p,ctrl.theta,parent.model_id(new_contract))
    fresh.refine_contact_switch=True
    z=np.r_[x,np.zeros(12)]
    added_contact,contact_work=contact_terms(ctrl.cp,x,ctrl.theta,d,ctrl.p,added)
    _,gc,gd,_,_=cp.value(z,ctrl.theta,d,ctrl.p.penalty)
    check(close(gc[:3591],arrays['contact_gradient']) and close(gc[3591:],added_contact)
          and close(gd,arrays['contact_travel_gradient']),'Changed original or additional contact forces')
    class Source(PhasePressureStream):
        def __init__(self,order,nt,cap):
            check(len(bulk.basis.extra)==27 and bulk.size==3555 and windows.size==48,'Different original Fourier shape')
            StreamedShell.__init__(self,bulk,old.stream.sp,None,'source',nt,None,cap,order,
                                  a.grid_dir/'new_source',0.,a.tile_rings,guard)
            self.foot=windows;self.size=bulk.size+windows.size;self.calibrated=set()
            def record(row):
                with (a.out/'peak_tangent.jsonl').open('a',encoding='utf8') as out:
                    out.write(json.dumps(row)+'\n')
            self.record=record
    for key in ('new_source','peak_cache'):
        (a.grid_dir/key).mkdir(parents=True,exist_ok=True)
    def make(order,nt,cap,share):
        return ShellRule(Source(order,nt,cap),'g%dt%d'%(order,nt))
    high=make(5,2048,32,1.)
    report=dict(source=source,old_field=t['endpoint'],original_source=f,old_face=t['face'],peak_coverage=hits,
                new_material_work=works,contact_work=contact_work,native_frame=native,
                operator=fresh.operator_identity,allowed_dimensions=[3584,3596],physical_dimensions=[3591,3603])
    output=a.out/'measured_return310_displacement_space_comparison.json'
    try:
        stats=attach(high.stream,a.grid_dir/'peak_cache',a.kernel_cache_mib,
                     dict(registration=a.plan_sha256,operator=fresh.operator_identity),guard)
        high.bind_signed(z,1000*f['shell_J'],np.r_[arrays['shell_gradient'],values['g']],parts)
        start=fresh.read(high,z,d)
        check(high.traversals==0 and close(start[1][:3584],measured[1]) and
              close(start[2]['total_potential_J'],f['total_potential_J']),'Embedding changed original field or balance')
        report.update(stage='appended works measured',initial=start[2],new_projected_work=start[1][3584:].tolist())
        save(output,report)
        end=solve(a.out/'peak_field',fresh,high,start,(z,d),origin,new_contract,guard,make,t['face'],[])
        report.update(stage=end['stage'],current=end['final'],endpoint=end['endpoint_sha256'])
        if end['stage']=='real source field':
            with np.load(a.out/'peak_field'/end['endpoint'],allow_pickle=False) as stored:
                xx,dd=stored['x'].copy(),stored['d'].copy()
            check(raw(xx)==end['final']['x_sha256'] and raw(dd)==end['final']['d_sha256'],'Changed accepted field')
            moved=not np.array_equal(xx,z)
            if moved:
                level=read_level(sh,[('loaded',origin['index'],{'fingers':end['hand']['fingers']},xx,dd)],*t['face']['grid'])[0]
                faces=dict(grid=t['face']['grid'],envelope=envelope(level),coordinates=level['extrema'])
            else:
                faces={k:t['face'][k] for k in ('grid','envelope','coordinates')}
            delta={k:compare(t['face']['envelope'][k],faces['envelope'][k]) for k in
                   ('middle_max_abs_strain','exterior_max_abs_strain','interior_max_abs_strain')}
            for k in ('membrane_J','bending_J','shell_J','contact_J','finger_J','total_potential_J','amplitude_ratio',
                      'upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm'):
                delta[k]=compare(f[k],end['final'][k],near_zero=k.endswith('_Nm'))
            for k in ('finger_N','finger_travel_mm'):
                delta[k]=[compare(v,w) for v,w in zip(f[k],end['final'][k],strict=True)]
            report.update(stage='adjacent displacement space measured',current_face=faces,
                          comparison=delta,material_field_moved=moved,
                          source_and_face_scope='Same G5/2048 material rule and same 96-by-512 face sampling on both spaces.')
        save(output,report)
    finally:
        if 'stats' in locals():save(a.out/'fixed_source_cache.json',stats)
        high.stream.close()
    return report


def run(a):
    import contact_H040_soft_free270_three_measured_peaks_next_displacement_space_4f20805d as restart
    import contact_material_footprint_ritz_4f20805d as material
    check(digest(a.plan)==a.plan_sha256,'Different next displacement registration')
    p=json.loads(a.plan.read_bytes())
    check(all(digest(BASE/name)==h for name,h in p['operators'].items()),'Changed retained 310-degree operator')
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    archive=parent_data(a,p)
    FunctionType(restart.restore.__code__,dict(restart.restore.__globals__,HERE=HERE),
                 restart.restore.__name__,restart.restore.__defaults__,restart.restore.__closure__)(a,p)
    from_pressure=material.Footprints.from_pressure.__func__
    solve=current_solver(parent.terminal.correction.stationary_field)
    args=argparse.Namespace(**vars(a))
    for key,(path,sha) in p['original_requests'].items():
        check(digest(BASE/path)==sha,'Different parent reconstruction registration '+key)
        setattr(args,key,BASE/path)
        setattr(args,key+'_sha256',sha)
    args.out=a.grid_dir/'parent_replay';args.grid_dir=a.grid_dir/'parent_inputs'
    args.out.mkdir(parents=True,exist_ok=True);args.grid_dir.mkdir(parents=True,exist_ok=True)
    args.kernel_cache_mib=0.
    class Finished(Exception):
        pass
    result={}
    def at_original(a0,ctrl,old,make,guard,frame_t,frame_p,x512,d512,fields512,x,d,fields,t,ptr,
                    g2048,obs2048,origin,old_axes,contract,report,path,folder):
        check(old_axes==[(3,512,16),(5,256,32)] and origin==frame_t['origin'] and
              frame_p['model_contract']==archive[2]['old_contract'],'Different source-frame reconstruction')
        result.update(measure(a,p,archive,ctrl,old,make,guard,contract,from_pressure,solve))
        raise Finished()
    with patch.object(parent,'finish',at_original):
        try:parent.run(args)
        except Finished:pass
    check(result.get('stage') in ('adjacent displacement space measured','source residual unresolved'),
          'Did not reach the original seven-row held operator')
    return 0 if result['stage']=='adjacent displacement space measured' else 2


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
        save(a.out/'failure_return310_peak_field.json',dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-5000:]))
        raise
