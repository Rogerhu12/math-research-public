#!/usr/bin/env python3
"""Continue the measured fifth obstruction along three real cubic branches.

Reuse the accepted d=.44 full entry and its measured fourth/fifth trace without
re-running it. The d=.28 and .36 roots come from the archived 908-root resume.
Only new physical cones, intermediate recovery curvature or paths between
these three fixed starting materials are explored. The same exact radial
moment determines T everywhere. Each changed material re-solves its own two
lower scalar conditions before quartic/fifth quantities are evaluated.
"""
import argparse
from contextlib import contextmanager
import hashlib
import json
from pathlib import Path
import time

import numpy as np
from scipy.optimize import brentq
import r938_fourth_complete_polar_shape_and_new_fifth_waist_obstruction as fifth

new=fifth.pair.new
flat=fifth.flat
RESUME='f20a8571d5fb75471fa9ac2d119ba283a2f1c629bca95a58623d5f508e0b92a0'
FIFTH='85d0e022fa96b5f666563947d673db257d802814fa5228231fc95c0616518b54'
OLD_CONE=.023
OLD_BEND=3.9
original_base=new.base


@contextmanager
def physical_material(cone,recovery):
    if not 0<cone<.37 or not 1.7<recovery<4.55: raise ValueError('outside designed positive material ranges')
    def moment(P,v):
        pc,width=original_base(P,v)
        T,h1,hp,shelf,h2,_,eps=width
        d,b,u,_,_,rise=P.T
        dcone=np.full_like(v,cone-OLD_CONE)
        newhp=1.125*(b-u)/recovery
        turn=new.smooth(new.Q)[0]; inc=(np.cos(b[:,None]+(u-b)[:,None]*turn)@new.W)*(newhp-hp)
        dec=dcone*np.cos(d+new.EPS/2)+inc
        main=0*v
        for l,r in zip(new.subdivisions(P,0)[:-1],new.subdivisions(P,0)[1:]):
            x=l[:,None]+(r-l)[:,None]*new.Q
            g=flat.pos(x,4.,rise[:,None],.07,2,1.)[0]
            main+=(r-l)*(np.sin((np.pi/2-v[:,None])*g)@new.W)
        return pc+dcone*np.cos(d+new.EPS/2),(T-dec/main,h1,newhp,shelf,h2,np.full_like(v,cone),eps)
    old=new.base;new.base=moment
    try: yield
    finally: new.base=old


def residual(row,v,tol):
    if not (.018<v<row[1]-.003 and row[2]+.003<row[1]<1.06):
        raise ValueError('left ordered two-turn angle range')
    r=new.exact(row,v,tol)
    return np.array([r['R2'],r['cubic']/1e6]),r


def locate(base,guess,tol):
    row=np.asarray(base,float).copy()
    def fun(y):
        local=row.copy();local[1]=float(y[0]);return residual(local,float(y[1]),tol)[0]
    # Physical new guesses only, with a bounded continuation increment per Newton step.
    t=np.asarray(guess,float).copy(); hist=[]
    for it in range(10):
        f=fun(t);hist.append([*map(float,t),*map(float,f)])
        if np.linalg.norm(f,np.inf)<max(2e-9,8*tol): break
        jac=[]
        for k,h in enumerate((1.5e-6,3e-7)):
            e=np.zeros(2);e[k]=h;jac.append((fun(t+e)-fun(t-e))/(2*h))
        step=np.linalg.solve(np.column_stack(jac),-f);step/=max(1.,abs(step[0])/.06,abs(step[1])/.018)
        found=False
        for gain in (1.,.5,.25,.125,.0625,.03125):
            trial=t+gain*step
            try: score=np.linalg.norm(fun(trial))
            except (ValueError,FloatingPointError): continue
            if score<np.linalg.norm(f): t=trial;found=True;break
        if not found: break
    row[1]=t[0];f,r=residual(row,t[1],tol)
    scale3=1+abs(r['annulus_I'])+abs(r['disk_I'])
    if abs(f[0])/(1+2*abs(r['A2']))>8e-7 or abs(r['cubic'])/scale3>8e-7:
        raise ValueError('true first/cubic lower entrance failed '+str([float(f[0]),float(r['cubic']/scale3)]))
    return row,float(t[1]),hist,r


def solve(pr,base,guess,cone,recovery,fine=False):
    with physical_material(cone,recovery):
        row,v,history,low=locate(base,guess,8e-12 if fine else 6e-10)
        # A high-accuracy two-variable update is only used for an actual final candidate.
        s=fifth.Caps(64 if fine else 36).solve(pr,row,v,3e-12 if fine else 3e-9)
        geom=new.geometry(row[None],np.array([v]),4096 if fine else 768)
    g={k:float(v[0]) for k,v in geom.items()}
    g['curvature_upper']=max(g['curvature_upper'],recovery)
    g['scaled_curvature']=g['D_upper']*g['curvature_upper']/10
    fifth_scale=1+abs(s['fifth_annular'])+abs(s['fifth_disk'])
    return dict(parameters=row.tolist(),beta=v,cone=cone,recovery=recovery,local_updates=history,
        real_spherical_lower=low,quartic_fifth=s,geometry=g,
        I5=s['fifth_Wronskian'],relative_fifth=s['fifth_Wronskian']/fifth_scale,
        numerical_local_geometry_passing=g['scaled_curvature']<1 and g['macro_lower']>.3)


def compatible(a,b):
    x=a['quartic_fifth'];y=b['quartic_fifth']
    return all(x[k]*y[k]>0 for k in ('R4','R8','R10')) and x['lower_state_centre_material']['R6']*y['lower_state_centre_material']['R6']>0


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--two-summary',required=True);ap.add_argument('--fifth-summary',required=True)
    ap.add_argument('--output',default='r938_three_cubic_branches_fifth_continuation.json')
    args=ap.parse_args();clock=time.perf_counter_ns()
    def load(path,sha):
        raw=Path(path).read_bytes()
        if hashlib.sha256(raw).hexdigest()!=sha: raise ValueError('wrong measured scientific input')
        return json.loads(raw)
    ar=load(args.two_summary,RESUME);prev=load(args.fifth_summary,FIFTH)
    roots={round(x['parameters'][0],2):x for x in ar['new_roots'] if x.get('status','').startswith('verified') and x['condition']=='cubic'}
    if set(roots)!={.28,.36,.44}: raise ValueError('expected the actual three cubic materials')
    flat.old.he.geometry('short-wide');pr=flat.old.he.IntegratedProfile(720)
    out=dict(source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),actual_inputs=[RESUME,FIFTH],
             repeated_908_grid=0,repeated_original_fifth_and_local_valley_probes=0,baseline={},paths=[],new_candidates=[])
    def save():
        out['elapsed_ns']=time.perf_counter_ns()-clock;flat.save(args.output,out)
    save()
    R=prev['fixed'][-1]; row=prev['fixed_parameters']
    roots[.44]['parameters']=row;roots[.44]['beta']=prev['fixed_beta']
    out['baseline']['0.44']=dict(parameters=row,beta=prev['fixed_beta'],cone=OLD_CONE,recovery=OLD_BEND,
             quartic_fifth=R,I5=R['fifth_Wronskian'],relative_fifth=R['fifth_Wronskian']/(1+abs(R['fifth_annular'])+abs(R['fifth_disk'])),
             direct_receipt=FIFTH)
    for d in (.28,.36):
        r=roots[d];q=r['parameters'];state=solve(pr,q,[q[1],r['beta']],OLD_CONE,OLD_BEND)
        out['baseline'][str(d)]=state;save()
        print(json.dumps(dict(d=d,first_fifth=state['I5'],new_relative=state['relative_fifth'])),flush=True)
    specs=[]
    for d in (.28,.36,.44):
        ini=out['baseline'][str(d)];q=np.asarray(ini['parameters'])
        for name,cone,bend in (('longer cone',.22,3.9),('shorter cone',.002,3.9),
                      ('slower recovery',.023,2.15),('faster recovery',.023,4.45),
                      ('longer cone and slower recovery',.17,2.7)):
            specs.append((str(d)+' '+name,ini,q,cone,bend))
    for a,b in ((.28,.36),(.36,.44),(.28,.44)):
        specs.append((str(a)+' to '+str(b),out['baseline'][str(a)],np.array(out['baseline'][str(b)]['parameters']),OLD_CONE,OLD_BEND))
    for name,ini,target,cone,bend in specs:
        rq=np.asarray(ini['parameters']);cache={0.:ini}; path=dict(name=name,steps=[],crossings=[]);out['paths'].append(path)
        def at(x,fine=False):
            if not fine and x in cache: return cache[x]
            prior=min(cache,key=lambda t:abs(t-x));last=cache[prior]
            base=(1-x)*rq+x*target;c=OLD_CONE+x*(cone-OLD_CONE);r=OLD_BEND+x*(bend-OLD_BEND)
            guess=np.array([last['parameters'][1],last['beta']])
            past=sorted((t for t in cache if t<prior),reverse=True)
            if past:
                m=past[0];b0=cache[m];g0=np.array([b0['parameters'][1],b0['beta']])
                guess+=np.clip((x-prior)/(prior-m),-1,1)*(guess-g0)
            # A connecting path can land on a branch already measured at an endpoint.
            # Compare its independently relocated two lower conditions before reusing that trace.
            if c==OLD_CONE and r==OLD_BEND:
                for saved in out['baseline'].values():
                    sr=np.asarray(saved['parameters'])
                    if not np.array_equal(np.delete(base,1),np.delete(sr,1)): continue
                    if fine and saved.get('direct_receipt')!=FIFTH: continue
                    with physical_material(c,r):
                        ck,cv,_,_=locate(base,guess,8e-12 if fine else 6e-10)
                    if abs(ck[1]-sr[1])<3e-8 and abs(cv-saved['beta'])<3e-8:
                        if not fine: cache[x]=saved
                        return saved
            state=solve(pr,base,guess,c,r,fine=fine)
            if not fine: cache[x]=state
            return state
        x0=0.
        for x in (.15,.35,.60,.82,1.):
            try: y=at(x)
            except (ValueError,FloatingPointError,np.linalg.LinAlgError) as exc:
                path['steps'].append(dict(x=x,failure=str(exc)));save();break
            path['steps'].append(dict(x=x,state=y));save()
            last=cache[x0]
            if compatible(last,y) and last['I5']*y['I5']<0:
                try:
                    rootx=brentq(lambda z:at(float(z))['I5'],x0,x,xtol=2e-10)
                    coarse=at(rootx); clean=at(rootx,True)
                    def refined(z): return at(float(z),True)['I5']
                    val0=refined(x0);val1=refined(x)
                    if val0*val1<0:
                        rootx=brentq(refined,x0,x,xtol=3e-13);clean=at(rootx,True)
                    path['crossings'].append(dict(bracket=[x0,x],x=rootx,coarse=coarse,fine=clean))
                    out['new_candidates'].append(dict(path=name,x=rootx,state=clean))
                except (ValueError,FloatingPointError,np.linalg.LinAlgError) as exc:
                    path['crossings'].append(dict(bracket=[x0,x],failure=str(exc)))
                save()
            x0=x
        print(json.dumps(dict(path=name,steps=len(path['steps']),crossings=len(path['crossings']),
            last=cache[x0]['I5'])),flush=True)
    out['status']='completed three actual branches and global material continuations';save()


if __name__=='__main__':
    main()
