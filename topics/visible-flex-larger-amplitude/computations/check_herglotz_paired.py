"""Compare entire phase fluxes on two cuts with a single freely registered polar height."""
import argparse
import hashlib
import json
import numpy as np
import macro_positive_pair as pair
from larger_fixed_metric_waist import FixedMetricFront
import larger_fixed_metric_waist as fixed
from check_herglotz_waist import WORD

WARP = [-.745278085730164,-.5699365708771923,-.17149678996974843,.07631170052103879,
        -.012460507578872227,-.20907433441209694,.10527372263206065,.30113808209807535,
        -.15876309303089933,-.21329336208752628,-.13464231894196965,.004131390098409084]

def extend(v, odd):
    sign=-1 if odd else 1
    half=np.r_[v,sign*v[-2:0:-1]]
    return np.r_[half,half]

def coeffs(r,n,m,xu,xt):
    N=len(n)
    hn,hm,hu,ht=np.fft.rfft(np.stack((n,m,xu,xt)),axis=1)[:,2::2]/N
    b=16*np.pi*r*(np.conj(hm)*ht-np.conj(hn)*hu).real
    if N%4==0:b[-1]/=4  # Real Nyquist cosine splits between the continuous +/- modes.
    return b

def main():
    p=argparse.ArgumentParser();p.add_argument('nq',type=int);p.add_argument('steps',type=int);p.add_argument('j',type=int)
    p.add_argument('nr',type=int);p.add_argument('--warp',action='store_true');a=p.parse_args()
    fixed.BASE=np.r_[WORD[:13],0.,0.,WORD[13:]]
    e=WARP if a.warp else np.zeros(12)
    f=FixedMetricFront(e,a.nq)
    Y,sh=f.true_ports(.30/a.steps);g=pair.FreeMetric(f);d=pair.InteriorNormalDisk(g,a.j,a.nr,'m')
    inner=pair.edgeFields(Y[1],f.jets(f.si)[2],f.q)
    pair.fit_to(d,pair.sins(inner[1],a.j))
    x=[1.,np.sqrt(g.ti)]
    world,points,C=pair.develop(d,x,Q=1+a.nq//4,total=110)
    oq=f.q[:1+a.nq//4]
    obs=[];fcoef=[];c0=[];cz=[]
    refz=float(np.mean(Y[0][:1+a.nq//4,4]+world[1.][:,0,2]))
    for y,pw,s in zip(Y,x,(f.so,f.si)):
        r=f.jets(s)[0]
        R,V=y[:,:2].T
        X,U,T,N=y[:,2:].reshape(-1,4,3).transpose(1,0,2)
        bs=coeffs(r,1/R,V/R,np.sum(X*U,axis=1),np.sum(X*T,axis=1))
        ds=coeffs(r,1/R,V/R,U[:,2],T[:,2])
        X,U,T,N=(world[pw]*np.array([1,1,-1])).transpose(1,0,2);U=-U
        l,mc,nc=d.fields(pw,oq)
        n=extend(nc,False);m=extend(-mc,True)
        bc=coeffs(r,n,m,extend(np.sum(X*U,axis=1),False),extend(np.sum(X*T,axis=1),True))
        dz=coeffs(r,n,m,extend(U[:,2],False),extend(T[:,2],True))
        obs.append(dict(s=s,shoulder=bs[:6].tolist(),capAtZero=bc[:6].tolist(),zSlope=dz[:6].tolist(),
                        originSlopeGap=(ds-dz)[:6].tolist(),singleJ1z=float((bs[0]-bc[0])/dz[0]),singleJ2z=float((bs[1]-bc[1])/dz[1])))
        fcoef.append(bs);c0.append(bc);cz.append(dz)
    dif=np.array(fcoef)-np.array(c0);sl=np.array(cz)
    z=float((dif*sl).sum()/(sl*sl).sum())
    err=dif-z*sl; ep=dif-refz*sl
    for o,h,k in zip(obs,err,ep):o.update(projected=h[:6].tolist(),refResidual=k[:6].tolist())
    print(json.dumps(dict(baseSHA256=hashlib.sha256(fixed.BASE.astype('<f8').tobytes()).hexdigest(),warped=a.warp,
        nq=a.nq,steps=a.steps,j=a.j,nr=a.nr,capScaledResidual=d.error,kcap=C,fitZ=z,poseZ=refz,
        residualL2=float(np.linalg.norm(err)),poseResidualL2=float(np.linalg.norm(ep)),both=obs)),flush=True)

if __name__=='__main__':main()
