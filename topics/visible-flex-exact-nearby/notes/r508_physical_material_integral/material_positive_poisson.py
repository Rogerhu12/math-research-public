"""Directed material L2 bounds for true natural positive-cap Poisson extensions."""
import argparse
import json
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball,Scalar,root_table,ballstack,dot_matrix
from verified_finite_cap_trial import metric,scalar_at
from r508_material_taylor import Taylor

def hi(b):return float(np.nextafter(np.max(b.hull()[1]),np.inf))
def lo(b):return float(np.nextafter(np.min(b.hull()[0]),-np.inf))
def pos(x):return max(0.,float(x))
def exp(b):return Taylor.const(b).exp().rng()
def intersect(b,lower,upper):
    l,r=b.hull();l=np.maximum(l,lower);r=np.minimum(r,upper)
    if np.any(l>r):raise ValueError('global scalar bound conflicts with cell')
    return Ball.endpoints(l,r)

class FullAngular:
    def __init__(self,Z,N):
        co,si=root_table(N)
        def widen(x,d):
            return Ball(x.c,x.r+np.asarray(d)*(1+8e-15)+2e-15)
        # pi < 3.142, nearest grid point distance <= pi/N in y
        self.N=N;self.Z=Z;self.last=None
        k=np.arange(Z.jets.shape[1])[:,None];ix=k*np.arange(N)[None,:]%N
        C=widen(Ball(co.c[ix],co.r[ix]),3.142*k/N)
        S=widen(Ball(si.c[ix],si.r[ix]),3.142*k/N)
        ca=widen(co,3.142/N);sa=widen(si,3.142/N)
        a=Ball(.43);J=3*(1+a*a+2*a*ca)/(1-a*a)
        Jy=-6*a*sa/(1-a*a);Jyy=-6*a*ca/(1-a*a)
        d1=-S*k;d2=-C*(k*k);d3=S*(k**3)
        self.b=[C,d1*J,d2*J*J+d1*Jy*J,
                d3*J*J*J+d2*3*J*J*Jy+d1*J*(Jy*Jy+J*Jyy)]
        self.bubbles=self.project(ballstack([Z.ca,Z.cb]))
    def project(self,cf):return tuple(dot_matrix(cf,v) for v in self.b)
    def base(self,i):
        if i!=self.last:
            v,p,_,cf=self.Z.data(i)
            self.current=self.project(ballstack([v,p]+cf));self.last=i
        return self.current

def run(data,clock,side,N=512):
    rows=sorted((json.loads(l) for l in clock.read_text().splitlines()),key=lambda v:v['l'])
    if any(a['r']!=b['l'] for a,b in zip(rows,rows[1:])):raise ValueError('metric gap')
    Z=Scalar(data/'meta.json',data/'jets.bin');F=FullAngular(Z,N)
    root=Ball([4.671418214845624,6.230920331077978][side],3e-15)
    orient=2*side-1;seam=root+orient*Ball(1.25)
    l0,l1=(lo(seam),hi(root)) if not side else (lo(root),hi(seam))
    left=np.array([p['l'] for p in rows]);knots=np.unique(np.r_[l0,l1,
        Z.times[(Z.times>l0)&(Z.times<l1)],left[(left>l0)&(left<l1)]])
    if l0<left[0] or l1>rows[-1]['r']:raise ValueError('clock scope')
    SL=[];A0=0.;lsup=[];AM=[]
    for l,r in zip(knots[:-1],knots[1:]):
        j=left.searchsorted(l,'right')-1;i=Z.times.searchsorted(l,'right')-1
        if r>Z.times[i+1] or r>rows[j]['r']:raise ValueError('uncut seam')
        u,k,w=metric(rows[j],l,r);J=w*w
        v,va,vaa,_,p,pa,_,q=scalar_at(F,i,l,r,side)
        S=(q-u*p)/J-1;C=(vaa+u*p)/J-1;Wt=2*v-(p*p+va*va)/J
        # R542 complete q_m jet envelope, absolute physical units.
        Sr=intersect(S.rng()+Ball(0.,1.00601e-9),-8.153,.00000006)
        Cr=intersect(C.rng()+Ball(0.,1.00601e-9),-7.526,-.38822)
        Wr=intersect(Wt.rng()+Ball(0.,7.013e-11),.63156,4.425)
        Pr=p.rng()+Ball(0.,2.048e-11*hi(w.rng())+1e-23)
        drift=orient*(u.rng()*(Sr/Cr-1)+Pr/Cr*(2*(k/J).rng()+Ball(0.,3*2.013e-8)/Wr))
        mass=-Cr/(Wr*Wr.sqrt());Amin=lo(mass);Amax=hi(mass)
        if l<=hi(root) and r>=lo(root):A0=max(A0,Amax)
        SL.append((l,r));lsup.append(hi(drift));AM.append(Amin)
    if not (0<A0<16):raise ValueError('turn mass')
    itr=range(len(SL)) if side else range(len(SL)-1,-1,-1)
    accumulated=Ball(0.); maxH=0.;maxA=0.;resistance=Ball(0.);labels=[]
    for j in itr:
        l,r=SL[j];width=Ball(r)-Ball(l)
        # Integrate positive parts so the tiny root bracket can be enlarged safely.
        accumulated=accumulated+width*pos(lsup[j])
        t=max(hi((Ball(l)-root)*orient),hi((Ball(r)-root)*orient),0.)
        # f(t)/f(0) <= min(exp(z_e t),1/min f_e)
        fr=min(hi(exp(Ball(t)*[1.276,3.043][side])),[2.49,4.30][side])
        supmass=Ball(A0)*fr*fr*exp(accumulated)
        H=(supmass/Ball(AM[j])).sqrt();maxH=max(maxH,hi(H));maxA=max(maxA,hi(supmass))
        # Integrate a demonstrably interior fixed subinterval, discarding the tiny end extensions.
        inside=(min(l,r)>hi(root) and max(l,r)<lo(seam)) if side else (min(l,r)>hi(seam) and max(l,r)<lo(root))
        if inside:resistance+=width/supmass
        labels.append([t,hi(H),hi(supmass)])
    if lo(resistance)<=0:raise ValueError('missing cutoff support')
    cut=resistance.recip().sqrt()
    return dict(side=side,angularCells=N,closedRadial=len(SL),rootMass=A0,
        positiveLog=hi(accumulated),naturalPoissonL2=maxH,naturalMass=maxA,
        cutoffEnergy=hi(cut),zeroTraceRawL2Lift=hi(cut*([.047797,.036196][side]/(1-[.047797,.036196][side]))*(1+2e-14)),
        cells=labels)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('data',type=Path);p.add_argument('metric',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--side',type=int,required=True);p.add_argument('--angular',type=int,default=512)
    a=p.parse_args();v=run(a.data,a.metric,a.side,a.angular);a.out.write_text(json.dumps(v)+'\n')
    v.pop('cells');print(json.dumps(v),flush=True)
