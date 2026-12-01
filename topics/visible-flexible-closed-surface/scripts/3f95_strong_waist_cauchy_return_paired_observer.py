"""Checkpoint the observed Gram and signed curvature for two actual Cauchy-return fields."""
import argparse
from hashlib import sha256
from importlib import import_module
import json
from pathlib import Path
import numpy as np
S=import_module('3f95_strong_waist_cauchy_return_solve')
O=import_module('3f95_strong_waist_foot_closed_observer')
parent17='17ff3fa312de03b08860ea84d8565be47effcd031951ea97939edacdc0da5472'
parent36='36dfd3406d6301080ed83d44da6d42a51278bec764aafdc4873054bb0c6ef05b'
keys=('gram','curvature','fixed_branch_margin','exact_curvature_budget_debt')


def evaluate(a):
    parent=S.R.build('reaction',a.inputs)
    if parent.physical!=parent36:raise ValueError('expected the registered first nine-phase time displacement')
    f=S.Family(parent,a.field)
    rp=parent.base
    # 36df inherits charts 1..4 exactly through the arclength and radius maps.
    # The outer-only Cartesian overlay also vanishes identically on these four charts.
    while hasattr(rp,'base') and rp.physical!=parent17:rp=rp.base
    if rp.physical!=parent17:raise ValueError('missing original unmodified-chart ancestor')
    nt=19;nr,nu=a.grid
    times=np.linspace(0,np.pi/3,nt);angles=2*np.pi*(np.arange(nu)+.263)/nu
    oldid=[parent17,f.original.metric_id,[89,153,19],S.P.C.D.C.sha(O.__file__)]
    identity=[parent.physical,f.physical,a.grid,nt,S.P.C.D.C.sha(__file__),oldid]
    a.output.mkdir(parents=True,exist_ok=True)
    records=[]
    for j in range(6):
        x=O.rows(f,j,nr)
        if j in (0,5):
            raw=np.r_[f.v,(f.v[1:]+f.v[:-1])/2,f.end+(f.full-f.end)*np.unique(f.design.bs.t)]
            x=np.unique(np.r_[x,1-raw if j==0 else raw])
        for n,h in enumerate(times):
            filename=f'chart-{j}-phase-{n:02d}.json'
            save=a.output/filename
            if save.exists():
                row=json.loads(save.read_text())
                if row['identity']!=identity:raise ValueError('different measured field or grid')
                records.append(row);continue
            if j in (1,2,3,4):
                data=(a.original_rows/filename).read_bytes();r=json.loads(data)
                if r['identity']!=oldid or r['j']!=j or r['phase']!=n:raise ValueError('unbound unchanged-chart result')
                rec=dict(identity=identity,j=j,phase=n,both=[r['values'],r['values']],
                         points=len(O.rows(f,j,89))*153,parent_record=sha256(data).hexdigest())
            else:
                best=[{},{}]
                for r in range(0,len(x),4):
                    xs=x[r:r+4];v=(1-xs if j==0 else xs);active=(f.end<v)&(v<f.full)
                    for k in range(0,len(angles),19):
                        u=angles[k:k+19]
                        g,_,kg=f.original.geometry(j,xs,u)
                        def measure(H):
                            z=parent.six(j,xs,u,float(H))
                            s0=O.measure(z,g)
                            if active.any():
                                mats=f.design.matrices(v[active],u,j)
                                z[:,active]+=np.stack([(m@f.coeff(j,float(H))).reshape(sum(active),len(u),3) for m in mats])
                            return s0,O.measure(z,g)
                        pair=measure(h);initial=pair if n==0 else measure(0.)
                        for side,((q,ev),(_,ev0)) in enumerate(zip(pair,initial)):
                            sign=np.where(ev0.sum(axis=-1)>=0,1.,-1.)
                            sr=np.where(sign>0,ev[...,0],-ev[...,1])
                            for i,value in enumerate((q,np.max(abs(ev),axis=-1),np.where(kg>1e-10,sr,np.inf),
                                        np.where(kg>1e-10,np.maximum(0.,kg/2.7-sr),-np.inf))):
                                cmp=i==2
                                ix=np.unravel_index((np.argmin if cmp else np.argmax)(value),value.shape)
                                y=float(value[ix]);key=keys[i]
                                if np.isfinite(y) and (key not in best[side] or (y<best[side][key][0] if cmp else y>best[side][key][0])):
                                    best[side][key]=[y,[j,float(xs[ix[0]]),float(u[ix[1]]),float(h)]]
                rec=dict(identity=identity,j=j,phase=n,both=best,points=len(x)*nu)
            pending=save.with_suffix('.part');pending.write_text(json.dumps(rec));pending.replace(save);records.append(rec)
            print(json.dumps(dict(chart=j,phase=n,gram=[q['gram'][0] for q in rec['both']])),flush=True)
    out=[]
    for side in range(2):
        out.append({k:(min if k==keys[2] else max)((r['both'][side][k] for r in records if k in r['both'][side]),key=lambda x:x[0]) for k in keys})
    print(json.dumps(dict(stage='complete-independent-paired-observation',records=len(records),identity=identity,
                          points=sum(x['points'] for x in records),both=out)),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('field','original_rows','output'):p.add_argument(name,type=Path)
    p.add_argument('inputs',nargs=5,type=Path)
    p.add_argument('--grid',type=int,nargs=2,default=[25,49])
    evaluate(p.parse_args())
