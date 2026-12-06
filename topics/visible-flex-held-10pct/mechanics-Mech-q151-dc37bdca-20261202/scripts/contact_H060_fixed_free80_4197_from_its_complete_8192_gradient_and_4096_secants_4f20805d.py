"""Correct the held 80-degree field with its complete 8192-angle material gradient."""
import argparse
import inspect
import json
import os
from pathlib import Path
import sys
from zipfile import ZipFile

HERE=Path(__file__).resolve()
PROFILE={'OPENBLAS_CORETYPE':'Zen','OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1',
         'BLIS_NUM_THREADS':'1','MKL_NUM_THREADS':'1',
         'NPY_DISABLE_CPU_FEATURES':'AVX512F,AVX512CD,AVX512_SKX,AVX512_CLX,AVX512_CNL,AVX512_ICL,AVX512_SPR'}
if __name__=='__main__' and any(os.environ.get(k)!=v for k,v in PROFILE.items()):
    os.execve(sys.executable,[sys.executable,str(HERE),*sys.argv[1:]],dict(os.environ,**PROFILE))

import numpy as np
import contact_H060_fixed_free80_signed_4197_source_after_model_freeze_4f20805d as frozen_owner

old=frozen_owner.prior.owner
BASE,check,digest,raw,save=old.BASE,old.check,old.digest,old.raw,old.save
PARENT='df85f269cf3f53d4989ac9526c9a7984c97437eba9b83a9dc2269b89965a68cf'
FIELDS=('membrane_J','bending_J','shell_J','min_area_ratio','quadrature_strain_extrema')

def document(spec):
    path=BASE/spec['path']
    check(not Path(spec['path']).is_absolute() and '..' not in Path(spec['path']).parts and
          path.stat().st_size==spec['bytes'] and digest(path)==spec['sha256'],'Different original '+spec['path'])
    return json.loads(path.read_bytes())

def translated(func,before,after,**names):
    source=inspect.getsource(func)
    check(source.count(before)==1,'Different material owner '+func.__name__)
    scope=dict(func.__globals__,**names)
    exec(compile(source.replace(before,after),str(HERE)+'::'+func.__name__,'exec'),scope)
    return scope[func.__name__]

def restore_checkpoint(a):
    if a.checkpoint is None:return
    from contact_source_path_inputs_4f20805d import member
    from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
    check(digest(a.checkpoint)==a.checkpoint_sha256,'Different correction checkpoint registration')
    reg=json.loads(a.checkpoint.read_bytes())
    manifest,archive=branch_archive(reg,a.grid_dir/'restore_corrector')
    with archive:
        args=manifest['job']['args']
        check(manifest['script_sha256']==digest(HERE) and
              args[args.index('--resume-sha256')+1]==a.resume_sha256 and
              args[args.index('--plan-sha256')+1]==a.plan_sha256,'Different 8192 accepted field owner')
        for key in manifest['outputs']:
            path=Path(key)
            check(not path.is_absolute() and '..' not in path.parts,'Invalid checkpoint path')
            if path.parts[:2]==('field','correct_8192') and path.suffix in ('.json','.npz'):
                dest=a.out/path
                dest.parent.mkdir(parents=True,exist_ok=True)
                dest.write_bytes(member(archive,manifest,key))

def signed_secants(folder,control,rule):
    from contact_H080_3011_true_trials_on_shared_material_tiles_4f20805d import unpack
    result=[]
    seen=[]
    for path in sorted(folder.glob('joint_trials_*/actual_tiles.npz')):
        bank=path.with_name('candidates.npz')
        with np.load(bank,allow_pickle=False) as f:owner=json.loads(f['metadata'].item())['identity']
        with np.load(path,allow_pickle=False) as f:key=json.loads(f['metadata'].item())['identity']
        v,unused=unpack(bank,owner);t,meta=unpack(path,key)
        check(owner['operator']==control.operator_identity and owner['W']==raw(control.W) and
              owner['source']==rule.name=='g5t4096' and key['group']==owner and
              key['source']==rule.stream.rule and key['schedule_length']==len(rule.stream.schedule) and
              len(key['state_sha256'])==len(v['parents'])==len(t['G']) and
              v['vectors'].shape==(len(t['G']),4197) and t['G'].shape[1]==4203,'Different 4096 material secant family')
        usable=meta['done']==key['schedule_length']
        seen.append(dict(root=owner['progress_parent'],completed_tiles=meta['done'],total=key['schedule_length'],family=path.parent.name))
        if not usable:continue
        # Siblings start at the same field, so their previously stored allowed steps subtract directly.
        for parent in np.unique(v['parents']):
            valid=[i for i,p in enumerate(v['parents']) if p==parent and t['valid'][i]]
            if len(valid)<2:continue
            lo,hi=valid[-1],valid[0]
            dv=v['vectors'][hi]-v['vectors'][lo]
            dg=control.W.T@(t['G'][hi]-t['G'][lo])
            result.append((dv,dg))
    return result,seen

def write_state(root,identity,x,d,state,step,rule):
    u,g,_=rule(x)
    target=root/'accepted.npz'
    meta=dict(identity=identity,x=raw(x),d=raw(d),g=raw(g),shell_Nmm=float(u),
              field=state[2],projected=raw(state[1]),step=step)
    temp=target.with_suffix('.tmp')
    with temp.open('wb') as f:
        np.savez_compressed(f,metadata=np.array(json.dumps(meta,allow_nan=False)),x=x,d=d,gradient=g)
    temp.replace(target)
    save(root/'accepted.json',dict(step=step,x=raw(x),d=raw(d),g=raw(g),field=state[2],member=digest(target)))

def accepted(folder,ctrl,high,parent,proof):
    pointer=json.loads((folder/'progress.json').read_bytes())
    terminal=json.loads((folder/'terminal.json').read_bytes())
    path=folder/pointer['file']
    check(digest(path)==proof['physical_field']['endpoint']==pointer['state_sha256'] and
          pointer['observed']==terminal['final']==proof['retained_4096_field'] and
          terminal['source_axes']['g5t8192']==proof['complete_8192_rule'],'Different original measured 8192 gradient')
    with np.load(path,allow_pickle=False) as f:x,d=f['x'].copy(),f['d'].copy()
    record=terminal['source_axes']['g5t8192'];axis=record['actual']
    gradient=record['shell_gradient'];gfile=folder/'independent/g5t8192'/gradient['path']
    check(digest(gfile)==gradient['npz_sha256'],'Different signed 8192 material vector')
    with np.load(gfile,allow_pickle=False) as f:g=f['values'].copy()
    check(raw(g)==gradient['raw_sha256']==proof['current_8192_cursor']['payload'][1] and
          raw(x)==axis['x_sha256'] and raw(d)==axis['d_sha256'] and not np.any(d) and
          axis['operator_identity']==ctrl.operator_identity and g.shape==x.shape==(4203,),'Different 8192 source, pose or fixed pads')
    partial=folder/'independent/g5t8192/current_source_partial.npz'
    cursor=proof['current_8192_cursor']
    check(digest(partial)==cursor['member']['sha256'],'Different completed 8192 source accumulator')
    with np.load(partial,allow_pickle=False) as f:
        sums=f['sums'];peaks=f['peaks'];meta=json.loads(f['metadata'].item())
        check(meta['next_tile']==cursor['next_tile']==cursor['identity']['tiles'] and
              json.loads(meta['identity'])==cursor['identity'] and
              [raw(sums),raw(g),raw(peaks)]==meta['payload']==cursor['payload'],'Different original final sums or gradient')
        energy=float(sums[0]+sums[1])
    check(abs(energy/1000.-axis['shell_J'])<1e-12,'Different true 8192 shell energy')
    high.bind_signed(x,energy,g,{name:axis[name] for name in FIELDS})
    state=ctrl.read(high,x,d)
    check(high.traversals==0 and abs(state[2]['projected_inf']-axis['projected_inf'])<1e-12 and
          max(abs(state[0]/1000-axis['total_potential_J']),abs(state[2]['drive_torque_Nm']-axis['drive_torque_Nm']))<1e-12 and
          np.allclose(state[2]['finger_N'],axis['finger_N'],rtol=0.,atol=1e-10),'Changed initial 8192 equilibrium response')
    frame=proof['physical_field']['frame']
    check(raw(ctrl.A)==frame['A'] and raw(ctrl.W)==frame['W'] and ctrl.W.shape==(4203,4197) and
          ctrl.p.gtol==2e-5 and not ctrl.soft and ctrl.p.end=='free' and parent.name=='g5t4096','Different 4197-direction control')
    return x,d,state

def solve(folder,ctrl,parent,start,seed,origin,contract,guard,build,old_face,axes,proof):
    from contact_H080_3011_true_trials_on_shared_material_tiles_4f20805d import shells,packed,unpack
    from contact_loaded_tangent_4f20805d import assemble_loaded
    from contact_phase_fine_trust_4f20805d import direction
    from contact_F15_held_face_peaks_4f20805d import read_level,envelope
    target=folder/'correct_8192';target.mkdir(exist_ok=True)
    high=build(5,8192,32,0.)
    try:
        x,d,state=accepted(folder,ctrl,high,parent,proof)
        identity=dict(operator=ctrl.operator_identity,A=raw(ctrl.A),W=raw(ctrl.W),H0=raw(ctrl.shell._reference),
            original_x=raw(x),origin=origin,original_gradient=proof['complete_8192_rule']['shell_gradient']['raw_sha256'],
            source=high.stream.rule,source_kernel=proof['current_8192_cursor']['identity']['kernel'])
        check(identity['H0']==json.loads((folder.parent/'reference/frame.json').read_bytes())['checks']['joint_H0_sha256'],
              'Different restored natural matrix')
        accumulate=frozen_owner.prior.scalar_accumulator()
        def actual(candidate,x,d):
            # Use the original scalar summation procedure, including its per-tile four-array checkpoint.
            original_method=high.stream.__dict__.get('evaluate')
            identity=dict(operator=ctrl.operator_identity,origin=origin,final=dict(x_sha256=raw(x),d_sha256=raw(d)))
            try:
                accumulate(candidate,ctrl,identity,high.stream)
                state=ctrl.read(high,x,d)
                return state
            finally:
                if original_method is None:high.stream.__dict__.pop('evaluate',None)
                else:high.stream.evaluate=original_method
        step=0;pointer=target/'accepted.npz'
        if pointer.exists():
            with np.load(pointer,allow_pickle=False) as f:
                m=json.loads(f['metadata'].item());x,d,g=f['x'].copy(),f['d'].copy(),f['gradient'].copy()
            check(m['identity']==identity and (raw(x),raw(d),raw(g))==(m['x'],m['d'],m['g']) and
                  m['field']['source_rule']=='g5t8192','Different accepted 8192 checkpoint')
            high.bind_signed(x,m['shell_Nmm'],g,{k:m['field'][k] for k in FIELDS})
            state=ctrl.read(high,x,d);step=m['step']
            check(raw(state[1])==m['projected'] and abs(state[0]/1000-m['field']['total_potential_J'])<1e-12,
                  'Different saved projected force or energy')
        else:write_state(target,identity,x,d,state,0,high)
        secants,groups=signed_secants(folder,ctrl,parent)
        material=ctrl.W.T@(ctrl.shell._reference@ctrl.W)
        updates=[]
        def add_secant(v,y):
            bv=material@v
            vb=float(v@bv);vy=float(v@y)
            threshold=64*np.finfo(float).eps*np.linalg.norm(v)*np.linalg.norm(y)
            if vb>0 and vy>threshold:
                material[:]+=np.outer(y,y)/vy-np.outer(bv,bv)/vb
                return dict(curvature_Nmm=vy,reference_curvature_Nmm=vb)
            return None
        for v,y in secants:
            used=add_secant(v,y)
            if used:updates.append(used)
        for i in range(step):
            data,_=unpack(target/('accepted_secant_%d.npz'%i),dict(root=identity,index=i))
            add_secant(data['v'],data['shell_gradient_difference'])
        save(target/'search_source.json',dict(parent_groups=groups,positive_secants=updates,
             source='g5t4096',gradient_source='g5t8192',reference=identity['H0'],initial=proof['complete_8192_rule']['actual']))
        for it in range(step,step+12):
            guard()
            if ctrl.allowed(state[2]):break
            key=dict(root=identity,parent_x=raw(x),parent_d=raw(d),projected=raw(state[1]),energy_Nmm=float(state[0]),iteration=it)
            bank=target/('proposal_%d.npz'%it)
            if bank.exists():
                vectors,_=unpack(bank,key);v=vectors['step']
            else:
                C,_,_,active=assemble_loaded(ctrl.cp,x,ctrl.theta,d,ctrl.p.penalty,ctrl.W,spring_stiffness=None,guard=guard)
                C+=material
                v,shift=direction(C,state[1],2.)
                packed(bank,key,dict(step=v),active_set=active['active_set_sha256'],shift=shift)
            old_shell_gradient=high(x)[1].copy()
            ok=False
            for j in range(13):
                guard();alpha=2.**-j
                tx,td=ctrl.trial(x,d,alpha*v)
                candidate=target/('trial_%d_%d'%(it,j))
                try:trial=actual(candidate,tx,td)
                except ValueError as err:
                    if str(err)!='Degenerate or nonfinite fine-rule field':raise
                    trial=None
                cache=dict(relative_path=str((candidate/'independent/g5t8192/current_source_partial.npz').relative_to(target)),
                           tiles=len(high.stream.schedule),x=raw(tx))
                slope=float(state[1]@(alpha*v))
                ok=bool(trial is not None and np.isfinite(trial[1]).all() and trial[2]['proper_pose'] and
                        trial[2]['constraint_residual']<1e-7 and slope<0 and trial[0]<=state[0]+1e-4*slope)
                save(target/('trial_%d_%d.json'%(it,j)),dict(x=raw(tx),d=raw(td),alpha=alpha,slope_Nmm=slope,
                     source_cache=cache,accepted=ok,field=trial[2] if trial else None))
                if ok:
                    delta=ctrl.W.T@(high(tx)[1]-old_shell_gradient)
                    packed(target/('accepted_secant_%d.npz'%it),dict(root=identity,index=it),
                           dict(v=alpha*v,shell_gradient_difference=delta),old_x=raw(x),new_x=raw(tx))
                    add_secant(alpha*v,delta)
                    x,d,state=tx,td,trial;write_state(target,identity,x,d,state,it+1,high)
                    break
            if not ok:break
        report=dict(stationary=ctrl.allowed(state[2]),field=state[2],original=proof['complete_8192_rule']['actual'],
                    iterate_sha256=digest(target/'accepted.npz'),x=raw(x),d=raw(d),source='g5t8192',
                    new_history_nodes=0,new_equilibria=int(ctrl.allowed(state[2])))
        save(target/'response.json',report)
        if report['stationary']:
            _,_,_,_,landmarks=ctrl.cp.value(x,ctrl.theta,d,ctrl.p.penalty)
            for tag,rule in [('g5t4096',parent),('g3t4096',build(3,4096,16,0.))]:
                try:
                    has,_=shells(rule,[x],dict(root=identity,accepted=raw(x),check=tag),target/(tag+'_tiles.npz'),guard)
                    check(has[0],'Degenerate independent source field');r=ctrl.read(rule,x,d)[2]
                    report[tag]=dict(observed=r,stationary=ctrl.allowed(r))
                    save(target/'response.json',report)
                finally:
                    if rule is not parent:rule.stream.close()
            level=read_level(ctrl.shell,[('loaded',origin['index'],{'fingers':landmarks['fingers']},x,d)],*old_face['grid'])[0]
            report['face']=dict(grid=old_face['grid'],extrema=level['extrema'],envelope=envelope(level))
            save(target/'response.json',report)
        return report
    finally:high.stream.close()

def run(a):
    check(digest(Path(frozen_owner.__file__))==PARENT and digest(Path(old.__file__))==frozen_owner.prior.ORIGINAL and
          digest(a.resume)==a.resume_sha256,'Different 4197 source correction owner')
    reg=json.loads(a.resume.read_bytes())
    proof=document(reg['completed_8192'])
    listing=document(reg['original_member_signatures'])
    spec=proof['original_physics'];catalog=listing['members']
    check(listing['archive']==spec and proof['complete_8192_rule']['stationary'] is False and
          proof['complete_8192_rule']['actual']['projected_inf']>2e-5 and
          proof['current_8192_cursor']['remaining']==0 and reg['producer_sha256']==PARENT and
          reg['endpoint_sha256']==proof['physical_field']['endpoint'] and reg['members']=={k:v['sha256'] for k,v in catalog.items()},
          'Different completed independent source or held field')
    restore=translated(old.restore,'digest(__file__)) and','digest(__file__),producer) and',producer=PARENT)
    def unpack_original(request,folder):
        from receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d import archive_download
        check(request==reg,'Different source restoration')
        folder.mkdir(parents=True,exist_ok=True)
        pack=folder/'held_field_4197.zip'
        archive_download(spec,pack)
        archive=ZipFile(pack)
        try:
            files=[f for f in archive.infolist() if not f.is_dir()]
            sizes={f.filename:f.file_size for f in files}
            check(len(sizes)==len(files) and sizes=={k:v['bytes'] for k,v in catalog.items()},'Different original physical files')
            # member() and the restored physical field verify the individual numerical payloads.
            return {'outputs':catalog,'script_sha256':PARENT},archive
        except Exception:
            archive.close();raise
    def restore_all(a):
        restore(a)
        restore_checkpoint(a)
    def correct(folder,ctrl,high,start,seed,origin,contract,guard,build,face,axes):
        return solve(folder,ctrl,high,start,seed,origin,contract,guard,build,face,axes,proof)
    body=inspect.getsource(old.run)
    body=frozen_owner.retain_model_receipt(body)
    body=frozen_owner.prior.adapt(body,'from contact_H060_4197_true_trials_on_shared_material_tiles_4f20805d import stationary_field',
                                  'stationary_field = actual_8192')
    tail=body[body.index('            doc.update(stage=last'):body.index('        finally:',body.index('            doc.update(stage=last'))]
    body=frozen_owner.prior.adapt(body,tail,"            return 0 if last['stationary'] else 2\n")
    env=dict(old.run.__globals__,restore=restore_all,actual_8192=correct)
    exec(compile(body,str(HERE)+'::owned_4197','exec'),env)
    # restore() captures the source transport when it is translated.
    restore.__globals__['branch_archive']=unpack_original
    return env['run'](a)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('plan','cache','grid-dir','out','resume'):
        p.add_argument('--'+k,type=Path,required=True)
    for k in ('plan-sha256','resume-sha256'):p.add_argument('--'+k,required=True)
    p.add_argument('--checkpoint',type=Path);p.add_argument('--checkpoint-sha256')
    p.add_argument('--tile-rings',type=int,default=2);p.add_argument('--kernel-cache-mib',type=float,default=14000.)
    p.add_argument('--minutes',type=float,default=270.)
    args=p.parse_args()
    if bool(args.checkpoint)!=bool(args.checkpoint_sha256):p.error('Incomplete checkpoint registration')
    try:sys.exit(run(args))
    except Exception as exc:
        import traceback
        args.out.mkdir(exist_ok=True,parents=True)
        save(args.out/'failure_small.json',dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-2200:]))
        raise
