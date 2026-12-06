"""Add a Cartesian displacement window at the measured membrane peak and its opposite pad at 270 degrees."""
import argparse
import json
import os
from pathlib import Path
import sys
import tempfile
import time
import traceback
from types import SimpleNamespace

# Select the measured 16x128 material coordinates before NumPy dispatch is initialized.
DISPATCH={'OPENBLAS_CORETYPE':'Zen','OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1','MKL_NUM_THREADS':'1',
          'BLIS_NUM_THREADS':'1','NPY_DISABLE_CPU_FEATURES':'AVX512F,AVX512CD,AVX512_SKX,AVX512_CLX,AVX512_CNL,AVX512_ICL,AVX512_SPR'}
if __name__=='__main__' and any(os.environ.get(k)!=v for k,v in DISPATCH.items()):
    e=os.environ.copy();e.update(DISPATCH)
    os.execve(sys.executable,[sys.executable,str(Path(__file__).resolve()),*sys.argv[1:]],e)


from copy import copy
from hashlib import sha256
import inspect
from types import FunctionType
from zipfile import ZipFile

import numpy as np
import contact_H080_soft_3011_shared_true_trial_resume_4f20805d as owner
import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as transport
from contact_F15_30deg_fine_4f20805d import BASE,check,digest,raw,save

HERE=Path(__file__).resolve()
PARTS=('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')


def restore_parent(a,p,folder):
    rec=p['archive'];path=a.grid_dir/'accepted_270.zip'
    if not path.is_file() or path.stat().st_size!=rec['archive_bytes'] or digest(path)!=rec['archive_sha256']:
        transport.archive_download(rec,path)
    check(path.stat().st_size==rec['archive_bytes'] and digest(path)==rec['archive_sha256'],'Different pressure source archive')
    with ZipFile(path) as pack:
        check(len(pack.namelist())==len(set(pack.namelist())),'Repeated source member')
        for name,signature in p['members'].items():
            rel=Path(name)
            check(not rel.is_absolute() and '..' not in rel.parts,'Invalid parent member')
            content=pack.read(name)
            check(sha256(content).hexdigest()==signature,'Different original member '+name)
            file=folder/rel;file.parent.mkdir(parents=True,exist_ok=True);file.write_bytes(content)
    t=json.loads((folder/'field/terminal.json').read_bytes())
    ptr=json.loads((folder/'field/progress.json').read_bytes())
    check(t['stage']=='accepted source, independent rules and peaks' and
          t['origin']['index']==54 and t['full_allowed']==3011 and t['final']==ptr['observed']
          and t['operator']==t['final']['operator_identity'] and t['origin']==ptr['origin']
          and t['endpoint_sha256']==ptr['state_sha256']==p['members']['field/'+ptr['file']]
          and t['endpoint']==ptr['file'] and t['face']['grid']==[48,512]
          and set(t['source_axes'])=={'g3t4096','g5t8192'} and all(k['stationary'] for k in t['source_axes'].values()),
          'Different original source, pressure field or face samples')
    with np.load(folder/'field'/ptr['file'],allow_pickle=False) as z:
        x=z['x'].copy();d=z['d'].copy();m=json.loads(z['metadata'].item())
    check(x.shape==(3015,) and d.shape==(2,) and
          all(m[k]==ptr[k] for k in ('rule','origin','observed','model_contract','x_sha256','d_sha256'))
          and ptr['rule']=='g5t4096' and (raw(x),raw(d))==(ptr['x_sha256'],ptr['d_sha256']),
          'Different actual accepted shell shape or the two finger travels')
    arrays={}
    for name,ref in t['gradient_arrays'].items():
        file=folder/'field'/ref['path']
        check(digest(file)==ref['npz_sha256'],'Different original derivative member')
        with np.load(file,allow_pickle=False) as z:arr=z['values'].copy()
        check(raw(arr)==ref['raw_sha256'] and list(arr.shape)==ref['shape'],'Different original force array')
        arrays[name]=arr
    return t,ptr,x,d,arrays


def membrane_windows(bulk,foot,face,fingers):
    from contact_H040_strain_peak_material_windows_4f20805d import PeakWindows
    peak=face['coordinates']['middle_min']
    check(len(foot.patches)==2 and len({v['u0'] for v in foot.patches})==2
          and peak['side']==1 and peak['chart']=='shoulder' and peak['q']==0.003194062189534906
          and peak['u_rad']==0. and abs(peak['strain'])==face['envelope']['middle_max_abs_strain'],
          'Different membrane extremum or the two pad centers')
    entries=[]
    for index,pad in enumerate(fingers):
        material=pad['peak_material']
        target=material['u']
        check(material['chart']=='shoulder' and material['side']==1 and pad['active_area_mm2']>0.,
              'Different actual pressure patch at the source endpoint')
        entries.append(dict(label='measured_pad_'+str(index)+'_membrane',area_mm2=pad['active_area_mm2'],
            pressure_peak_material=dict(chart='shoulder',q=peak['q'],u=target,side=1)))
    check({v['pressure_peak_material']['u'] for v in entries}=={0.,np.pi},'Both new windows selected the same pad')
    added=PeakWindows.from_pressure(bulk,entries,(2.5,))
    tap=added.scalar_jets('shoulder',np.array([peak['q'],peak['q']]),np.array([0.,np.pi]),1)[0]
    check(added.size==6 and tap.shape==(2,2) and np.linalg.matrix_rank(tap)==2,
          'Different physical peak support on the two pad meridians')
    return added,dict(measured=peak,opposite_meridian=np.pi,window_values=tap.tolist())


def material_solver():
    import contact_pressure_phase_stationary_4f20805d as base
    import contact_H080_3011_true_trials_on_shared_material_tiles_4f20805d as trials
    source=inspect.getsource(base.stationary_field)
    end="    if terminal['stage']!='accepted source, independent rules and peaks':"
    check(source.count(end)==1,'Changed source endpoint writer')
    source=source.split(end)[0]+'    return terminal\n'
    changes=[("(3015,3009,2,.8,20)","(3021,3015,2,.8,20)"),("and len(source_axes)==2","and source_axes==[]")]
    def bind(fn,body,changes,**globals_):
        for before,after in changes:
            check(body.count(before)==1,'Changed material correction '+before)
            body=body.replace(before,after)
        scope=dict(fn.__globals__,**globals_)
        exec(compile(body,inspect.getsourcefile(fn)+'::six_membrane_directions','exec'),scope)
        return scope[fn.__name__]
    inner=bind(base.stationary_field,source,changes)
    fn=trials.stationary_field
    return bind(fn,inspect.getsource(fn),[
        ('from contact_pressure_phase_stationary_4f20805d import stationary_field as solve','solve=correct_measured_space'),
        ('ctrl.W.shape==(3015,3009)','ctrl.W.shape==(3021,3015)'),
        ('list(source_axes)==[(3,4096,16),(5,8192,32)]','source_axes==[]'),
        ('C[:3009,:3009]','C[:3015,:3015]'),('state[1].shape==(3011,)','state[1].shape==(3017,)'),
        ('shell_matrix.shape==(3009,3009)','shell_matrix.shape==(3015,3015)'),
        ('vectors.shape[1]==3011','vectors.shape[1]==3017')],correct_measured_space=inner)

def measure(a,p,archive,ctrl,old,original,guard,outer,contract):
    from amplitude_radial_equilibrium_4f20805d import RadialRule
    from contact_H040_strain_peak_material_windows_4f20805d import JoinedWindows,compare
    from contact_footprint_shell_embedding_4f20805d import augmented_shell,augmented_contact
    from contact_footprint_source_work_4f20805d import shell_terms,contact_terms
    from contact_H040_M16_pressure_footprint_correct_4f20805d import saved
    from contact_H040_M16_pressure_footprint_correct_4f20805d import frame
    from contact_material_phase_on_pressure_footprints_4f20805d import PhasePressureStream
    from contact_parent_stream_rule_4f20805d import StreamedShell
    from contact_source_predict_correct_4f20805d import ShellRule
    from contact_source_fixed_tile_cache_4f20805d import attach
    from contact_F15_held_face_peaks_4f20805d import read_level,envelope
    t,ptr,x,d,arrays=archive
    oldH,oldW,Aold=ctrl.shell._reference,ctrl.W,ctrl.A
    f=t['final'];parts={k:f[k] for k in PARTS}
    close=lambda v,w:np.allclose(v,w,rtol=2e-7,atol=2e-8)
    check(ctrl.operator_identity==t['operator'] and (oldW.shape,Aold.shape)==((3015,3009),(6,3015))
          and raw(oldW)==contract['shell_allowed_sha256'] and raw(Aold)==contract['pose_rows_sha256']
          and {k:raw(v) for k,v in (('A',Aold),('W',oldW),('H0',oldH))}==p['retained_frame']
          and ptr['model_contract']==contract and ctrl.soft and ctrl.stiffness==1.
          and (ctrl.shell.h,ctrl.shell.K,ctrl.shell.M,ctrl.p.end,ctrl.p.penalty)==(.8,24,20,'free',128.)
          and ctrl.theta==np.deg2rad(270.) and old.name=='g5t4096'
          and (ctrl.p.contact_radial,ctrl.p.contact_angular,ctrl.p.gtol)==(96,3072,2e-5)
          and old.stream.old.size==2979 and old.stream.foot.size==36 and len(original.bands)==25,'Different source, shape or spring-held control')
    old.bind_signed(x,1000*f['shell_J'],arrays['shell_gradient'],parts);before=old.traversals
    measured=ctrl.read(old,x,d)
    check(old.traversals==before and ctrl.allowed(measured[2]) and close(measured[1],arrays['projected_total'])
          and all(close(measured[2][k],f[k]) for k in ('total_potential_J','finger_N','finger_travel_mm',
                'upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm','amplitude_ratio')),
          'Different archived shell gradient, contact force or equilibrium')
    bulk,foot=old.stream.old,old.stream.foot
    added,hits=membrane_windows(bulk,foot,t['face'],t['hand']['fingers'])
    windows=JoinedWindows(foot,added)
    sh=augmented_shell(bulk,windows)
    cp=augmented_contact(original,sh,windows)
    if outer is not None:
        band=cp.bands[0]
        check(not np.any(outer.outer[band.extra[0].keys//len(band.u)]),'New support reaches the excluded annulus')
        active=type(band).candidates.__get__(band,type(band))
        def verified(xx,centers,radius,h):
            outer(xx[:bulk.size],centers,radius,h)
            return active(xx,centers,radius,h)
        band.candidates=verified
    origin=t['origin']
    source=dict(accepted_field=t['endpoint_sha256'],x=raw(x),d=raw(d),previous_operator=ctrl.operator_identity,
        previous_H0=raw(oldH),previous_A=raw(Aold),previous_W=raw(oldW),existing=foot.patches,
        new_windows=added.patches,active_patches=t['hand']['fingers'],source=old.name,
        material_rule=old.stream.rule,angular=raw(old.stream.u),plan=a.plan_sha256)
    def work():
        v=np.cos(.713*(1+np.arange(6)));v/=np.linalg.norm(v)
        radial=RadialRule(old.stream.sp.geometry,5,4096,32)
        g,G,V,info=shell_terms(ctrl.shell,x,added,radial,4096,v)
        fd=info['central_shell_action_Nmm'];actual=info['source_action_Nmm']
        check(abs(actual-fd[-1])<=5*abs(fd[0]-fd[-1])+1e-6*max(1.,abs(actual)),'Different six material virtual works')
        return dict(g=g,gram=G,source_map=V),info
    values,works=saved(a.out/'new_material_work',source,work)
    blocks,native=saved(a.out/'new_natural_frame',source,lambda:frame(sh,ctrl.shell,added,Aold,oldW,oldH,
                                        values['source_map'],guard))
    H=np.block([[oldH,blocks['cross']],[blocks['cross'].T,blocks['small']]])
    W=np.block([[oldW,blocks['top']],[np.zeros((6,3009)),blocks['local']]])
    A=np.column_stack((Aold,np.zeros((6,6))))
    check(W.shape==(3021,3015) and np.array_equal(H[:3015,:3015],oldH) and np.array_equal(W[:3015,:3009],oldW)
          and np.max(abs((A/np.linalg.norm(A,axis=1)[:,None])@W))<1e-7,'Changed retained pose or coefficients')
    sh._reference=H
    def whiten(rows):
        check(rows.shape==A.shape and max(np.linalg.norm(rows-A,axis=1)/np.linalg.norm(A,axis=1))<2e-10,
              'Different six physical control rows')
        return W
    sh.whitener=whiten
    try:ex=type(ctrl.ex)(sh,None,ctrl.p)
    finally:del sh.whitener
    ex.W=ex.Wrel=W;ex.constraint_rows=A
    new_contract=dict(parent=source,A=raw(A),W=raw(W),H0=raw(H),source=old.name)
    identity=sha256(json.dumps(new_contract,sort_keys=True).encode()).hexdigest()
    fresh=type(ctrl)(sh,ex,cp,W,ctrl.p,ctrl.theta,identity)
    z=np.r_[x,np.zeros(6)]
    added_contact,contacts=contact_terms(ctrl.cp,x,ctrl.theta,d,ctrl.p,added)
    _,gc,gd,_,_=cp.value(z,ctrl.theta,d,ctrl.p.penalty)
    check(close(gc[:3015],arrays['contact_gradient']) and close(gc[3015:],added_contact)
          and close(gd,arrays['contact_travel_gradient']) and np.array_equal(d,arrays['spring_gradient']),
          'Different original, appended or spring force')
    class Source(PhasePressureStream):
        def __init__(self,order,nt,cap):
            check(len(bulk.basis.extra)==27 and bulk.size==2979 and windows.size==42,'Different original Fourier shape')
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
    high=make(5,4096,32,1.)
    report=dict(source=source,old_field=t['endpoint'],original_source=f,old_face=t['face'],peak_coverage=hits,
                new_material_work=works,contact_work=contacts,native_frame=native,
                operator=fresh.operator_identity,allowed_dimensions=[3011,3017],physical_dimensions=[3015,3021])
    output=a.out/'measured_free270_six_membrane_directions.json'
    try:
        stats=attach(high.stream,a.grid_dir/'peak_cache',a.kernel_cache_mib,
                     dict(registration=a.plan_sha256,operator=fresh.operator_identity),guard)
        high.bind_signed(z,1000*f['shell_J'],np.r_[arrays['shell_gradient'],values['g']],parts)
        start=fresh.read(high,z,d)
        check(high.traversals==0 and close(np.r_[start[1][:3009],start[1][-2:]],measured[1]) and
              close(start[2]['total_potential_J'],f['total_potential_J']),'Embedding changed original field or balance')
        report.update(stage='appended works measured',initial=start[2],new_projected_work=start[1][3009:3015].tolist())
        save(output,report)
        end=material_solver()(a.out/'peak_field',fresh,high,start,(z,d),origin,new_contract,guard,make,t['face'],[])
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
                          source_and_face_scope='Same G5/4096 material rule and same 48-by-512 face sampling on both spaces.')
        save(output,report)
    finally:
        if 'stats' in locals():save(a.out/'fixed_source_cache.json',stats)
        high.stream.close()
    return report


def run(a):
    import contact_H040_soft_free270_three_measured_peaks_next_displacement_space_4f20805d as restart
    check(digest(a.plan)==a.plan_sha256,'Different membrane-peak request')
    p=json.loads(a.plan.read_bytes())
    check(all(digest(BASE/k)==value for k,value in p['operators'].items()),'Different registered physical implementation')
    a.grid_dir.mkdir(parents=True,exist_ok=True);a.out.mkdir(parents=True,exist_ok=True)
    FunctionType(restart.restore.__code__,dict(restart.restore.__globals__,HERE=HERE),
                 restart.restore.__name__,restart.restore.__defaults__,restart.restore.__closure__)(a,p)
    runtime=argparse.Namespace(**vars(a))
    runtime.out=a.grid_dir/'parent_replay';runtime.grid_dir=a.grid_dir/'parent_inputs'
    runtime.plan=BASE/p['original_plan'][0];runtime.plan_sha256=p['original_plan'][1]
    runtime.resume=None;runtime.resume_sha256=None;runtime.kernel_cache_mib=0.
    archive=restore_parent(a,p,runtime.out)
    originals={}
    def prepare(bare,shell,foot,outer,augment):
        originals.update(bare=bare,outer=outer)
        return augment(bare,shell,foot)
    result={}
    class Measured(Exception):
        pass
    def at_original(folder,ctrl,high,start,seed,origin,contract,guard,build,old_face,source_axes,read_seed_axis):
        check(source_axes==[(3,4096,16),(5,8192,32)] and archive[0]['origin']==origin,
              'Different pressure-phase parent')
        result.update(measure(a,p,archive,ctrl,high,originals['bare'],guard,originals['outer'],contract))
        raise Measured()
    fn=owner.run
    code=inspect.getsource(fn)
    for before,after in (
      ('from contact_H080_3011_true_trials_on_shared_material_tiles_4f20805d import stationary_field',
       'stationary_field=read_accepted_field'),
      ('cp=augmented_contact(before_contact,shell,foot)','cp=capture_contact(before_contact,shell,foot,outer,augmented_contact)')):
        check(code.count(before)==1,'Changed original soft-finger solver')
        code=code.replace(before,after)
    scope=dict(fn.__globals__,restore=lambda _:None,read_accepted_field=at_original,capture_contact=prepare)
    exec(compile(code,inspect.getsourcefile(fn)+'::replay_accepted_pressure_frame','exec'),scope)
    try:scope['run'](runtime)
    except Measured:pass
    check(result.get('stage') in ('source residual unresolved','adjacent displacement space measured'),
          'Missing accepted pressure-peak source')
    return 0 if result['stage']=='adjacent displacement space measured' else 2


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('cache','grid-dir','out','plan'):parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True);parser.add_argument('--resume',type=Path);parser.add_argument('--resume-sha256')
    parser.add_argument('--minutes',type=float,default=270.);parser.add_argument('--tile-rings',type=int,default=2)
    parser.add_argument('--kernel-cache-mib',type=float,default=12000.)
    a=parser.parse_args()
    try:raise SystemExit(run(a))
    except Exception as exc:
        a.out.mkdir(parents=True,exist_ok=True)
        save(a.out/'failure_membrane_270.json',dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-5000:]))
        raise
