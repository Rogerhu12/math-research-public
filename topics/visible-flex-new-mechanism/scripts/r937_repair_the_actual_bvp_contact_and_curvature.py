"""Use actual solved R937 coefficients to locate bad curvature/contact, then correct the physical shape."""
import argparse
import hashlib
import io
import json
import os
import zipfile
from pathlib import Path
from types import SimpleNamespace
from time import monotonic_ns
import numpy as np
from scipy.interpolate import BPoly
from scipy.optimize import linprog
from r932_released_two_hard_ports_and_whole_geometry import PORTS
from r937_gauss_codazzi_between_two_complete_hard_circles import Physical
from r937_fit_both_rims_and_replay_the_clamped_world import Original,Mix,ClosedSamples,put,differences
from r937_terminal_strip_as_six_physical_boundary_values import EndCap,TerminalObserver,LEFT,CUT,FAR
from r937_actual_fixed_target_and_whole_shell_principal_steps import read
from r937_two_open_hard_collars_and_exact_material_coordinates import cutoff,product_six
from r859_material_two_jets_with_variations import variable
from r937_curvature_and_two_ordered_contact_derivatives import Shape,Cloud,frozen_values
from r937_solve_the_fixed_metric_on_both_true_collars import improves


def receive(path):
    raw=path.read_bytes()
    if len(raw)!=552225 or hashlib.sha256(raw).hexdigest()!='0da22ff58c9b40b4d8283ae9189318a750949efcba35ef734510ac4deaa6ae50':
        raise ValueError('different solved two-ended artifact')
    with zipfile.ZipFile(io.BytesIO(raw)) as box:
        def member(name):
            matches=[n for n in box.namelist() if n.rsplit('/',1)[-1]==name]
            if len(matches)!=1:raise ValueError('missing or ambiguous '+name)
            return box.read(matches[0])
        summary=member('summary.json')
        if hashlib.sha256(summary).hexdigest()!='3d3bf8e9cfb20e56a611c5e7814950a8b05195daff859447c2f4a732be0c818d':
            raise ValueError('different BVP endpoint')
        S=json.loads(summary);last=S['stages'][-1];stage=member('entire-bvp-state-2.npz')
        if hashlib.sha256(stage).hexdigest()!=last['state_sha256'] or any(r['selected'] is not None for r in S['stages']):
            raise ValueError('unexpected ancestor state')
    with np.load(io.BytesIO(stage),allow_pickle=False) as a:
        t=a['t'];F=object.__new__(Physical);F.S=SimpleNamespace(omega=BPoly(a['signed_shear_controls'],t))
        F.k=a['frequencies'];F.poly=BPoly(a['clamped_hermite_fourier_controls'],t)
    return F,last


class ActualCartesian:
    def __init__(self,st,cap,splice):
        self.labels=list(map(tuple,st['labels']));self.q=np.asarray(st['q'])
        if len(self.labels)!=len(self.q) or tuple(self.labels[:3])!=PORTS or np.any(self.q[:3]) or not np.any(self.q[3:]):
            raise ValueError('invalid actual closed-shell controls')
        self.cap=cap;self.splice=splice;self.w=cap.w;self.cache={}
    def field(self,t,p):
        t,p=np.broadcast_arrays(t,p);key=(t.shape,t.tobytes(),p.tobytes())
        if key in self.cache:return self.cache[key].copy()
        full=read(self.labels,self.q,np.zeros_like(self.q),t,p)[0]
        if self.splice:
            use=t>FAR
            if use.any():
                z=variable(t[use],(1,0,0));h=1.-cutoff((z-FAR)/(CUT-FAR))
                weight=np.stack([np.broadcast_to(h.at(i,0,0),z.value.shape) for i in (0,1,2)],axis=-1)
                ref=self.cap.field(t[use],p[use])
                full[use]=ref+product_six(full[use]-ref,weight)
        self.cache[key]=full.copy()
        return full


def read_current(path):
    raw=path.read_bytes()
    if len(raw)!=35134091 or hashlib.sha256(raw).hexdigest()!='83c0f5d05d5f2561533b8f5c7a5cf60c1733a89dc229bac6131fa4f8c1921494':
        raise ValueError('different original Cartesian artifact')
    with zipfile.ZipFile(io.BytesIO(raw)) as box:
        names=[n for n in box.namelist() if n.rsplit('/',1)[-1]=='current.json']
        if len(names)!=1:raise ValueError('ambiguous Cartesian checkpoint')
        state=box.read(names[0])
        if hashlib.sha256(state).hexdigest()!='2d2771e99d8188d89f03bdea70a34e8846156b50a4e887884777fe88e875e7b1':
            raise ValueError('different original actuated shape')
    st=json.loads(state)
    if not st['complete'] or st['next'] is not None or st['identity']!='d0efd3463a5a1ee577e03da80ac388dbb0c81c00a2258c243d0ccf5ef216ee6f':
        raise ValueError('unexpected Cartesian endpoint')
    last=st['stages']['4']
    if st['q']!=last['q']:raise ValueError('last reported shape differs from checkpoint')
    naccepted=[sum(bool(row.get('accepted')) for row in st['stages'][str(i)]['steps']) for i in range(5)]
    if naccepted!=[4,5,3,0,3]:raise ValueError('different accepted history')
    meta=dict(identity=st['identity'],accepted=naccepted,labels=len(st['labels']),nonzero_shape=sum(1 for q in st['q'][3:] if q!=0.),
              observed=last['observations'],strict_convergence=st['convergence_at_one_material'],
              continuous=[dict(level=i,proved=st['stages'][str(i)].get('proved',False),
                     directed_proof_started='proof' in st['stages'][str(i)]) for i in range(5)])
    return st,meta


def costs(o):
    return [dict(eta=g['eta'],rms=g['rms'],ball=g['ball'],k=g['k'],D=g['D'],held=g['held']) for g in o]


def provenance(F,last,phases):
    trial=next(e for e in last['trials'] if e['scale']==.125)
    F=Mix(Original(),F,.125)
    rows=[]
    for k,grid in enumerate(((2,13),(3,19))):
        g=ClosedSamples(list(PORTS),*grid,bool(k),np.zeros(3))
        rec=[]
        for b,old in zip(phases,trial['replay'][k]['phases'],strict=True):
            z=Cloud(g,F,b);w=z.witness()
            if abs(old['tau_k']-w['curvature_times_tau'])>5.e-8*max(1.,old['tau_k']):
                raise ArithmeticError('restored physical curvature differs from original')
            for original,actual in zip(old['balls'],w['ordered_balls'],strict=True):
                if abs(original['squared_clearance']-actual['clearance'])>2.e-11:
                    raise ArithmeticError('restored original signed ball clearance differs')
            for h in w['ordered_balls']:
                h['original_source']=z.label(old['balls'][0 if h['sign']==-1 else 1]['source'])
                h['original_target']=z.label(old['balls'][0 if h['sign']==-1 else 1]['target'])
            rec.append(w)
        rows.append(rec)
    return rows


def initial_fit(old,f,obs):
    t=np.unique(np.r_[obs.t,np.linspace(LEFT,CUT,49)])
    t,p=np.meshgrid(t,obs.p,indexing='ij');B=f.basis(t,p);change=old.field(t,p)-Original().field(t,p)
    A=np.vstack([B[...,j,:].reshape(-1,f.nscalar)*s for j,s in ((0,1.),(1,.015),(2,.10))])
    y=np.vstack([change[...,j,:].reshape(-1,3)*s for j,s in ((0,1.),(1,.015),(2,.10))])
    return np.linalg.lstsq(np.vstack((A,.01*np.eye(f.nscalar))),np.vstack((y,np.zeros((f.nscalar,3)))),rcond=1e-10)[0]


def linear_step(groups,n,width):
    A=[];rhs=[]
    for tag,val,J in groups:
        if tag=='gram':ep=-np.ones(len(val));b=-val
        else:
            ep=np.zeros(len(val))
            # Compare to current active geometry. Replays use both original raw gates.
            slack=np.maximum(5e-8,np.maximum(0.,val)*(1.+1.e-4))
            b=slack-val
        A.append(np.column_stack([J,ep]));rhs.append(b)
    res=linprog(np.r_[np.zeros(n),1.],A_ub=np.vstack(A),b_ub=np.concatenate(rhs),
                bounds=[(-width,width)]*n+[(0.,None)],method='highs')
    return res.x[:-1] if res.success else None,dict(status=res.message,objective=float(res.fun) if res.success else None)


def optimize(cfg,old,base,out,state):
    f=Shape(base,cfg['radial_cells'],cfg['angular_modes'])
    phases=np.linspace(0.,np.pi,cfg['phases'])
    for k,level in enumerate(cfg['levels']):
        gs=[TerminalObserver(*v,bool(i),f.cap) for i,v in enumerate(level['grids'])]
        for idx in range(level['iterations']):
            before=[g.evaluate(f,phases) for g in gs]
            stage=dict(level=k,iteration=idx,before=costs(before),trials=[],chosen=None)
            state['stages'].append(stage);put(out/'summary.json',state)
            groups=[];contacts=[]
            for grid_index,g in enumerate(gs):
                rows=[]
                for b in phases:
                    cloud=Cloud(g,f,b);rows.append(cloud.witness());linear=cloud.rows(cfg['active_per_sign']);groups.extend(linear)
                    if b==phases[len(phases)//2] and grid_index==1:
                        J=np.vstack([v[2] for v in linear]);checks=[]
                        for seed in (19071,43125):
                            d=np.random.default_rng(seed).normal(size=f.q.shape);d/=np.linalg.norm(d)
                            jd=J@d.ravel();errors=[]
                            for h in (1.e-5,1.e-6,1.e-7):
                                plus=Cloud(g,f.with_q(f.q+h*d),b);minus=Cloud(g,f.with_q(f.q-h*d),b)
                                fd=(frozen_values(cloud,plus)-frozen_values(cloud,minus))/(2*h)
                                a=np.split(fd,np.cumsum([len(v[1]) for v in linear])[:-1])
                                b0=np.split(jd,np.cumsum([len(v[1]) for v in linear])[:-1])
                                errors.append([float(np.linalg.norm(v-z)/max(1.,np.linalg.norm(z))) for v,z in zip(a,b0,strict=True)])
                            checks.append(errors)
                        stage['independent_signed_constraint_derivatives']=checks
                        if any(min(max(v) for v in h)>5e-4 for h in checks):
                            raise ArithmeticError('independent physical constraint directions failed')
                contacts.append(rows)
            stage['contacts_before']=contacts
            dx,stats=linear_step(groups,f.q.size,level['trust']);stage['lp']=stats
            opts=[]
            if dx is not None:opts.append(('full_contact_constrained',dx.reshape(f.q.shape)))
            if k==0 and idx==0:opts.append(('retained_bvp_tangent_fit',initial_fit(old,f,gs[-1])))
            best=None;passed=None
            for method,d in opts:
                for h in cfg['scales']:
                    trial=f.with_q(f.q+h*d)
                    try:
                        after=[g.evaluate(trial,phases) for g in gs]
                        good=improves(after,before)
                        stage['trials'].append(dict(method=method,h=h,passes=bool(good),actual=costs(after),
                                                    failed=differences(after,before)))
                        score=max(g['eta'] for g in after)
                        if good and (best is None or score<best):passed=trial;best=score;stage['chosen']=[method,h]
                    except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
                        stage['trials'].append(dict(method=method,h=h,passes=False,error=str(exc)))
            put(out/'summary.json',state)
            if passed is None:break
            f=passed
            np.savez(out/'current-physical.npz',q=f.q,radial_knots=f.rad.t,angular_modes=f.modes)
    evaluation=[]
    for i,grid in enumerate(cfg['unused_grids']):
        g=TerminalObserver(*grid,bool(i),f.cap);phase=np.linspace(0.,np.pi,2*cfg['phases']-1)
        evaluation.append(dict(score=costs([g.evaluate(f,phase)])[0],contacts=[Cloud(g,f,b).witness() for b in phase]))
    state['final_finer_replay']=evaluation
    np.savez(out/'final-physical.npz',q=f.q,radial_knots=f.rad.t,angular_modes=f.modes)


def main():
    ap=argparse.ArgumentParser();ap.add_argument('parameters',type=Path);ap.add_argument('old',type=Path);ap.add_argument('cartesian',type=Path);ap.add_argument('out',type=Path)
    a=ap.parse_args();cfg=json.loads(a.parameters.read_bytes());a.out.mkdir(parents=True,exist_ok=True)
    state=dict(run=os.getenv('GITHUB_RUN_ID'),prior='46324531147',stages=[],complete=False,whole_continuous_verified=False)
    start=monotonic_ns();err=None
    try:
        st,meta=read_current(a.cartesian);state['prior_cartesian']=meta;put(a.out/'summary.json',state)
        print(json.dumps(dict(actual_cartesian_end={**meta,'observed':costs(meta['observed'])}),separators=(',',':')),flush=True)
        old,last=receive(a.old);state['actual_previous_scale_0125']=provenance(old,last,np.linspace(0.,np.pi,5))
        put(a.out/'summary.json',state)
        brief=[dict(curvature=max(r,key=lambda w:w['curvature_times_tau']),
                    ball=min((dict(phase=r0['phase'],**b) for r0 in r for b in r0['ordered_balls']),key=lambda w:w['clearance']))
               for r in state['actual_previous_scale_0125']]
        print(json.dumps(dict(restored_previous_physical_worst=brief),separators=(',',':')),flush=True)
        for branch,splice in (('actual_unchanged_cartesian',False),('same_cartesian_with_prescribed_upper_strip',True)):
            d=a.out/branch;d.mkdir(exist_ok=True);r=dict(stages=[],complete=False,whole_continuous_verified=False)
            state[branch]=r;base=ActualCartesian(st,EndCap(24),splice)
            optimize(cfg,old,base,d,r);r['complete']=True;put(d/'summary.json',r);put(a.out/'summary.json',state)
        state['complete']=True
    except Exception as exc:err=type(exc).__name__+': '+str(exc);raise
    finally:
        state.update(error=err,elapsed_ns=monotonic_ns()-start);put(a.out/'summary.json',state)
        print(json.dumps(dict(complete=state['complete'],error=err,branches={name:dict(chosen=[z['chosen'] for z in data['stages']],final=[r['score'] for r in data.get('final_finer_replay',[])]) for name,data in state.items() if isinstance(data,dict) and 'stages' in data},continuous_verified=False,
             sha256=hashlib.sha256((a.out/'summary.json').read_bytes()).hexdigest()),separators=(',',':')),flush=True)


if __name__=='__main__':main()
