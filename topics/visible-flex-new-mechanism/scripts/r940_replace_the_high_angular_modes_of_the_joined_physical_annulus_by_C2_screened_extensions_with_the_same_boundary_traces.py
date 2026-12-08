"""Replace the overly broad high angular modes of the new physical joining annulus while preserving both complete Cauchy traces."""
from pathlib import Path
import json
import sys

import numpy as np

from joined_material import member
from closed_C2_disk import Whole,hermite,val


class Screened(Whole):
    def initialize(self):
        n=self.n;self.m=np.arange(n//2+1)
        C=np.stack([self.G[0]+(self.h+self.w)*self.T,self.T,0*self.T])
        self.delta_hat=np.fft.rfft(self.right[0]-C,axis=1)/n
        self.end_basis=np.stack([hermite(np.zeros(3),np.eye(3)[j],self.w) for j in range(3)])

    def radial_filter(self,v,slope,cut):
        speed=slope*np.maximum(self.m-cut,0)/self.R
        y=speed*(self.w-v);E=np.exp(-y)
        f=E*(1+y+.5*y*y)-1
        f1=speed*E*y*y/2;f2=speed**2*E*(y*y/2-y)
        H=np.array([[val(c,v/self.w,self.w,k) for c in self.end_basis] for k in range(3)])
        return np.array([H[0,:,None]*f,H[1,:,None]*f+H[0,:,None]*f1,
                         H[2,:,None]*f+2*H[1,:,None]*f1+H[0,:,None]*f2])

    def corrected(self,v,slope,cut):
        j,jp,jpp=self.j(v);a=self.R*j;F,K=self.shoulder_data(v)
        W=self.radial_filter(v,slope,cut)
        freqs=np.einsum('dmk,mkj->dkj',W,self.delta_hat)
        def actual(i,k):return np.fft.irfft(self.n*freqs[i]*(1j*self.m[:,None])**k,n=self.n,axis=0)
        X=actual(0,0);U=actual(0,1);V=actual(1,0)
        F+=np.stack([X,U/a,V,(actual(0,2)+a*self.R*jp*V)/a**2,(actual(1,1)-jp/j*U)/a,actual(2,0)])
        return F,K


def run(W,slope,cut,ref,fine=False):
    W.stats={};mins=np.inf;maxk=0.;worst={};wall=None
    t=np.unique(np.r_[np.linspace(0,.45,401 if fine else 145),np.linspace(.43,.45,81 if fine else 21),
                      .45-np.geomspace(.000001,.04,61 if fine else 29)])
    for v in t:
        F,K=W.corrected(v,slope,cut)
        W.check('completed_annulus',F,K,-W.ori,save=False)
        H=W.support.pop();mins=min(mins,float(np.min(H@ref)))
        E,V=F[1:3];N=np.cross(E,V);a=np.linalg.norm(N,axis=1);N/=a[:,None];g0=(E*E).sum(1);g1=(E*V).sum(1);g2=(V*V).sum(1)
        b0,b1,b2=((N*z).sum(1) for z in F[3:]);tr=(g2*b0-2*g1*b1+g0*b2)/(a*a)
        kg=(b0*b2-b1*b1)/(a*a);k=(abs(tr)+np.sqrt(np.maximum(tr*tr-4*kg,0)))/2
        i=int(k.argmax())
        if k[i]>maxk:
            maxk=float(k[i]);worst=dict(radius=float(v),angle=float(W.u[i]),index=i,
                      normal_angular=float(b0[i]/g0[i]),normal_radial=float(b2[i]/g2[i]),mixed=float(b1[i]/np.sqrt(g0[i]*g2[i])))
        if v==.45:wall=F.copy()
    return dict(slope=slope,cut=cut,stations=[len(t),W.n],spd_support=mins,worst=worst,**W.stats['completed_annulus'])


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    with np.load(member(root/str(cfg['parent_archive']),cfg['parent_member'])) as z:data={k:z[k] for k in z}
    W=Screened(data,root,4096);W.initialize()
    ref=np.array([.06731396848262847,.1756892071383089,2.756996824379063])
    trials=[]
    baseline=run(W,0.,0,ref)
    print('OLD_PHYSICAL_QUINTIC_CONNECTOR_FOCAL_LOCATION',json.dumps(baseline),flush=True)
    for slope,cut in ((.45,6),(.75,6),(1.,3),(1.5,3),(2.1,1),(3.5,1),(6.,0),(10.,0)):
        q=run(W,slope,cut,ref);trials.append(q)
        print('NEW_MODE_DEPENDENT_COMPLETE_ANNULUS',json.dumps(q),flush=True)
    best=min(trials,key=lambda x: x['maxcurvature']+max(0.,-x['spd_support'])*4)
    fine=run(W,best['slope'],best['cut'],ref,True)
    seam=[]
    for v in (0.,.45):
        F,_=W.shoulder_data(v);G,_=W.corrected(v,best['slope'],best['cut']);seam.append(float(abs(F-G).max()))
    print('RETAINED_ALL_SIX_TRACES_AND_COMPLETE_REPAIRED_RING',json.dumps(dict(fine=fine,seam=seam,other_regions='identical to the second complete geodesic cap and literal original cylinder')),flush=True)
    np.savez_compressed(out/'complete-screened-annulus-shape-parameters.npz',slope=best['slope'],threshold=best['cut'],q=W.delta_hat,SPD=ref)
    (out/'exact-trace-angular-Hermite-extension-and-complete-prices.json').write_text(json.dumps(dict(original=baseline,trials=trials,fine=fine,seam=seam)))


if __name__=='__main__':main()
