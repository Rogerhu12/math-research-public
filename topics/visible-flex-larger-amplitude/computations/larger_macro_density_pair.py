"""Joint true two-circle shoulder/cap design with all five positive density logits.

The twenty physical controls are the parent eighteen controls with two more
DCT modes inserted at positions 13,14 of its positive-cap density.  All five
logit modes act on the same global positive Bernstein profile, not on separate
angular traces.  All inherited positive sleeve, pole and Cartesian pose rows
remain present.  Design iterations change g; only a frozen-word audit is a
refinement comparison.
"""
import argparse,json,gc
from pathlib import Path
import numpy as np
import macro_positive_pair as parent

OriginalFront=parent.Front
class FullDensityFront(OriginalFront):
    def __init__(self,v,n):
        v=np.asarray(v,dtype=float)
        if len(v)!=20:raise ValueError("expected all twenty physical controls")
        old=np.r_[v[:13],v[15:]]
        super().__init__(old,n)
        self.gctrl=v[10:15].copy()
parent.Front=FullDensityFront

SCALE=np.r_[parent.SCALE[:13],.38,.38,parent.SCALE[13:]]
LOW=np.r_[parent.LOW[:13],-4.,-4.,parent.LOW[13:]]
HIGH=np.r_[parent.HIGH[:13],4.,4.,parent.HIGH[13:]]

def extend(v):
    v=np.asarray(v,dtype=float)
    if len(v)==13:v=np.r_[v,0.,0.,0.,0.,3.5]
    if len(v)==18:v=np.r_[v[:13],0.,0.,v[13:]]
    if len(v)!=20:raise ValueError("input must have 13,18 or20 controls")
    return v

def main(a):
    if a.word:v=extend(json.loads(a.word))
    elif a.start:
        if a.start.endswith('.json'):v=extend(json.loads(Path(a.start).read_text())['v'])
        else:v=extend(np.load(a.start)['v'])
    else:v=extend(parent.BASE)
    def ev(u,old=None,stress=False):
        try:return parent.evaluate(u,a.j,a.nr,a.nq,a.steps,old,stress)
        finally:
            # The inherited class-level LRU holds otherwise dead metric/Front objects.
            # Each evaluation above returns only copied arrays and scalar observations.
            parent.FreeMetric.atpoint.cache_clear()
            gc.collect()
    y,obs,state=ev(v,stress=a.audit);reg=a.reg
    for i in range(a.it+1):
        rec=dict(iter=i,cost=float(y@y),reg=float(reg),v=v.tolist(),**obs)
        print(json.dumps(rec),flush=True)
        if a.out:np.savez(a.out,v=v,val=state,obs=json.dumps(obs))
        if i==a.it:break
        cols=[]
        for k,s in enumerate(SCALE):
            dv=np.zeros(len(v));dv[k]=s*.001
            try:yy,_,_=ev(v+dv,state);cols.append((yy-y)/.001)
            except (ArithmeticError,ValueError,np.linalg.LinAlgError):
                yy,_,_=ev(v-dv,state);cols.append((y-yy)/.001)
        J=np.asarray(cols).T;H=J.T@J;G=J.T@y;ok=False
        for j in range(7):
            step=-np.linalg.solve(H+np.diag(.00003+reg*np.maximum(np.diag(H),.0006)),G)
            step/=max(1.,np.max(abs(step)))
            for scale in [1.,.50,.22,.08]:
                u=np.clip(v+scale*SCALE*step,LOW,HIGH)
                if u[1]>=u[2]-.15:continue
                try:yy,o,w=ev(u,state)
                except (ArithmeticError,ValueError,np.linalg.LinAlgError):continue
                if yy@yy<y@y-1e-10 and o['gap']>.2*o['D0']+.004 and o['Cproduct']<10.12 and o['optical']>o['turnWindowHalf']+.001:
                    v,y,obs,state=u,yy,o,w;ok=True;reg=max(.0003,reg*.66);break
            if ok:break
            reg*=4
        if not ok:
            print(json.dumps(dict(noAcceptedPhysicalChange=True,iter=i)),flush=True);break
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--j',default=5,type=int);p.add_argument('--nr',default=7,type=int)
    p.add_argument('--nq',default=128,type=int);p.add_argument('--steps',default=155,type=int)
    p.add_argument('--word');p.add_argument('--start');p.add_argument('--out')
    p.add_argument('--audit',action='store_true');p.add_argument('--it',default=0,type=int)
    p.add_argument('--reg',default=.02,type=float);main(p.parse_args())
