"""Refine the shared outer/inner shoulder extremum of the 0.8 mm synchronous return at 310 degrees."""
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

import contact_H080_fixed_sync_return310_three_measured_strain_peaks_12_displacements_4f20805d as retained
from contact_F15_30deg_fine_4f20805d import BASE,check,digest,raw,save

HERE=Path(__file__).resolve()
parent=retained.parent
PARTS=retained.PARTS


def load_field(a,p,folder):
    registration=p['archive']
    archive=a.grid_dir/'actual_3596.zip'
    if not archive.is_file() or archive.stat().st_size!=registration['archive_bytes'] or digest(archive)!=registration['archive_sha256']:
        retained.transport.archive_download(registration,archive)
    check(archive.stat().st_size==registration['archive_bytes'] and digest(archive)==registration['archive_sha256'],
          'Different complete 3596-coordinate field archive')
    name,sha=p['accepted']
    check(digest(BASE/name)==sha,'Different original adjacent-space receipt')
    proof=json.loads((BASE/name).read_bytes())
    check(proof['physical_archive']==registration and proof['allowed_dimensions']==[3584,3596]
          and proof['fixture']==[.8,'fixed','synchronous'] and proof['theta_deg']==310
          and proof['direction']=='decreasing','Different local material study')
    with ZipFile(archive) as z:
        check(len(z.namelist())==len(set(z.namelist())),'Duplicate original archive member')
        def read(member):
            rec=p['members'][member]
            body=z.read(member)
            check(len(body)==rec['bytes'] and hashlib.sha256(body).hexdigest()==rec['sha256'],'Changed original member '+member)
            return body
        for member in p['members']:
            if member.split('/',1)[0] in ('new_material_work','new_natural_frame'):
                dst=folder/member
                dst.parent.mkdir(parents=True,exist_ok=True)
                dst.write_bytes(read(member))
        t=json.loads(read('peak_field/terminal.json'))
        ptr=json.loads(read('peak_field/progress.json'))
        result=json.loads(read('measured_return310_displacement_space_comparison.json'))
        end=proof['current_endpoint']
        check(t['stage']=='real source field' and t['endpoint']==ptr['file'] and
              t['endpoint_sha256']==ptr['state_sha256']==end['sha256']==p['members'][end['member']]['sha256'] and
              end['member']=='peak_field/'+t['endpoint'] and ptr['rule']=='g5t2048' and
              t['origin']==ptr['origin'] and t['origin']['index']==82 and t['origin']['theta_deg']==310 and
              t['final']==ptr['observed']==result['current']==proof['current'] and
              t['operator']==result['operator']==end['operator'] and result['stage']=='adjacent displacement space measured',
              'Different material field or original held-control endpoint')
        with np.load(BytesIO(read(end['member'])),allow_pickle=False) as zz:
            x,d=zz['x'].copy(),zz['d'].copy()
            meta=json.loads(zz['metadata'].item())
        check(meta['rule']==ptr['rule'] and meta['observed']==ptr['observed']
              and all(meta[k]==ptr[k] for k in ('origin','model_contract','x_sha256','d_sha256'))
              and x.shape==(3603,) and np.array_equal(d,np.zeros(2)) and
              raw(x)==end['x']==t['final']['x_sha256'] and raw(d)==end['d']==t['final']['d_sha256'],
              'Different own material state, fixture or source')
        arrays={}
        for key,reg in t['gradient_arrays'].items():
            member='peak_field/'+reg['path']
            with np.load(BytesIO(read(member)),allow_pickle=False) as zz:
                values=zz['values'].copy()
            check(p['members'][member]['sha256']==reg['npz_sha256'] and raw(values)==reg['raw_sha256']
                  and list(values.shape)==reg['shape'],'Different material/contact components')
            arrays[key]=values
        t['face']=result['current_face']
        check(t['face']==proof['current_face'] and t['face']['grid']==[96,512],'Different actual peak search')
    return t,ptr,x,d,arrays


def common_peak(bulk,foot,face):
    from contact_H040_strain_peak_material_windows_4f20805d import PeakWindows
    outer=face['coordinates']['exterior_min']
    inner=face['coordinates']['interior_max']
    check(all(outer[k]==inner[k] for k in ('chart','side','q','u_rad')) and outer['chart']=='shoulder'
          and outer['side']==-1 and abs(outer['strain'])==face['envelope']['exterior_max_abs_strain']
          and abs(inner['strain'])==face['envelope']['interior_max_abs_strain'],'Different common outer and inner hotspot')
    pad=min(foot.old.patches,key=lambda row:abs(np.angle(np.exp(1j*(outer['u_rad']-row['u0'])))))
    broad=[row for row in foot.added.patches if row['label']==pad['label']+'_surface']
    check(len(broad)==1,'Missing original controlling pad surface window')
    radius=pad['radius_mm']/pad['radius_to_equivalent_active_disk']
    peak=dict(chart=outer['chart'],side=outer['side'],q=outer['q'],u=outer['u_rad'])
    data=dict(label=pad['label']+'_narrow_surface',area_mm2=np.pi*radius**2,pressure_peak_material=peak)
    added=PeakWindows.from_pressure(bulk,[data],(1.25,))
    width=added.patches[0]['radius_mm']
    check(added.size==3 and np.isclose(2*width,broad[0]['radius_mm'],rtol=1e-12,atol=0),'Different physical support width')
    jets=added.scalar_jets(peak['chart'],np.array([peak['q']]),np.array([peak['u']]),peak['side'])
    check(np.any(jets[0]),'No local displacement at the actual peak')
    return added,dict(exterior=outer,interior=inner,wide_radius_mm=broad[0]['radius_mm'],narrow_radius_mm=width,
                      shape_values=jets[0,0].tolist())


def current_solver(method):
    source=inspect.getsource(method)
    end="    if terminal['stage']!='accepted source, independent rules and peaks':"
    check(source.count(end)==1,'Different original stationary solve')
    source=source.split(end)[0]+'    return terminal\n'
    for old,new in (("(3591,3584,0,.8,24,24,'sync')","(3606,3599,0,.8,24,24,'sync')"),
                    ("ctrl.A.shape==(7,3591)","ctrl.A.shape==(7,3606)"),
                    ("start[1].shape==(3584,)","start[1].shape==(3599,)"),
                    ("source_axes==[(3,2048,16),(5,4096,32)]","source_axes==[]")):
        check(source.count(old)==1,'Changed 2048 field-solver contract')
        source=source.replace(old,new)
    scope=dict(method.__globals__)
    exec(compile(source,inspect.getsourcefile(method)+'::additional_pressure_windows','exec'),scope)
    return scope['stationary_field']


def refine(a,ctrl,old,guard,contract,field,solve):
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
    t,ptr,x,d,arrays=field
    oldH,oldW,Aold=ctrl.shell._reference,ctrl.W,ctrl.A
    check(contract==ptr['model_contract'] and raw(oldH)==contract['H0'] and raw(oldW)==contract['W']
          and raw(Aold)==contract['A'] and oldW.shape==(3603,3596) and Aold.shape==(7,3603)
          and ctrl.operator_identity==t['operator'] and old.name==contract['source']=='g5t2048'
          and (ctrl.soft,ctrl.p.h,ctrl.p.end,ctrl.p.gap,ctrl.p.contact_radial,ctrl.p.contact_angular,ctrl.p.penalty)==
              (False,.8,'sync','fixed',96,3072,256.) and ctrl.theta==np.deg2rad(310),
          'Different restored 3596-coordinate held operator')
    bulk,foot=old.stream.old,old.stream.foot
    check(foot.old.size==36 and foot.added.size==12 and foot.old.patches==contract['parent']['original_windows']
          and foot.added.patches==contract['parent']['added_windows'],'Different retained material support')
    primary_rule=old.stream.rule.copy()
    primary_angular=raw(old.stream.u)
    check(primary_rule==contract['parent']['material_rule'] and primary_angular==contract['parent']['angular'],
          'Different actual 2048-point source')
    f=t['final']
    parts={k:f[k] for k in PARTS}
    old.bind_signed(x,1000*f['shell_J'],arrays['shell_gradient'],parts)
    before=old.traversals
    baseline=ctrl
    measured=baseline.read(old,x,d)
    close=lambda v,w:np.allclose(v,w,rtol=2e-7,atol=2e-8)
    check(old.traversals==before and ctrl.allowed(measured[2]) and close(measured[1],arrays['projected_total'])
          and all(close(measured[2][k],f[k]) for k in ('finger_N','upper_drive_torque_Nm','lower_drive_torque_Nm',
                  'drive_torque_Nm','total_potential_J','amplitude_ratio')),'Different signed current reactions')
    added,hits=common_peak(bulk,foot,t['face'])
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
        v=np.cos(.713*(1+np.arange(3)));v/=np.linalg.norm(v)
        radial=RadialRule(old.stream.sp.geometry,5,2048,32)
        g,G,V,info=shell_terms(ctrl.shell,x,added,radial,2048,v)
        fd=info['central_shell_action_Nmm'];actual=info['source_action_Nmm']
        check(abs(actual-fd[-1])<=5*abs(fd[0]-fd[-1])+1e-6*max(1.,abs(actual)),'Different new shell virtual work')
        return dict(g=g,gram=G,source_map=V),info
    values,works=saved(a.out/'new_material_work',source,work)
    blocks,native=saved(a.out/'new_natural_frame',source,lambda:frame(sh,ctrl.shell,added,Aold,oldW,oldH,
                                        values['source_map'],guard))
    H=np.block([[oldH,blocks['cross']],[blocks['cross'].T,blocks['small']]])
    W=np.block([[oldW,blocks['top']],[np.zeros((3,3596)),blocks['local']]])
    A=np.column_stack((Aold,np.zeros((7,3))))
    check(W.shape==(3606,3599) and np.array_equal(H[:3603,:3603],oldH) and np.array_equal(W[:3603,:3596],oldW)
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
    z=np.r_[x,np.zeros(3)]
    added_contact,contact_work=contact_terms(ctrl.cp,x,ctrl.theta,d,ctrl.p,added)
    _,gc,gd,_,_=cp.value(z,ctrl.theta,d,ctrl.p.penalty)
    check(close(gc[:3603],arrays['contact_gradient']) and close(gc[3603:],added_contact)
          and close(gd,arrays['contact_travel_gradient']),'Changed original or additional contact forces')
    class Source(PhasePressureStream):
        def __init__(self,order,nt,cap):
            check(len(bulk.basis.extra)==27 and bulk.size==3555 and windows.size==51,'Different original Fourier shape')
            StreamedShell.__init__(self,bulk,old.stream.sp,None,'source',nt,None,cap,order,
                                  a.grid_dir/'new_source',0.,a.tile_rings,guard)
            self.foot=windows;self.size=bulk.size+windows.size;self.calibrated=set()
            def record(row):
                with (a.out/'refined_peak_tangent.jsonl').open('a',encoding='utf8') as out:
                    out.write(json.dumps(row)+'\n')
            self.record=record
    for key in ('new_source','peak_cache'):
        (a.grid_dir/key).mkdir(parents=True,exist_ok=True)
    def make(order,nt,cap,share):
        return ShellRule(Source(order,nt,cap),'g%dt%d'%(order,nt))
    high=make(5,2048,32,1.)
    report=dict(source=source,old_field=t['endpoint'],original_source=f,old_face=t['face'],peak_coverage=hits,
                new_material_work=works,contact_work=contact_work,native_frame=native,
                operator=fresh.operator_identity,allowed_dimensions=[3596,3599],physical_dimensions=[3603,3606])
    output=a.out/'return310_common_face_peak_half_radius_comparison.json'
    try:
        stats=attach(high.stream,a.grid_dir/'peak_cache',a.kernel_cache_mib,
                     dict(registration=a.plan_sha256,operator=fresh.operator_identity),guard)
        high.bind_signed(z,1000*f['shell_J'],np.r_[arrays['shell_gradient'],values['g']],parts)
        start=fresh.read(high,z,d)
        check(high.traversals==0 and close(start[1][:3596],measured[1]) and
              close(start[2]['total_potential_J'],f['total_potential_J']),'Embedding changed original field or balance')
        report.update(stage='appended works measured',initial=start[2],new_projected_work=start[1][3596:].tolist())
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
    import contact_H040_M16_pressure_footprint_correct_4f20805d as blocks
    import contact_H040_soft_free270_three_measured_peaks_next_displacement_space_4f20805d as restart
    check(digest(a.plan)==a.plan_sha256,'Different 3599-coordinate registration')
    p=json.loads(a.plan.read_bytes())
    check(all(digest(BASE/name)==sha for name,sha in p['operators'].items()),'Different original source implementation')
    oldpath,sha=p['parent_plan']
    check(digest(BASE/oldpath)==sha,'Different original 12-direction parent')
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    args=argparse.Namespace(**vars(a))
    args.plan,args.plan_sha256=BASE/oldpath,sha
    args.resume=None;args.resume_sha256=None;args.kernel_cache_mib=0.
    args.out=a.grid_dir/'retained_3596';args.grid_dir=a.grid_dir/'retained_inputs'
    args.out.mkdir(parents=True,exist_ok=True)
    field=load_field(a,p,args.out)
    restore=FunctionType(restart.restore.__code__,dict(restart.restore.__globals__,HERE=HERE),
                         restart.restore.__name__,restart.restore.__defaults__,restart.restore.__closure__)
    restore(a,p)
    solve=current_solver(parent.terminal.correction.stationary_field)
    class Measured(Exception):pass
    result={}
    def use_accepted(folder,ctrl,high,start,seed,origin,contract,guard,make,old_face,axes):
        check(origin==field[0]['origin'] and axes==[],'Different original held-stage reconstruction')
        result.update(refine(a,ctrl,high,guard,contract,field,solve))
        raise Measured()
    original=blocks.saved
    def must_exist():
        raise ValueError('The signed retained 12-direction block could not be restored')
    def saved(folder,owner,compute):
        if folder in (args.out/'new_material_work',args.out/'new_natural_frame'):
            return original(folder,owner,must_exist)
        return original(folder,owner,compute)
    try:
        with patch.object(blocks,'saved',saved),patch.object(retained,'current_solver',lambda method:use_accepted):
            retained.run(args)
    except Measured:
        pass
    check(result.get('stage') in ('adjacent displacement space measured','source residual unresolved'),
          'Did not enter the registered local solve')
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
        save(a.out/'failure_return310_narrow_shoulder.json',dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-5000:]))
        raise
