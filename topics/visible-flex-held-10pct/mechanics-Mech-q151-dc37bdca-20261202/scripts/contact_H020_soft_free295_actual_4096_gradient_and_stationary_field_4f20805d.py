"""Correct the measured H.2 soft/free 295-degree field using its archived G5/4096 first variation."""
import argparse
import inspect
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from types import FunctionType
from zipfile import ZipFile

import numpy as np
import contact_H020_K36_membrane_window_measured_source2048_4f20805d as producer
import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as transport

BASE,check,digest,raw,save=producer.BASE,producer.check,producer.digest,producer.raw,producer.save
HERE=Path(__file__).resolve()
PARTS=('membrane_J','bending_J','shell_J','quadrature_strain_extrema','min_area_ratio')


def signed_source(a,p):
    rec=p['archive']
    path=a.grid_dir/('actual_'+str(rec['archive_id'])+'.zip')
    if not path.is_file() or path.stat().st_size!=rec['archive_bytes'] or digest(path)!=rec['archive_sha256']:
        transport.archive_download(rec,path)
    check(path.stat().st_size==rec['archive_bytes'] and digest(path)==rec['archive_sha256'],'Different 238 source archive')
    with ZipFile(path) as z:
        check(len(z.namelist())==len(set(z.namelist())),'Duplicate source member')
        def member(name):
            content=z.read(name)
            check(sha256(content).hexdigest()==p['members'][name],'Different original member '+name)
            return content
        ptr=json.loads(member('field/progress.json'));t=json.loads(member('field/terminal.json'))
        failure=json.loads(member('failure_small.json'))
        check(failure['type']=='TimeoutError' and 'in spectrum' in failure['traceback'] and
              t['stage']=='accepted source, independent rules and peaks' and t['endpoint']==ptr['file']
              and t['endpoint_sha256']==ptr['state_sha256']==p['members']['field/'+ptr['file']]
              and t['origin']==ptr['origin'] and t['final']==ptr['observed'] and t['operator']==t['final']['operator_identity']
              and t['origin']['index']==59 and t['origin']['h_mm']==.2 and t['origin']['theta_deg']==295.
              and t['face']['grid']==[48,512] and t['full_allowed']==1931 and ptr['rule']=='g5t2048',
              'Different original field or stopping point')
        with np.load(BytesIO(member('field/'+ptr['file'])),allow_pickle=False) as f:
            x=f['x'].copy();d=f['d'].copy();m=json.loads(f['metadata'].item())
        check(all(m[k]==ptr[k] for k in ('origin','model_contract','observed','rule','x_sha256','d_sha256')) and
              x.shape==(1935,) and d.shape==(2,) and raw(x)==ptr['x_sha256'] and raw(d)==ptr['d_sha256'],
              'Different accepted shape or two finger travels')
        def load_array(prefix,ref):
            name=prefix+ref['path']
            check(ref['npz_sha256']==p['members'][name],'Different derivative member')
            with np.load(BytesIO(member(name)),allow_pickle=False) as f:v=f['values'].copy()
            check(list(v.shape)==ref['shape'] and raw(v)==ref['raw_sha256'],'Different derivative payload')
            return v
        terms={k:load_array('field/',v) for k,v in t['gradient_arrays'].items()}
        derivatives={}
        for name,axis in t['source_axes'].items():
            obs=axis['actual']
            check(obs['x_sha256']==raw(x) and obs['d_sha256']==raw(d) and obs['operator_identity']==t['operator']
                  and obs['source_rule']==name,'Different same-field independent source')
            derivatives[name]=load_array('field/independent/'+name+'/',axis['shell_gradient'])
        check(set(derivatives)=={'g3t2048','g5t4096'} and t['source_axes']['g3t2048']['stationary']
              and not t['source_axes']['g5t4096']['stationary'] and
              t['source_axes']['g5t4096']['actual']['projected_inf']==2.0588997147388704e-5,
              'Different actual 4096 source residual')
        return t,ptr,x,d,terms,derivatives


def reference_steps(ctrl,high,x,d,state,keep,event,guard):
    from contact_phase_fine_trust_4f20805d import direction
    from contact_loaded_tangent_4f20805d import assemble_loaded
    w=ctrl.W;H0=ctrl.shell._reference
    if H0 is None or H0.shape!=(1935,1935):return x,d,state
    reference=w.T@(H0@w)
    if not np.isfinite(reference).all():return x,d,state
    for number in range(2):
        guard()
        if ctrl.allowed(state[2]):break
        H,_,_,_=assemble_loaded(ctrl.cp,x,ctrl.theta,d,ctrl.p.penalty,w,spring_stiffness=ctrl.stiffness,guard=guard)
        H[:1929,:1929]+=reference
        try:step,shift=direction(H,state[1],2.)
        except np.linalg.LinAlgError:break
        slope=float(state[1]@step)
        if not np.isfinite(step).all() or not np.isfinite(slope) or slope>=0.:break
        took=False
        for alpha in (1.,.5):
            guard();xx,dd=ctrl.trial(x,d,alpha*step)
            try:trial=ctrl.read(high,xx,dd)
            except ValueError as err:
                if str(err)!='Degenerate or nonfinite fine-rule field':raise
                continue
            E,g,ob=trial
            took=bool(ob['proper_pose'] and ob['constraint_residual']<1e-7 and np.isfinite(g).all()
                      and np.isfinite(E) and E<=state[0]+1e-4*alpha*slope)
            event(dict(reference_step=number,old_x=raw(x),old_d=raw(d),x=raw(xx),d=raw(dd),alpha=alpha,
                       shift=shift,slope=slope,previous_energy_J=state[0]/1000.,energy_J=E/1000.,
                       projected_inf=ob['projected_inf'],accepted=took,source=high.name))
            if took:
                x,d,state=xx,dd,trial;keep(x,d,ob);break
        if not took:break
    return x,d,state


def current_corrector(original):
    source=inspect.getsource(original)
    end='    spec,cal=ctrl.spectrum(high,x,d,guard)'
    check(source.count(end)==1,'Changed current spectrum entry')
    source=source.split(end)[0]+'    return terminal\n'
    anchor='    if not ctrl.allowed(v[2]):\n        Hs=None;radius=2.;age=0;bad=0'
    check(source.count(anchor)==1,'Changed original 1931 physical correction')
    source=source.replace(anchor,"    if not ctrl.allowed(v[2]):\n        x,d,v=first_steps(ctrl,high,x,d,v,keep,event,guard)\n"+anchor)
    env=dict(original.__globals__,first_steps=reference_steps)
    exec(compile(source,inspect.getsourcefile(original)+'::4096_short_correction','exec'),env)
    return env['stationary_field']

def run(a):
    import contact_H020_K36_membrane_stationary_4f20805d as method
    import contact_H040_soft_free270_three_measured_peaks_next_displacement_space_4f20805d as restart
    from contact_held_private_tile_transport_4f20805d import attach
    from contact_held_grid_from_terminal_4f20805d import difference
    from contact_F15_ritz_source_correct_4f20805d import compare_values
    check(digest(a.plan)==a.plan_sha256,'Different candidate registration')
    p=json.loads(a.plan.read_bytes())
    check(all(digest(BASE/k)==v for k,v in p['operators'].items()),'Different material or numerical source')
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    t,ptr,x,d,terms,independent=signed_source(a,p)
    FunctionType(restart.restore.__code__,dict(restart.restore.__globals__,HERE=HERE),
                 restart.restore.__name__,restart.restore.__defaults__,restart.restore.__closure__)(a,p)
    solve=current_corrector(method.stationary_field)
    runtime=argparse.Namespace(**vars(a))
    runtime.plan=BASE/p['original_plan'][0];runtime.plan_sha256=p['original_plan'][1]
    runtime.out=a.grid_dir/'parent_owner';runtime.grid_dir=a.grid_dir/'parent_geometry'
    runtime.resume=None;runtime.resume_sha256=None;runtime.kernel_cache_mib=0.
    class Measured(Exception):pass
    report={}
    def finish(folder,ctrl,high2048,old_start,old_seed,origin,contract,guard,build,old_face,old_axes):
        check(physical(t,ctrl,high2048,origin,contract,ptr) and old_axes==[(3,2048,16),(5,4096,32)],
              'Different restored 2048 source or physical control')
        f=t['final'];high2048.bind_signed(x,1000*f['shell_J'],terms['shell_gradient'],{k:f[k] for k in PARTS})
        n=high2048.traversals;saved2048=ctrl.read(high2048,x,d)
        check(high2048.traversals==n and ctrl.allowed(saved2048[2]) and
              np.allclose(saved2048[1],terms['projected_total'],rtol=2e-7,atol=2e-8),'Different 2048 equilibrium')
        model=dict(parent=contract,previous_operator=ctrl.operator_identity,accepted=t['endpoint_sha256'],
                   source='g5t4096',frame=[raw(ctrl.A),raw(ctrl.W)],request=a.plan_sha256)
        fresh=type(ctrl)(ctrl.shell,ctrl.ex,ctrl.cp,ctrl.W,ctrl.p,ctrl.theta,sha256(json.dumps(model,sort_keys=True).encode()).hexdigest())
        high=build(5,4096,32,0.)
        stats=None
        try:
            cache=a.grid_dir/'current_cache';cache.mkdir(parents=True,exist_ok=True)
            stats=attach(high.stream,cache,a.kernel_cache_mib,dict(registration=a.plan_sha256,operator=fresh.operator_identity),guard)
            observed=t['source_axes']['g5t4096']['actual'];g=independent['g5t4096']
            high.bind_signed(x,1000*observed['shell_J'],g,{k:observed[k] for k in PARTS})
            n=high.traversals;v=fresh.read(high,x,d)
            expected=np.r_[fresh.W.T@(g+terms['contact_gradient']),terms['contact_travel_gradient']+terms['spring_gradient']]
            check(high.traversals==n and not fresh.allowed(v[2]) and
                  np.allclose(v[1],expected,rtol=2e-7,atol=2e-8) and
                  all(np.allclose(v[2][k],observed[k],rtol=2e-7,atol=2e-8) for k in
                      ('projected_inf','total_potential_J','drive_torque_Nm','finger_N','finger_travel_mm','amplitude_ratio')),
                  'Different original projected 4096 variation or real hand observation')
            def seed_axis(other,xx,dd):
                check(raw(xx)==raw(x) and raw(dd)==raw(d),'Different signed comparison field')
                if other.name=='g3t2048':
                    ob=t['source_axes'][other.name]['actual'];vector=independent[other.name]
                else:
                    check(other.name=='g5t2048','Different previous source')
                    ob=f;vector=terms['shell_gradient']
                other.bind_signed(xx,1000*ob['shell_J'],vector,{k:ob[k] for k in PARTS})
                return dict(parent=t['endpoint_sha256'],gradient=raw(vector))
            report.update(original_endpoint=t['endpoint_sha256'],previous_2048=f,initial_4096=v[2],
                gradient_4096=raw(g),source='g5t4096',allowed_total=1931,operator=fresh.operator_identity,
                stage='original measured 4096 variation restored',old_face=t['face'],initial_replay_traversals=high.traversals-n)
            path=a.out/'actual_4096_held_correction.json';save(path,report)
            result=solve(a.out/'peak_field',fresh,high,v,(x,d),origin,model,guard,build,t['face'],
                         [(3,2048,16),(5,2048,32)],seed_axis)
            report.update(stage=result['stage'],final=result['final'],endpoint=result['endpoint_sha256'],
                adjacent_equilibria=compare_values(f,result['final']),
                opening_N=result['final']['finger_N'],travel_mm=result['final']['finger_travel_mm'],
                upper_Nm=result['final']['upper_drive_torque_Nm'],lower_Nm=result['final']['lower_drive_torque_Nm'])
            if 'face' in result:
                report.update(face=result['face'],adjacent_faces=difference(t['face']['envelope'],result['face']['envelope']),
                              same_field_independent_sources=result['source_axes'])
            save(path,report)
        finally:
            if stats is not None:save(a.out/'current_rule_cache.json',stats)
            high.stream.close()
        raise Measured()
    fn=producer.run;body=inspect.getsource(fn)
    for old,new in [("    context['restore'](a,owner)","    pass"),
                    ("    solve=namespace['stationary_field']","    solve=correct_measured_4096")]:
        check(body.count(old)==1,'Changed accepted K36 window replay')
        body=body.replace(old,new)
    scope=dict(fn.__globals__,correct_measured_4096=finish)
    exec(compile(body,inspect.getsourcefile(fn)+'::actual_parent','exec'),scope)
    try:scope['run'](runtime)
    except Measured:pass
    check(report.get('stage') in ('source residual unresolved','accepted source, independent rules and peaks'),
          'Different terminal 4096 status')
    return 0 if report['stage']=='accepted source, independent rules and peaks' else 2


def physical(t,ctrl,high,origin,contract,ptr):
    return (ctrl.operator_identity==t['operator'] and origin==t['origin'] and contract==ptr['model_contract'] and
            ctrl.W.shape==(1935,1929) and ctrl.A.shape==(6,1935) and high.name=='g5t2048' and
            (ctrl.shell.h,ctrl.shell.K,ctrl.shell.M,ctrl.p.end,ctrl.p.gap,ctrl.p.penalty,ctrl.stiffness)==(.2,36,8,'free','compliant',128.,1.) and
            ctrl.p.gtol==2e-5 and ctrl.theta==np.deg2rad(295.))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ('plan','out','cache','grid-dir'):parser.add_argument('--'+k,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True);parser.add_argument('--resume',type=Path);parser.add_argument('--resume-sha256')
    parser.add_argument('--minutes',type=float,default=270.);parser.add_argument('--kernel-cache-mib',type=float,default=14000.)
    parser.add_argument('--tile-rings',type=int,default=4)
    a=parser.parse_args()
    try:raise SystemExit(run(a))
    except Exception as exc:
        import traceback
        a.out.mkdir(parents=True,exist_ok=True);save(a.out/'failure_small.json',dict(type=type(exc).__name__,message=str(exc),traceback=traceback.format_exc()[-3000:]))
        raise
