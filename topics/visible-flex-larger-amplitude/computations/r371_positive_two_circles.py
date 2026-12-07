"""Compare the R371-driven positive disk with the hard Cauchy shoulder on two positive circles.

s_a is the outer rim of an independent positive cap. For s>s_a both Cartesian
constructions use its identical polynomial intrinsic metric. The earlier
shoulder and cap radial metrics match in r,r_s,K at s_a. Unless a separate
smooth weld is supplied the full piecewise radial metric is C2 at that join.
"""
import argparse,json
import numpy as np
from scipy.integrate import solve_ivp
from r371_true_hard_shoulder import Hyperbolic,L
from r1385_positive_multi import Metric,SpinDisk

def projections(l,mout,n,q,j):
    H=(l+n)/2;a=(l-n)/2
    cc=H-a*np.cos(2*q)-mout*np.sin(2*q);b=-a*np.sin(2*q)+mout*np.cos(2*q)
    cs=2*np.cos(2*np.outer(np.arange(j+2),q))@cc/len(q);cs[0]/=2
    return cs,2*np.sin(2*np.outer(np.arange(1,j+2),q))@b/len(q)

class TwoCircles(Hyperbolic):
    def __init__(self,n,w,k,tail,d,ctrl=None):
        super().__init__(n,[] if ctrl is None else ctrl,w,k,L,tail)
        self.sa=L+w
        rr,p,K=super().jets(self.sa)
        self.g=Metric(rr,p,K)
        self.path=solve_ivp(lambda s,v:[-1/self.g.at(v[0]**2)[0]],(self.sa,self.sa+d),[1.],method="DOP853",rtol=2e-13,atol=2e-15,dense_output=True,max_step=max(d/7,1e-6)).sol
    def jets(self,s):
        if not hasattr(self,'sa') or not hasattr(self,'path') or s<=self.sa:return super().jets(s)
        x=self.path(s)[0];la,p,_,K,*_=self.g.at(x*x);return x*la,p,K

def check(w,k,tail,ds,nq,d,j,nr,save=None):
    m=TwoCircles(nq,w,k,tail,d);q=m.q
    outer=m.run(m.sa,ds,None);yo=m.last.copy()
    if not outer['full']:return dict(failed='outer',outer=outer)
    R,V=yo[:,:2].T;n=1/R;mix=-V/R;l=k*R+V*V/R
    C,B=projections(l,mix,n,q,j)
    cap=SpinDisk(m.g,j,nr);yy=None;step=.125;fraction=0
    while fraction<1:
        trial=min(1,fraction+step)
        try:
            cap.fit(trial*C[2:],yy);yy=cap.val.copy();fraction=trial;step=min(.25,1.4*step)
        except (ArithmeticError,np.linalg.LinAlgError):
            step*=.5
            if step<.002:break
    if fraction<1:return dict(capFraction=fraction,outer=outer)
    Lc,Mc,Nc=cap.fields(1,q);Cc,Bc=projections(Lc,Mc,Nc,q,j)
    sb=m.sa+d;inner=m.run(sb,ds,None);xi=float(m.path(sb)[0])
    if not inner['full']:return dict(capFraction=1,failed='inner',outer=outer,inner=inner)
    yi=m.last.copy();Rl,Vl=yi[:,:2].T;li,mi,ni=cap.fields(xi,q)
    nerr=ni-1/Rl
    cn=2*np.cos(2*np.outer(np.arange(j+2),q))@nerr/nq;cn[0]/=2
    z=dict(r=m.g.R,p=m.g.p,K=k,cutOuter=m.sa,cutInner=sb,capX=xi,outer=outer,inner=inner,
           rimC=C.tolist(),rimB=B.tolist(),c0=Cc[0]-C[0],c2=Cc[1]-C[1],rimBError=(Bc-B).tolist(),
           outerN=float(max(abs(Nc-n))),innerN=float(max(abs(nerr))),innerNCos=cn.tolist(),
           innerMixed=float(max(abs(mi+Vl/Rl))),physicalMeanOuter=float(m.g.R*(Nc-n).mean()))
    if save:
        np.savez(save,q=q,outer=yo,inner=yi,outerRadius=m.g.R,pout=m.g.p,rimK=k,capX=xi,f=C[2:],capShape=yy)
    return z
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--width',type=float,default=.15);p.add_argument('--k',type=float,default=.25)
    p.add_argument('--tail',type=float,default=.012);p.add_argument('--d',type=float,default=.006);p.add_argument('--q',type=int,default=1024)
    p.add_argument('--ds',type=float,default=.00015);p.add_argument('--j',type=int,default=12);p.add_argument('--nr',type=int,default=17);p.add_argument('--save')
    a=p.parse_args();print(json.dumps(check(a.width,a.k,a.tail,a.ds,a.q,a.d,a.j,a.nr,a.save)))
