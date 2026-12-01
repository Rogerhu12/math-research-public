"""Rebuild a physical shooting trial into a single coordinate archive and join the exact R433 front."""
import argparse,hashlib,importlib.util,json
from pathlib import Path
import numpy as np
from scipy.interpolate import BPoly

sp=importlib.util.spec_from_file_location('shoot',Path(__file__).with_name('3f95_short_waist_physical_meridian_shooting.py'))
M=importlib.util.module_from_spec(sp);sp.loader.exec_module(M)
F=M.F

def export(s,x,front,width,out):
    G,end,score,field,A=s.jets(x);_,_,_,S,target,_,_,_=field
    r=np.stack((S[:,:,:3,3],S[:,:,:3,0],A),axis=1)
    degree=s.front_degree
    co=np.fft.rfft(r,axis=2)[:,:,:degree+1]/len(s.u);co=co[::-1].copy()
    q=s.q[::-1].copy()
    actual=np.zeros_like(co[0]);actual[0]=np.fft.rfft(target[:,:3,3],axis=0)[:degree+1]/len(s.u)
    actual[1,0,2]=-1.;actual[2]=co[0,2];actual[2,:,2]=0
    delta=actual-co[0];w=width*q[-1]
    window=BPoly.from_derivatives([0,w],[delta,np.zeros_like(delta)])
    sel=q<w
    for j in range(3):co[sel,j]+=window(q[sel],j)
    co[0]=actual
    with np.load(front,allow_pickle=False) as f:rim=f['coef'][0].copy()
    a,_,_,_,ev=F.H.metric(s.body,5,[s.v0]);rim[2]=(rim[2]-ev[0]/(2*a[0]**2)*rim[1])/a[0]**2;rim[1]/=a[0]
    co[-1]=rim
    np.savez(out,q=q,coef=co,front=F.digest(front),target='R395-original-angular-mean-and-original-inner-marks')
    return score


if __name__=='__main__':
    a=argparse.ArgumentParser()
    for name in ('parent','front','forms','controls','out'):a.add_argument(name,type=Path)
    a.add_argument('--expected',required=True);a.add_argument('--panels',type=int,default=72);a.add_argument('--angles',type=int,default=576)
    a.add_argument('--width',type=float,default=.6);a.add_argument('--spans',type=int,default=12);a.add_argument('--modes',type=int,default=7)
    a.add_argument('--radial',type=int,default=61);a.add_argument('--angular',type=int,default=139);a.add_argument('--phases',type=int,default=5)
    o=a.parse_args()
    with np.load(o.parent,allow_pickle=False) as f:
        co=f['c'].copy()
        if F.H.C.F.R.sha(co)!=o.expected:raise ValueError('reference')
        body=F.H.C.F.Outer(int(f['spans']),co)
    src=(F.digest(o.front),F.digest(o.forms),o.expected,o.modes,o.spans)
    with np.load(o.controls,allow_pickle=False) as f:
        if str(f['src'])!=str(src):raise ValueError('physical ancestry')
        x=f['p'].copy()
    model=M.Shooting(body,o.front,o.forms,o.panels,o.angles,o.modes,o.spans,1.)
    raw=export(model,x,o.front,o.width,o.out)
    closed=F.Closed(body,o.out,o.front,1.,0.)
    closed.six=closed.xjets
    rows=F.W.Whole.observe(closed,o.radial,o.angular,np.linspace(0,np.pi/3,o.phases))
    print(json.dumps(dict(actual=F.digest(o.out),opening=F.digest(o.front),controls=F.digest(o.controls),unclamped=raw,
                    gram=max(q['error'] for q in rows),K=max(q['curvature'] for q in rows),worst=max(rows,key=lambda q:q['error']),rows=rows)),flush=True)
