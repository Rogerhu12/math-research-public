"""Measure independent curvature directions at both controlling 270-degree surfaces."""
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
from io import BytesIO
import inspect
from types import FunctionType
from unittest.mock import patch
from zipfile import ZipFile

import numpy as np
import contact_H080_soft_free270_two_measured_membrane_windows_4f20805d as retained

HERE=Path(__file__).resolve()
BASE,check,digest,raw,save=retained.BASE,retained.check,retained.digest,retained.raw,retained.save
MEASURE=retained.measure
SOLVER=retained.material_solver

def read_signed(spec):
    path=BASE/spec[0]
    check(digest(path)==spec[1],'Different accepted field receipt')
    return json.loads(path.read_bytes())

def translate_body(body,edits):
    for source,replacement in edits:
        check(body.count(source)==1,'Different material source '+source)
        body=body.replace(source,replacement)
    return body

def translated(fn,edits,**bindings):
    body=translate_body(inspect.getsource(fn),edits)
    env=dict(fn.__globals__,**bindings)
    exec(compile(body,str(HERE)+'::'+fn.__name__,'exec'),env)
    return env[fn.__name__]

def archived(a,p,folder):
    formal=read_signed(p['receipt'])
    spec=formal['physical_archive']
    check(spec==p['archive'] and formal['physical_dimensions']==[3015,3021] and
          formal['allowed_dimensions']==[3011,3017] and formal['source_rule']=='g5t4096',
          'Different 3017-coordinate displacement source')
    path=a.grid_dir/'accepted_3017.zip'
    if not path.is_file() or digest(path)!=spec['archive_sha256']:
        from receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d import archive_download
        archive_download(spec,path)
    check(path.stat().st_size==spec['archive_bytes'] and digest(path)==spec['archive_sha256'],'Different measured archive')
    with ZipFile(path) as z:
        def member(name):
            data=z.read(name)
            ref=p['members'][name]
            check(len(data)==ref['bytes'] and sha256(data).hexdigest()==ref['sha256'],'Different '+name)
            return data
        r=json.loads(member('measured_free270_six_membrane_directions.json'))
        t=json.loads(member('peak_field/terminal.json'))
        ptr=json.loads(member('peak_field/progress.json'))
        check(t['stage']=='real source field' and r['stage']=='adjacent displacement space measured' and
              t['final']==ptr['observed']==r['current']==formal['current_material_response'] and
              r['current_face']['coordinates']==formal['current_surface_locations'] and r['source']==ptr['model_contract']['parent'] and
              t['endpoint_sha256']==formal['endpoint'] and t['operator']==formal['current_operator'],
              'Different accepted outgoing 270-degree field or surface peaks')
        for section in ('new_material_work','new_natural_frame'):
            name=section+'/identity.json'
            identity=json.loads(member(name))
            check(identity['owner']==r['source'],'Different 3017-coordinate retained virtual work or frame')
            root=folder/section
            root.mkdir(parents=True,exist_ok=True)
            (root/'identity.json').write_bytes(member(name))
            for entry in identity['arrays'].values():
                name=entry['path']
                check(not Path(name).is_absolute() and '..' not in Path(name).parts,'Unexpected retained array path')
                data=member(section+'/'+name)
                check(sha256(data).hexdigest()==entry['npz_sha256'],'Different retained array')
                dest=root/name
                dest.parent.mkdir(parents=True,exist_ok=True)
                dest.write_bytes(data)
        stname='peak_field/'+t['endpoint']
        check(p['members'][stname]['sha256']==t['endpoint_sha256'],'Different endpoint')
        with np.load(BytesIO(member(stname)),allow_pickle=False) as f:
            x,d=f['x'].copy(),f['d'].copy()
        check(x.shape==(3021,) and d.shape==(2,) and np.isfinite(d).all() and
              (raw(x),raw(d))==(formal['x'],formal['d']),'Different held coefficients')
        forces={}
        for key,ref in t['gradient_arrays'].items():
            name='peak_field/'+ref['path']
            check(p['members'][name]['sha256']==ref['npz_sha256'],'Different accepted force member')
            with np.load(BytesIO(member(name)),allow_pickle=False) as f:
                g=f['values'].copy()
            check(list(g.shape)==ref['shape'] and raw(g)==ref['raw_sha256'],'Different force vector')
            forces[key]=g
    t['face']=r['current_face']
    return t,ptr,x,d,forces


def material_curvature(shell,x,old,face):
    from contact_readback_4f20805d import Sample
    from contact_material_footprint_ritz_4f20805d import Footprints
    from q151_ritz import forms
    from contact_H040_strain_peak_material_windows_4f20805d import PeakWindows

    class PrincipalWindows(PeakWindows):
        def scalar_jets(self,chart,q,u,side):
            original=Footprints.scalar_jets(self,chart,q,u,side)
            result=[]
            for i,p in enumerate(self.patches):
                aa,ab,bb=p['principal_quadratic_coefficients']
                xx,xy,yy=np.moveaxis(original[...,6*i+3:6*i+6],-1,0)
                result.append(aa*xx+ab*xy+bb*yy)
            return np.stack(result,axis=-1)

    rows=face['coordinates']
    peaks=[rows['exterior_min'],rows['interior_max']]
    check([v['strain'] for v in peaks]==[-.01596896277632798,.014368113208638185] and
          [(v['chart'],v['side']) for v in peaks]==[('shoulder',1)]*2 and
          face['grid']==[48,512] and len(old.patches)==4,'Different signed extrema or retained windows')
    parent_windows=old.patches[-2:]
    check(all(p['radius_to_equivalent_active_disk']==2.5 for p in parent_windows) and
          all(p['u_rad']==0. for p in peaks),'Different measured soft-free meridian or support width')
    patches=[]
    witnesses=[]
    for i,p in enumerate(peaks):
        q,u=p['q'],p['u_rad']
        ref=min(parent_windows,key=lambda window:abs(np.arctan2(np.sin(window['u0']-u),np.cos(window['u0']-u))))
        check(ref['source_peak']['side']==p['side'] and ref['u0']==u,'Different retained contact side')
        request=dict(label=('exterior' if i==0 else 'interior')+'_principal_curvature',
                     area_mm2=np.pi*ref['radius_mm']**2,
                     pressure_peak_material=dict(chart='shoulder',side=p['side'],q=q,u=u))
        window=Footprints.from_pressure(shell,[request],(1.,)).patches[0]
        check(np.isclose(window['radius_mm'],ref['radius_mm'],rtol=2e-15,atol=0),'Different measured width')
        s=Sample(shell,'shoulder',p['side'],np.array([q]),np.array([u]))
        a,b,_,_=forms(s.field.jets(x))
        e=np.asarray(s.components([(v-w)/2 for v,w in zip(a,s.a)]))
        k=np.asarray(s.components([v-w for v,w in zip(b,s.b)]))
        e00,e01,e11=(e+(-1 if i==0 else 1)*s.offset*k).reshape(3)
        ev,vec=np.linalg.eigh([[e00,e01],[e01,e11]])
        check(np.isclose(ev[i],p['strain'],atol=2e-11,rtol=2e-8),'Different signed face principal strain')
        v=vec[:,i]
        dq,du=float(s.t11.item()*v[0]),float(s.t21.item()*v[0]+s.t22.item()*v[1])
        aq,au,bb=window['g_sigma_sigma'],window['g_u_u'],window['g_sigma_u']
        sq=np.sqrt(aq)
        n=np.array([p['side']*sq*dq+(bb/sq)*du,np.sqrt(au-bb*bb/aq)*du])
        check(abs(float(n@n)-1)<1e-8,'Different reference material direction')
        nx,ny=n/np.linalg.norm(n)
        window['principal_quadratic_coefficients']=[float(nx*nx),float(2*nx*ny),float(ny*ny)]
        patches.append(window)
        witnesses.append(dict(face=p,eigenvalues=ev.tolist(),material_direction=n.tolist()))
    local=PrincipalWindows(patches)
    q=np.array([r['q'] for r in peaks])
    u=np.array([r['u_rad'] for r in peaks])
    jets=local.scalar_jets('shoulder',q,u,1)
    check(jets.shape==(6,2,2) and np.linalg.matrix_rank(jets[3:].reshape(-1,2))==2 and
          all(np.max(abs(jets[:3,i,i]))<1e-10 for i in range(len(peaks))),'Different value, gradient or curvature at either measured face extremum')
    return local,dict(signed_sites=witnesses,retained_membrane_windows=parent_windows,
                      new_curvature_windows=local.patches,paired_material_jets=jets.tolist())


def measured_sources(folder,ctrl,x,d,terminal,build):
    import ast
    from textwrap import dedent
    from types import MethodType
    from contact_H040_strain_peak_material_windows_4f20805d import compare
    import contact_parent_stream_rule_4f20805d as kernel
    impl=BASE/'scripts/contact_H040_soft_free_actual_4096_source_8192_partial_4f20805d.py'
    check(digest(impl)=='800cce448e0590644166c9ee758ce953cb2e4b9105f409ce02b7cac0e4516a8f' and
          digest(Path(kernel.__file__))=='20f6f365554c5360b4ee05ef6de8e1f6ef405e4f075c240bdc77de9bc9c8bd4e',
          'Different checkpointed scalar source')
    orig=impl.read_text()
    functions=[node for node in ast.parse(orig).body if isinstance(node,ast.FunctionDef) and node.name=='accumulator']
    check(len(functions)==1,'Different original scalar integral')
    body=ast.get_source_segment(orig,functions[0])
    source=translate_body(body,[
        ('stream.size == 2439 and ctrl.W.shape == (2439,2433)','stream.size == ctrl.shell.size and ctrl.W.shape==(ctrl.shell.size,ctrl.shell.size-6)'),
        ('len(stream.u) == 8192','len(stream.u) == nt'),
        ("folder/'independent/g5t8192'","folder/'source_comparisons'/label")])
    reference=terminal['final']
    for order,nt,cap in ((3,4096,16),(5,2048,32)):
        rule=build(order,nt,cap,0.)
        try:
            label=rule.name
            ns=dict(np=np,checked=check,digest=digest,raw=raw,sha256=sha256,json=json,Path=Path,HERE=HERE,
                    ENDPOINT=terminal['endpoint_sha256'],STREAM='20f6f365554c5360b4ee05ef6de8e1f6ef405e4f075c240bdc77de9bc9c8bd4e',
                    inspect=inspect,dedent=dedent,MethodType=MethodType,nt=nt,label=label)
            exec(compile(source,str(impl)+'::current_angular_rule','exec'),ns)
            ns['accumulator'](folder,ctrl,terminal,rule.stream)
            _,gg,obs=ctrl.read(rule,x,d)
            u,gs,details=rule(x)
            check(raw(x)==obs['x_sha256'] and raw(d)==obs['d_sha256'] and obs['operator_identity']==ctrl.operator_identity and
                  obs['source_rule']==label and np.isfinite(gg).all() and np.isfinite(gs).all(),'Different current independent response')
            change={k:compare(reference[k],obs[k],near_zero=k.endswith('_Nm')) for k in
                ('membrane_J','bending_J','shell_J','total_potential_J','contact_J','finger_J',
                 'upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm','amplitude_ratio')}
            change['finger_N']=[compare(v,w) for v,w in zip(reference['finger_N'],obs['finger_N'],strict=True)]
            change['quadrature_strain_extrema']={k:compare(reference['quadrature_strain_extrema'][k],v)
                    for k,v in obs['quadrature_strain_extrema'].items()}
            save(folder/'source_comparisons'/label/'response.json',dict(actual=obs,gradient_sha256=raw(gs),
                 projected_force_sha256=raw(gg),stationary=bool(ctrl.allowed(obs)),comparison=change))
        finally:rule.stream.close()

def next_space(a,p,state,ctrl,rule,contract,guard,bare,outer):
    build=translated(SOLVER,[
        ("(3021,3015,2,.8,20)","(3027,3021,2,.8,20)"),
        ("ctrl.W.shape==(3021,3015)","ctrl.W.shape==(3027,3021)"),
        ("C[:3015,:3015]","C[:3021,:3021]"),
        ("state[1].shape==(3017,)","state[1].shape==(3023,)"),
        ("shell_matrix.shape==(3015,3015)","shell_matrix.shape==(3021,3021)"),
        ("vectors.shape[1]==3017","vectors.shape[1]==3023")])
    measure=translated(MEASURE,[
        ("((3015,3009),(6,3015))","((3021,3015),(6,3021))"),
        ("contract['shell_allowed_sha256']","contract['W']"),
        ("contract['pose_rows_sha256']","contract['A']"),
        ("==p['retained_frame']","=={k:contract[k] for k in ('A','W','H0')}"),
        ("old.stream.foot.size==36","old.stream.foot.size==42"),
        ("added,hits=membrane_windows(bulk,foot,t['face'],t['hand']['fingers'])","added,hits=material_curvature(ctrl.shell,x,foot,t['face'])"),
        ("np.zeros((6,3009))","np.zeros((6,3015))"),
        ("W.shape==(3021,3015) and np.array_equal(H[:3015,:3015],oldH) and np.array_equal(W[:3015,:3009],oldW)","W.shape==(3027,3021) and np.array_equal(H[:3021,:3021],oldH) and np.array_equal(W[:3021,:3015],oldW)"),
        ("gc[:3015]","gc[:3021]"),
        ("gc[3015:]","gc[3021:]"),
        ("windows.size==42","windows.size==48"),
        ("allowed_dimensions=[3011,3017],physical_dimensions=[3015,3021]","allowed_dimensions=[3017,3023],physical_dimensions=[3021,3027]"),
        ("'measured_free270_six_membrane_directions.json'","'measured_free270_six_surface_curvature_directions.json'"),
        ("start[1][:3009]","start[1][:3015]"),
        ("start[1][3009:3015]","start[1][3015:3021]"),
        ("        save(output,report)\n    finally:","        save(output,report)\n        if end['stage']=='real source field':\n            measured_sources(a.out/'peak_field',fresh,xx,dd,end,make)\n    finally:")],
                       material_solver=build,material_curvature=material_curvature,measured_sources=measured_sources)
    return measure(a,p,state,ctrl,rule,bare,guard,outer,contract)


def run(a):
    check(digest(a.plan)==a.plan_sha256,'Different registered two-surface comparison')
    p=json.loads(a.plan.read_bytes())
    check(all(digest(BASE/k)==v for k,v in p['operators'].items()),'Different registered physical implementation')
    old=copy(a)
    old.out=a.grid_dir/'accepted_3017_blocks'
    old.grid_dir=a.grid_dir/'replay_3011'
    for folder in (a.out,a.grid_dir,old.out,old.grid_dir):
        folder.mkdir(parents=True,exist_ok=True)
    old.plan=BASE/p['parent_plan'][0];old.plan_sha256=p['parent_plan'][1]
    old.resume=None;old.resume_sha256=None;old.kernel_cache_mib=0.
    state=archived(a,p,old.out)
    result={}
    class Complete(Exception):pass
    def rebuild(child,previous_plan,original_state,ctrl,high,bare,guard,outer,old_contract):
        # All new material modules enter only after the original model has frozen its source.
        from contact_H040_strain_peak_material_windows_4f20805d import PeakWindows
        import contact_H040_M16_pressure_footprint_correct_4f20805d as blocks
        import contact_H040_soft_free270_three_measured_peaks_next_displacement_space_4f20805d as restart
        FunctionType(restart.restore.__code__,dict(restart.restore.__globals__,HERE=HERE))(a,p)
        owner=state[1]['model_contract']['parent']
        def exact_membrane(bulk,foot,face,fingers):
            windows=owner['new_windows']
            peak=face['coordinates']['middle_min']
            check(peak['strain']==-.001854813803234127 and foot.patches==owner['existing'] and
                  fingers==owner['active_patches'] and len(windows)==2 and
                  all(w['sigma0']==peak['q'] and w['source_peak']['side']==peak['side'] and
                      w['radius_to_equivalent_active_disk']==2.5 for w in windows) and
                  {w['u0'] for w in windows}=={0.,np.pi},'Different original two-pad membrane basis')
            return PeakWindows(windows),dict(measured=peak)
        original_saved=blocks.saved
        def keep(folder,tag,compute):
            if folder in (old.out/'new_material_work',old.out/'new_natural_frame'):
                check(tag==owner,'Different retained 3017 natural matrix or material work')
                def absent():raise ValueError('Missing accepted 3017-coordinate material block')
                return original_saved(folder,tag,absent)
            return original_saved(folder,tag,compute)
        def measured(folder,control,rule,start,seed,origin,contract,limit,build,face,axes):
            t,ptr,x,d,forces=state
            check(axes==[] and t['origin']==origin and t['operator']==control.operator_identity and
                  ptr['model_contract']==contract and [raw(v) for v in (control.A,control.W,control.shell._reference)]
                  ==[contract[k] for k in ('A','W','H0')],'Different 3017 control, source or reference')
            rule.bind_signed(x,1000*t['final']['shell_J'],forces['shell_gradient'],{k:t['final'][k] for k in retained.PARTS})
            before=rule.traversals
            _,g,obs=control.read(rule,x,d)
            check(rule.traversals==before and control.allowed(obs) and
                  np.allclose(g,forces['projected_total'],rtol=2e-7,atol=2e-8),'Different actual 3017 residual')
            result.update(next_space(a,p,state,control,rule,contract,guard,bare,outer))
            raise Complete()
        capture=FunctionType(MEASURE.__code__,dict(MEASURE.__globals__,membrane_windows=exact_membrane,
                             material_solver=lambda:measured),MEASURE.__name__,MEASURE.__defaults__,MEASURE.__closure__)
        with patch.object(blocks,'saved',keep):
            return capture(child,previous_plan,original_state,ctrl,high,bare,guard,outer,old_contract)
    try:
        with patch.object(retained,'measure',rebuild):retained.run(old)
    except Complete:
        pass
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
        save(a.out/'failure_surface_curvature_270.json',dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-5000:]))
        raise
