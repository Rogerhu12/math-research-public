"""Continue the accepted nonzero R937 contact step and recover the actual failed derivative operands."""
import argparse
import hashlib
import io
import json
import os
import zipfile
from pathlib import Path
from time import monotonic_ns
import numpy as np
from scipy.optimize import linprog
from r859_material_two_jets_with_variations import variable
from r937_curvature_and_two_ordered_contact_derivatives import Shape,Cloud
from r937_independent_complex_and_signed_contact_checks import independent_constraints,sample_complex
from r937_exact_time_swept_active_and_stationary_partner_rows import Swept
from r937_repair_the_actual_bvp_contact_and_curvature import read_current,ActualCartesian,costs,put
from r937_terminal_strip_as_six_physical_boundary_values import EndCap,TerminalObserver,CUT
from r937_solve_the_fixed_metric_on_both_true_collars import improves
from r937_fit_both_rims_and_replay_the_clamped_world import Original
from r937_two_open_hard_collars_and_exact_material_coordinates import cutoff,product_six


def recover(path):
    raw=path.read_bytes()
    if len(raw)!=36108 or hashlib.sha256(raw).hexdigest()!='c378495b95fe237d371e856c92bf08d6ab788e651db57ce92527a6328eb2d31b':
        raise ValueError('different completed physical contact job')
    with zipfile.ZipFile(io.BytesIO(raw)) as f:
        def unique(name):
            values=[v for v in f.namelist() if v==name or v.endswith('/'+name)]
            if name=='summary.json':values=[min(values,key=lambda x:x.count('/'))]
            if len(values)!=1:raise ValueError('unexpected original contact layout')
            return f.read(values[0])
        summ=unique('summary.json')
        if hashlib.sha256(summ).hexdigest()!='d87fe7eb48eac4bb55fab093fe8f0dd390b56cfad279ca0c5922adc337bb23c5':raise ValueError('different contact summary')
        st=json.loads(summ);r=st['actual_unchanged_cartesian']
        stored=unique('actual_unchanged_cartesian/final-physical.npz')
        with np.load(io.BytesIO(stored),allow_pickle=False) as a:
            q=a['q'];knots=a['radial_knots'];modes=a['angular_modes']
    if not r['complete'] or [step['chosen'] for step in r['stages']].count(['full_contact_constrained',.03125])!=1 or not np.any(q):
        raise ValueError('missing actual accepted warm increment')
    failed=st['same_cartesian_with_prescribed_upper_strip']['stages'][-1]
    if failed['chosen'] is not None or failed['iteration']!=0 or failed['level']!=0:
        raise ValueError('different pending physical derivative')
    return q,knots,modes,failed,dict(error=st['error'],old_extra=r['final_finer_replay'],old_grid_checks=failed['independent_signed_constraint_derivatives'])


class LongJoin(ActualCartesian):
    def __init__(self,st,cap,start):
        super().__init__(st,cap,False);self.start=start;self.newcache={}
    def field(self,t,p):
        t,p=np.broadcast_arrays(t,p);key=(t.shape,t.tobytes(),p.tobytes())
        if key in self.newcache:return self.newcache[key].copy()
        full=super().field(t,p);where=t>self.start
        if where.any():
            x=t[where];ang=p[where];h=1.-cutoff((variable(x,(1,0,0))-self.start)/(CUT-self.start))
            k=np.stack([np.broadcast_to(h.at(j,0,0),x.shape) for j in (0,1,2)],axis=-1)
            full[where]=self.cap.field(x,ang)+product_six(full[where]-Original().field(x,ang),k)
        self.newcache[key]=full.copy()
        return full


def checks(g,f,b,cloud,linear,seed):
    d=np.random.default_rng(seed).normal(size=f.q.shape);d/=np.linalg.norm(d)
    old=independent_constraints(cloud,g,f,b,d,linear)
    swept=Swept(cloud);rows=swept.rows(24)
    J=np.vstack([j for _,v,j in rows]);h=1.e-24
    z=sample_complex(cloud,g,f.with_q(f.q+1j*h*d),b)
    approx=swept.frozen(z).imag/h;exact=J@d.ravel()
    sep=np.cumsum([len(v) for _,v,j in rows])[:-1]
    errors=[float(np.linalg.norm(a-c)/max(1.,np.linalg.norm(c)))
        for a,c in zip(np.split(approx,sep),np.split(exact,sep),strict=True)]
    return dict(ordinary_physical=old,swept_independent_complex=errors,
                swept_tags=[r[0] for r in rows],passed=bool(old['passed'] and max(errors)<5.e-4))


def options(groups,n,trust):
    out=[];reports=[]
    for penalty in (5.,80.):
        A=[];b=[]
        for tag,val,J in groups:
            ng=len(val);geom=tag!='gram'
            A.append(np.column_stack((J,np.full(ng,0. if geom else -1.),np.full(ng,-1. if geom else 0.))))
            b.append(-val+(1e-7 if geom else 0.))
        opt=linprog(np.r_[np.zeros(n),1.,penalty],A_ub=np.concatenate(A),b_ub=np.concatenate(b),
                    bounds=[(-trust,trust)]*n+[(0.,None)]*2,method='highs')
        reports.append(dict(penalty=penalty,status=opt.message,
                            bounded_linear_gram=float(opt.x[-2]) if opt.success else None,
                            bounded_linear_geometry=float(opt.x[-1]) if opt.success else None))
        if opt.success:out.append((penalty,opt.x[:-2]))
    return out,reports


def measure(f,gs,phase):
    # The original full hard-shell replays and the phase-eliminated tests use the same embedding.
    return [g.evaluate(f,phase) for g in gs],[Swept(Cloud(g,f,0.)).report() for g in gs]


def strict(a,b,u,v):
    return improves(a,b) and all(max(0.,s['k']-1)<=max(1e-11,max(0.,t['k']-1)*(1+1e-4))
        and max(0.,-s['ball'])<=max(1e-11,max(0.,-t['ball'])*(1+1e-4)) for s,t in zip(u,v,strict=True))


def solve(f,cfg,where,r):
    for il,level in enumerate(cfg['levels']):
        gs=[TerminalObserver(*v,bool(i),f.cap) for i,v in enumerate(level['grids'])]
        phase=np.linspace(0.,np.pi,level['phases'])
        for it in range(level['iterations']):
            before,sweep=measure(f,gs,phase)
            row=dict(level=il,it=it,before=costs(before),swept_before=sweep,trials=[],chosen=None)
            r['steps'].append(row);put(where/'summary.json',r);G=[]
            for i,g in enumerate(gs):
                for b in phase:
                    field=Cloud(g,f,b);local=field.rows(cfg['active'])
                    if b==0.:
                        G.extend(Swept(field).rows(cfg['active']))
                    # The prior five-phase geometry rows remain sampled; the new swept rows above protect
                    # all phases of an additional complete set, including both source orders.
                    G.extend(local)
                    if i==len(gs)-1 and b==phase[len(phase)//2]:
                        cert=[checks(g,f,b,field,local,v) for v in (19071,43125)]
                        row['checked']=cert;put(where/'summary.json',r)
                        if not all(v['passed'] for v in cert):raise ArithmeticError('actual finite contact derivative does not pass')
            steps,row['lp']=options(G,f.q.size,level['trust'])
            best=None;chosen=None
            for tag,d in steps:
                for amp in cfg['scales']:
                    new=f.with_q(f.q+amp*d.reshape(f.q.shape))
                    obs,swe=measure(new,gs,phase);passed=strict(obs,before,swe,sweep)
                    row['trials'].append(dict(weight=tag,scale=amp,passed=bool(passed),actual=costs(obs),
                                   swept=[{k:v[k] for k in ('k','D','ball')} for v in swe]))
                    score=max(z['eta'] for z in obs)
                    if passed and (best is None or score<best):chosen=new;row['chosen']=[tag,amp];best=score
            put(where/'summary.json',r)
            if chosen is None:break
            f=chosen
            np.savez(where/'current-swept-physical.npz',q=f.q,radial_knots=f.rad.t,angular_modes=f.modes)
    gs=[TerminalObserver(*v,bool(i),f.cap) for i,v in enumerate(cfg['validation'])]
    a,b=measure(f,gs,np.linspace(0.,np.pi,9))
    r.update(final=costs(a),swept_final=b,complete=True);put(where/'summary.json',r)
    np.savez(where/'final-swept-physical.npz',q=f.q,radial_knots=f.rad.t,angular_modes=f.modes)


def main():
    ap=argparse.ArgumentParser();ap.add_argument('cfg',type=Path);ap.add_argument('original',type=Path)
    ap.add_argument('previous',type=Path);ap.add_argument('output',type=Path);args=ap.parse_args()
    cfg=json.loads(args.cfg.read_bytes());out=args.output;out.mkdir(parents=True,exist_ok=True)
    start=monotonic_ns();log=dict(complete=False,whole_continuous_verified=False,branches={});err=None
    try:
        st,old=read_current(args.original);q,knots,modes,failed,prev=recover(args.previous)
        log['previous']=prev
        cap=EndCap(24);narrow=ActualCartesian(st,cap,True)
        f=Shape(narrow,7,3);g=TerminalObserver(4,23,True,cap);b=np.pi/2
        C=Cloud(g,f,b);z=C.rows(24);test=[checks(g,f,b,C,z,v) for v in (19071,43125)]
        log['recovered_failed_direction']=test;put(out/'summary.json',log)
        print(json.dumps(dict(actual_failed_family=prev['old_grid_checks'],replacement_checks=test),separators=(',',':')),flush=True)
        if not all(a['passed'] for a in test):raise ArithmeticError('restored original failure still unresolved')
        for name,base in [('actual_accepted_full_shape',ActualCartesian(st,cap,False)),
                          ('wide_physical_join_to_exact_2a_data',LongJoin(st,cap,cfg['join_start']))]:
            f=Shape(base,7,3,q)
            if not np.array_equal(knots,f.rad.t) or not np.array_equal(modes,f.modes):raise ValueError('different scalar shape basis')
            d=out/name;d.mkdir(exist_ok=True);r=dict(steps=[],complete=False);log['branches'][name]=r
            solve(f,cfg,d,r);put(out/'summary.json',log)
        log['complete']=True
    except Exception as exc:err=type(exc).__name__+': '+str(exc);raise
    finally:
        log.update(error=err,time_ns=monotonic_ns()-start);put(out/'summary.json',log)
        print(json.dumps(dict(complete=log['complete'],error=err,branches={k:dict(accepted=[s.get('chosen') for s in r['steps']],
             final=r.get('final'),swept=[{k:v[k] for k in ('D','k','ball')} for v in r.get('swept_final',[])]) for k,r in log['branches'].items()},
             summary_sha256=hashlib.sha256((out/'summary.json').read_bytes()).hexdigest()),separators=(',',':')),flush=True)


if __name__=='__main__':main()
