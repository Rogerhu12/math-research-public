"""Continue the same R937 target with actual closed shapes and independent work/validation grids."""
import argparse
import json
import os
from pathlib import Path
from time import monotonic,monotonic_ns
from fractions import Fraction as Q
import numpy as np
from r885_complete_named_scientific_operands import aid,raw,sha,put
from r937_two_open_hard_collars_and_exact_material_coordinates import IDENT
from r937_actual_fixed_target_and_whole_shell_principal_steps import Tables,space,read,errors,direction,RT,scalar_product
from r937_continuous_registered_spatial_and_rolling_cover import cover


def true_rows(g,q):
    t,p=np.meshgrid(g.t,g.p,indexing='ij')
    Y,_=read(g.labs,q,np.zeros_like(q),t,p)
    a,b=g.pair(Y)
    return np.stack((scalar_product(a,a)-1.,RT*scalar_product(a,b),scalar_product(b,b)-1.),axis=-1).reshape(-1,3)


def audit(g,q,model,cfg):
    R,J,C=model;checks=[]
    for seed in cfg['seeds']:
        d=np.random.default_rng(seed).normal(size=J.shape[-1]);d/=np.linalg.norm(d)
        du=sum((v*z[0] for v,z in zip(d,C,strict=True)));dv=sum((v*z[1] for v,z in zip(d,C,strict=True)))
        Q2=np.stack((scalar_product(du,du),RT*scalar_product(du,dv),scalar_product(dv,dv)),axis=-1).reshape(-1,3)
        d_all=np.r_[np.zeros(3),d];jd=J@d;checks_h=[]
        for step in cfg['fd_steps']:
            l=true_rows(g,q-step*d_all);r=true_rows(g,q+step*d_all)
            drift=np.linalg.norm((r-l)/(2*step)-jd)/max(1.e-14,np.linalg.norm(jd))
            quad=max(np.max(abs(l-(R-step*jd+step*step*Q2))),np.max(abs(r-(R+step*jd+step*step*Q2))))
            checks_h.append(dict(h=step,signed_centered=float(drift),whole_quadratic=float(quad)))
        ok=any(a['signed_centered']<cfg['direction_tolerance'] and a['whole_quadratic']<cfg['quadratic_tolerance']
               for a in checks_h)
        checks.append(dict(seed=seed,passed=ok,scales=checks_h))
    return checks


def feasibility(v):
    return np.array([max(0.,-v['ball']),max(0.,v['k']-1),max(0.,.30*v['D']-v['held'])])


def improves(a,b):
    return all(x['eta']<y['eta'] and x['rms']<y['rms'] and
        np.all(feasibility(x)<=np.maximum(1.e-11,feasibility(y)*(1.+1.e-4))) for x,y in zip(a,b,strict=True))


def run(cfg,out,st,ref,end):
    def save():put(out/'current.json',st)
    for i in range(st['level'],len(cfg['levels'])):
        p=cfg['levels'][i];labs=space(*p['modes'],p['scales'],p['local_modes'])
        if st.get('active')!=i:
            old=dict(zip(map(tuple,st['labels']),st['q'],strict=True))
            st.update(active=i,labels=list(map(list,labs)),q=[old.get(tuple(l),0.) for l in labs],it=0)
            save()
        q=np.array(st['q'],float);gg=[Tables(labs,*s,bool(k),q[:3]) for k,s in enumerate((p['work'],p['ind']))]
        ph=np.linspace(0.,np.pi,p['phases']);R=st['stages'].setdefault(str(i),dict(steps=[],columns=[]))
        for it in range(st['it'],p['steps']+1):
            if monotonic()>=end:
                st['next']=dict(level=i,it=it,operation='two whole frozen-target phase tables',q=aid(q));save();return
            before=[g.close(q,ph) for g in gg]
            R.update(q=q.tolist(),observations=before);save()
            if all(v['eta']<=float(Q(p['tolerance'])) and np.max(feasibility(v))<1.e-11 for v in before):
                if R.get('proof_q')!=aid(q):
                    R['proof']={};R['proof_q']=aid(q)
                cover(st['metric'],labs[3:],q[3:],p['tolerance'],cfg['proof'],ref,R['proof'],save)
                if R['proof'].get('whole_fixed_metric_and_shape') and R['proof']['closed_shell']['geometry_pass']:
                    R['proved']=True
                    if Q(p['tolerance'])<=Q(1,10**6):
                        meshdir=out/('mesh-level-%d'%i);meshdir.mkdir(exist_ok=True)
                        Tables(labs,2,15,False,q[:3]).close(q,np.linspace(0.,np.pi,5),meshdir)
                break
            if it==p['steps']:break
            models=[g.model(q) for g in gg]
            checks=[audit(g,q,m,cfg) for g,m in zip(gg,models,strict=True)]
            proposals,spectrum=direction(models,p['trust'])
            runfile=out/('last-complete-operator-%d.npz'%i)
            np.savez_compressed(runfile,q=q,labels=np.array([json.dumps(v) for v in labs]),spectrum=spectrum,
                work_residual=models[0][0],work_J=models[0][1],independent_residual=models[1][0],independent_J=models[1][1])
            ok=all(c['passed'] for v in checks for c in v)
            R['columns'].append(dict(it=it,q=aid(q),full_singular_spectrum=spectrum.tolist(),
                signed_directions=checks,passed=ok));save()
            if not ok:break
            accepted=False
            for kind,direction0 in proposals:
                d=np.r_[np.zeros(3),direction0]
                for l in cfg['backtrack']:
                    candidate=q+l*d
                    first=[errors(true_rows(g,candidate)) for g in gg]
                    if any(a>=v['eta'] or b>=v['rms'] for (a,b),v in zip(first,before,strict=True)):
                        R['steps'].append(dict(it=it,kind=kind,step=l,q=candidate.tolist(),phase0=first));continue
                    after=[g.close(candidate,ph) for g in gg]
                    good=improves(after,before)
                    R['steps'].append(dict(it=it,kind=kind,step=l,q=candidate.tolist(),closed=after,accepted=good));save()
                    if good:
                        q=candidate;st.update(q=q.tolist(),it=it+1);save();accepted=True;break
                if accepted:break
            if not accepted:break
        R['threshold']=p['tolerance'];st.update(level=i+1,active=None);save()
    st['complete']=True;st['next']=None
    levels=[st['stages'][str(i)] for i in range(len(cfg['levels']))]
    es=[max(a['eta'] for a in v['observations']) for v in levels]
    coords=[]
    for p,s in zip(cfg['levels'],levels,strict=True):
        labs=space(*p['modes'],p['scales'],p['local_modes'])
        coords.append([(l,v) for l,v in zip(labs,s['q'],strict=True) if v!=0.])
    st['convergence_at_one_material']=bool(all(v.get('proved',False) for v in levels) and
        all(a>b for a,b in zip(es[:-1],es[1:],strict=True)) and
        all(a!=b for a,b in zip(coords[:-1],coords[1:],strict=True)) and
        es[-1]<=float(Q(cfg['levels'][-1]['tolerance'])))
    save()


def main():
    p=argparse.ArgumentParser();p.add_argument('parameters',type=Path);p.add_argument('output',type=Path)
    p.add_argument('--resume',type=Path);a=p.parse_args();cfg=json.loads(a.parameters.read_bytes())
    a.output.mkdir(exist_ok=True,parents=True);native=Path(cfg['original_geometry_path']).read_bytes()
    if sha(native)!=cfg['original_geometry_sha256']:raise ValueError('different public R932 source certificate')
    ref=json.loads(native)
    if not ref['complete'] or ref['ordered_pairs']!=676 or ref.get('error'):raise ValueError('incomplete source certificate')
    f=dict(identity=IDENT,port=['1/80','1/400','1/640'],angular_rule=[[str(Q(i,8)),'1/8'] for i in range(8)],
        fixed_from='zero physical shape with two exact open collars and meridian replacement')
    ident=sha(raw([IDENT,f,cfg]))
    st=json.loads(a.resume.read_bytes()) if a.resume else dict(identity=ident,metric=f,labels=[],q=[],active=None,
        level=0,it=0,complete=False,next=None,stages={})
    if st['identity']!=ident or st['metric']!=f:raise ValueError('different target or refinement program')
    begin=monotonic_ns();error=None
    try:run(cfg,a.output,st,dict(selected=ref['selected']),monotonic()+cfg['seconds'])
    except Exception as exc:error=type(exc).__name__+': '+str(exc);raise
    finally:
        put(a.output/'current.json',st)
        summary=dict(identity=ident,run=os.environ.get('GITHUB_RUN_ID'),commit=os.environ.get('GITHUB_SHA'),
            error=error,complete=st['complete'],next=st['next'],time_ns=monotonic_ns()-begin,
            stages=[dict(level=k,operators=len(v['columns']),trials=len(v['steps']),
                accepted=sum(bool(row.get('accepted')) for row in v['steps']),
                final_eta=[z['eta'] for z in v.get('observations',[])],proved=v.get('proved',False))
                    for k,v in st['stages'].items()],
            strict_convergence=st.get('convergence_at_one_material',False),
            current_sha256=sha((a.output/'current.json').read_bytes()))
        put(a.output/'summary.json',summary);print(json.dumps(summary,separators=(',',':')),flush=True)


if __name__=='__main__':main()
