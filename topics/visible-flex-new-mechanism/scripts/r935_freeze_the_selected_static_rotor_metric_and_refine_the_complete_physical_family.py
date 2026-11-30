"""Co-design an annular embedding and one rotational profile, freeze it, then improve the same metric."""
import argparse
import hashlib
import json
import time
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from r935_free_rotational_profile_on_an_annulus_between_two_actual_planar_ports import Rotor,signature,rotation,stationary
from r935_static_annulus_physical_shell_and_all_relative_cap_angles import Closed,measure


def clean(x):
    if isinstance(x,(np.integer,np.floating,np.bool_)):return x.item()
    if isinstance(x,np.ndarray):return x.tolist()
    raise TypeError(type(x).__name__)


def save(path,x):
    tmp=path.with_suffix('.tmp')
    tmp.write_text(json.dumps(x,default=clean,allow_nan=False,separators=(',',':'))+'\n');tmp.replace(path)


class Ledger:
    def __init__(self):self.counts={};self.ns={};self.origin=time.monotonic();self.cached={}
    def call(self,kind,f):
        start=time.monotonic_ns()
        try:return f()
        finally:
            self.ns[kind]=self.ns.get(kind,0)+time.monotonic_ns()-start
            self.counts[kind]=self.counts.get(kind,0)+1


def merit(v,w):
    return float(np.dot(w,[v['eta'],max(0.,v['k_tau']-1.),
              max(0.,-v['all_angle_squared_ball_min'])/(.1*v['D'])**2,
              max(0.,1-v['registered_lower_over_sampled_D']/.3)]))


def solve(q,batches,R,cfg,w,epoch):
    names=('metric','curvature','ball','material')
    ang=np.tile(np.r_[0,np.repeat(np.arange(1,R.cfg['modes']+1),2)],R.nr)
    unit=np.r_[cfg['pose_trust'],np.repeat(cfg['spatial_trust']/(1+.17*ang),3)]
    n=len(q);S=np.vstack([z[2] for rows in batches for z in rows])*unit
    l=np.array([z[1] for rows in batches for z in rows]);ki=np.array([names.index(z[0]) for rows in batches for z in rows])
    k=len(names);V=np.zeros((len(l),k));V[np.arange(len(l)),ki]=-1
    identity=np.eye(n)
    A=np.block([[S,V,np.zeros((len(l),n))],
                [identity,np.zeros((n,k)),-identity],[-identity,np.zeros((n,k)),-identity],
                [np.zeros((1,n+k)),np.ones((1,n))]])
    b=np.r_[-l,np.zeros(2*n),cfg['step_one_norm']]
    bounds=[(-1.,1.) for _ in q]+[(0.,None)]*(k+n)
    for j,(lo,hi) in enumerate(cfg['pose_ranges']):
        bounds[j]=(max(-1.,(lo-q[j])/unit[j]),min(1.,(hi-q[j])/unit[j]))
    res=linprog(np.r_[np.zeros(n),w,np.full(n,cfg['cost_per_unit'])],A_ub=A,b_ub=b,bounds=bounds,
                method='highs',options={'time_limit':15.})
    out=[];report=dict(lp_status=res.message)
    if res.x is not None:
        out.append(('common extremal metric, curvature, ball and registration cuts',unit*res.x[:n]))
        report['modeled_slacks']=res.x[n:n+k].tolist()
    # A distinct smooth compromise uses rows sampled across the whole annulus as well as the extrema.
    duty=np.asarray(w)[ki]**.5/np.sqrt(np.bincount(ki,minlength=k)[ki])
    y=np.maximum(0.,l)
    M=S*duty[:,None];ridge=cfg['ridge']*(1+.1*(epoch%3))
    result=np.linalg.solve(M.T@M+ridge*ridge*identity,-M.T@(duty*y))
    result=np.clip(result,np.array([v[0] for v in bounds[:n]]),np.array([v[1] for v in bounds[:n]]))
    result/=max(1.,np.sum(abs(result))/cfg['step_one_norm'])
    out.append(('distributed relative Gram and physical least squares',unit*result))
    return out,report


def weld(R,q):
    a,b=R.a,R.b
    p=np.arange(61)*2*np.pi/61
    I=R.field('bridge',np.zeros_like(p),p,q);E=R.field('disk',np.full_like(p,a),p,q)
    # Compare in the same physical radius on both sides.
    I[:,[1,4]]/=R.gap;I[:,3]/=R.gap**2
    O=R.field('bridge',np.ones_like(p),p,q)
    S=stationary('shell',np.zeros_like(p),p,R.cfg);speed=R.cfg['side_arclength']
    O[:,[1,4]]/=R.gap;O[:,3]/=R.gap**2;S[:,[1,4]]/=speed;S[:,3]/=speed**2
    return [float(np.max(abs(I-E))),float(np.max(abs(O-S)))]


def write_mesh(path,shell,q,beta):
    V=shell.evaluate(q,beta)[:shell.mesh_vertices,0];F=shell.faces
    with path.open('w') as f:
        f.write('ply\nformat ascii 1.0\nelement vertex '+str(len(V))+'\nproperty double x\nproperty double y\nproperty double z\nelement face '+str(len(F))+'\nproperty list uchar int vertex_indices\nend_header\n')
        np.savetxt(f,V,fmt='%.15g');np.savetxt(f,F,fmt='3 %d %d %d')


def run(cfg,out):
    out.mkdir(parents=True,exist_ok=True);book=Ledger();R=Rotor(cfg['body'])
    shells=[Closed(R,k) for k in cfg['training']];hold=Closed(R,cfg['validation'])
    phases=np.pi*np.asarray(cfg['phases']);validation=np.pi*np.asarray(cfg['validation_phases'])
    doc=dict(family=cfg['identity'],new_free_profile=True,design=[],reference=None,refinement=[],
             final=None,qualified=False,continuous_qualification=False)
    def checkpoint():
        doc.update(calls=book.counts,exclusive_ns=book.ns);save(out/'summary.json',doc)
    def evaluate(q,ref,shell,kphase,der=False):
        key=(id(shell),tuple(kphase),der,q.tobytes(),None if ref is None else ref.tobytes())
        if key in book.cached:return book.cached[key]
        v=book.call('complete inclinations targets six jets curvature ordered sphere pairs and both rigid components',
                    lambda:measure(shell,q,ref,kphase,cfg,der))
        if len(book.cached)>22:book.cached.clear()
        book.cached[key]=v
        return v
    def advance(q,ref,phase,steps):
        hist=doc[phase]
        for epoch in range(steps):
            if time.monotonic()-book.origin>cfg['seconds']-cfg['final_reserve']:return q
            states=[evaluate(q,ref,x,phases,True) for x in shells]
            obj=np.asarray(cfg['objectives'][epoch%len(cfg['objectives'])]);scores=[merit(v[0],obj) for v in states]
            options,report=book.call('shared physical coefficient LP and distributed relative metric LS',
                    lambda:solve(q,[v[1] for v in states],R,cfg,obj,epoch))
            rec=dict(epoch=epoch,base_controls=q.tolist(),base=[v[0] for v in states],linear=report,trials=[])
            hist.append(rec);success=False
            for mode,dq in options:
                if np.max(abs(dq))<1e-12:continue
                for scale in cfg['steps']:
                    cand=q+scale*dq
                    try:
                        a=[evaluate(cand,ref,x,phases)[0] for x in shells]
                    except (ValueError,np.linalg.LinAlgError,FloatingPointError) as e:
                        rec['trials'].append(dict(method=mode,scale=scale,error=repr(e)));continue
                    after=[merit(v,obj) for v in a]
                    improve=all(f<t-cfg['minimum_drop'] for f,t in zip(after,scores))
                    improve=improve and all(v['duplicates']==0 for v in a)
                    if ref is not None:
                        improve=improve and all(v['eta']<=max(.999*t[0]['eta'],1e-6) for v,t in zip(a,states))
                    rec['trials'].append(dict(method=mode,scale=scale,scope=a,merit=after,accepted=bool(improve)))
                    if improve:
                        q=cand;rec['accepted_controls']=q.tolist();success=True;break
                if success:break
            checkpoint()
            print('FREE_ROTOR_STEP',phase,epoch,success,[tuple(v[0][k] for k in ('eta','k_tau','all_angle_squared_ball_min','registered_lower_over_sampled_D')) for v in states],flush=True)
            if not success:break
        return q
    seeds=[]
    for pose in cfg['seeds']:
        q=R.seed(pose)
        try:
            vals=[evaluate(q,None,x,phases)[0] for x in shells]
        except (ValueError,FloatingPointError,np.linalg.LinAlgError) as e:
            seeds.append(dict(pose=pose,error=repr(e)));continue
        seeds.append(dict(pose=pose,q=q.tolist(),physical=vals,
                     score=max(merit(v,cfg['seed_weights']) for v in vals)))
    valid=[x for x in seeds if 'score' in x and all(v['duplicates']==0 for v in x['physical'])]
    doc['seeds']=seeds;checkpoint()
    if not valid:raise ValueError('no regular initial free-profile rotor')
    start=min(valid,key=lambda z:z['score']);q=np.asarray(start['q']);q=advance(q,None,'design',cfg['design_steps'])
    frozen=q.copy()
    descriptor=dict(convention='angular mean of the two actual Cartesian tangents in (normalized physical radius, radians); flat rigid disk, true static outer cap',body=cfg['body'],coefficients_hex=[float(v).hex() for v in frozen])
    target=signature(descriptor);doc['reference']=dict(sha256=target,descriptor=descriptor)
    checkpoint();print('FREE_ROTOR_FROZEN_TARGET',target,'q',q[:4],flush=True)
    q=advance(q,frozen,'refinement',cfg['refinement_steps'])
    v=evaluate(q,frozen,hold,validation)[0]
    seams=book.call('two open physical port comparisons in common radial coordinates',lambda:weld(R,q))
    radial=np.linspace(0.,1.,cfg['saved_radial_count'])
    M=book.call('evaluate the same retained fixed metric and its three radial coefficient functions',lambda:R.frozen(radial,frozen))
    doc['final']=dict(controls=q.tolist(),target=target,independent=v,seams=seams,sampled_profile=[radial.tolist(),M.tolist()],
       accepted_design=sum('accepted_controls' in x for x in doc['design']),accepted_fixed_metric=sum('accepted_controls' in x for x in doc['refinement']),
       actual_full_curvature_coverage=False,positive_image_separation_conditional_on_embeddedness=abs(np.sin(q[0]))>0,
       exact_angular_invariance_of_target=True,constant_reference_during_final_refinement=True)
    for j,beta in enumerate([0.,np.pi/2,np.pi]):
        book.call('write actual closed physical mesh',lambda j=j,beta=beta:write_mesh(out/('phase-'+str(j)+'.ply'),hold,q,beta))
    checkpoint();print('FREE_ROTOR_COMPLETE',target,doc['final']['accepted_design'],doc['final']['accepted_fixed_metric'],
             v,seams,sum(book.counts.values()),sum(book.ns.values()),flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--config',type=Path,required=True)
    ap.add_argument('--output',type=Path,required=True);opt=ap.parse_args()
    run(json.loads(opt.config.read_text()),opt.output)
