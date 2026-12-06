"""Fit complete proper upper poses to actual hard labels, both ordered balls, and stored initial distances."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.optimize import minimize,minimize_scalar
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation
from paths import cap

H=2.0048
R=.4650
EPS=np.sqrt(1.000001/.999999)
DUP=4.649646387697294
def pose(P,N,t,pivot=np.array([0,0,H])):
    Q=Rotation.from_rotvec(t[:3]).as_matrix()
    return (P-pivot)@Q.T+pivot+t[3:],N@Q.T

def tangent_loss(a,L,r):
    a=np.arcsin(np.clip(abs(a),0,1))
    h=np.minimum(a,L/(2*r))
    return r*(h-np.sin(a)+np.sin(a-h))

class Screen:
    def __init__(self,src,t,sample):
        self.t=t;M=src['labels'];P=src['positions'];N=src['normal']
        sel=src['selected'];tar=src['targets']
        static=tar[len(sel):]
        # Preserve each physical latitude and each type of true lower patch.
        a=np.unique(np.r_[np.arange(len(sel))[::sample],0,len(sel)-1])
        j=np.arange(len(static))[::sample]
        self.U=EPS*src['true_upper'][np.ix_(a,len(sel)+j)]
        self.M=M[sel[a]]
        self.X,self.N=cap(self.M[:,1],self.M[:,2],t,H)
        self.X0=P[sel[a]];self.Y=P[static[j]];self.MY=N[static[j]]
        self.tree={k:cKDTree(self.Y+k*R*self.MY) for k in (-1,0,1)}
        self.sel=sel[a];self.stat=static[j]
        # Keep the original 0.4018 lower necessary terminal radius for endpoint tangent bounds.
        self.rt=.4018

    def compute(self,p,allpaths=False,want_d=False):
        P,N=pose(self.X,self.N,p);T=self.Y
        cross=np.inf;arg=None
        for a,b,m in [(1,0,1),(-1,0,1),(0,1,1),(0,-1,1),(1,-1,2),(-1,1,2)]:
            dist,near=self.tree[b].query(P+a*R*N)
            i=np.argmin(dist);margin=dist[i]-m*R
            if margin<cross:cross=margin;arg=[int(self.sel[i]),int(self.stat[near[i]]),a,b]
        peak=-np.inf;worst=None;D=0.
        for lo in range(0,len(P),40):
            sl=slice(lo,min(lo+40,len(P)))
            d=P[sl,None,:]-T[None,:,:];n=np.linalg.norm(d,axis=2)
            D=max(D,float(n.max()))
            L=self.U[sl]
            if allpaths:
                W=d/np.maximum(n[...,None],1e-12)
                cost=n-L+tangent_loss((W*N[sl,None,:]).sum(2),L,self.rt)+tangent_loss((W*self.MY[None,:,:]).sum(2),L,self.rt)
            else:cost=n-L
            i,j=np.unravel_index(np.argmax(cost),cost.shape)
            if cost[i,j]>peak:peak=cost[i,j];worst=[int(self.sel[lo+i]),int(self.stat[j]),float(n[i,j]),float(L[i,j])]
        return float(peak),float(cross),D,worst,arg

def support(x,y,det,niter):
    w=np.full(len(x),1/len(x))
    def fit(w,read=False):
        a=w@x;b=w@y;X=x-a;Y=y-b
        C=(w[:,None]*X).T@Y
        U,sv,V=np.linalg.svd(C)
        sg=det*np.linalg.det(U@V)
        score=np.dot(w,(X*X+Y*Y).sum(1))-2*(sv[0]+sv[1]+sg*sv[2])
        if read:
            U[:,2]*=np.sign(sg)
            return score,((X@U@V-Y)**2).sum(1)
        return score
    best=fit(w);ww=w.copy()
    for it in range(niter):
        score,d=fit(w,True);i=int(d.argmax())
        if d[i]-score < 1e-8:break
        # Away-free Frank-Wolfe on the weighted Procrustes lower bound.
        step=minimize_scalar(lambda h:-fit((1-h)*w+h*(np.arange(len(x))==i)),
            bounds=(0,min(.6,5/(it+5)**.7)),method='bounded',options={'xatol':3e-8})
        w*=1-step.x;w[i]+=step.x
        v=fit(w)
        if v>best:best=v;ww=w.copy()
    return float(np.sqrt(max(0.,best))),ww

def material(screen,p):
    Q,_=pose(screen.X,screen.N,p)
    x=np.vstack((screen.X0,screen.Y));y=np.vstack((Q,screen.Y))
    plus,w=support(x,y,1,52);minus,v=support(x,y,-1,52)
    return [plus,minus],(w,v)

def solve(src,out):
    phases=np.linspace(0,np.pi/2,7)
    rng=np.random.default_rng(51);prev=np.zeros(6);saved=[]
    for i,t in enumerate(phases):
        check=Screen(src,t,1);fast=Screen(src,t,24)
        starts=[prev.copy(),np.zeros(6)]
        for a in (np.pi/2,np.pi):
            for direction in np.eye(3):
                for s in (-1,1):
                    for z in (-.90,-.20,.35):
                        starts.append(np.r_[a*s*direction,0.,0.,z])
        for k in range(65):
            starts.append(np.r_[Rotation.random(random_state=rng).as_rotvec(),
                                rng.uniform(-.65,.65,2),rng.uniform(-1.25,.45)])
        def f(p):
            d,b,D,*_=fast.compute(p,False)
            return max(d,-b)+.007*(max(d,0)+max(-b,0))+.0003*np.dot(p[3:],p[3:])
        starts.sort(key=f)
        opt=[]
        for p0 in starts[:6]:
            z=minimize(f,p0,method='Nelder-Mead',options={'maxiter':155,'xatol':.002,'fatol':.0005,
                'initial_simplex':np.r_[p0[None,:],p0+np.diag([.07,.07,.07,.06,.06,.06])]})
            opt.extend([z.x,p0])
        # Reapply both terminal endpoint directions on a denser true layout before selecting.
        mid=Screen(src,t,6)
        def fm(p):
            d,b,D,*_=mid.compute(p,True)
            return max(d,-b)+.001*np.linalg.norm(p[3:])
        opt.sort(key=fm);best=opt[0]
        if i:
            z=minimize(fm,best,method='Nelder-Mead',options={'maxiter':105,'xatol':.0015,'fatol':.001,
                'initial_simplex':np.r_[best[None,:],best+np.diag([.035,.035,.035,.035,.035,.035])]})
            opt.extend([z.x])
        else:opt.append(np.zeros(6))
        candidates=[]
        for p in opt[:3]+opt[-1:]:
            d,b,D,wp,wb=check.compute(p,True)
            mat,ww=material(mid,p)
            status=dict(parameters=p.tolist(),path_excess=d,ordered_ball_margin=b,
                        diameter_lower=D,marked_lower_both_determinants=mat,binding_path=wp,binding_ball=wb)
            candidates.append((max(d,-b),p,status,ww))
        candidates.sort(key=lambda z:z[0]);_,prev,record,weights=candidates[0]
        P,N=pose(check.X,check.N,prev)
        np.savez_compressed(out/f'free-true-hard-pose-{i}.npz',time=t,parameters=prev,
            X=P,N=N,lower=check.Y,lower_normals=check.MY,upper_labels=check.sel,lower_labels=check.stat,
            procrustes_source=np.r_[mid.sel,mid.stat],det_plus_weights=weights[0],det_minus_weights=weights[1])
        record.update(time=t,index=i,candidates=[v[2].copy() for v in candidates])
        saved.append(record)
        print('REAL_FREE_UPPER_POSE',json.dumps({k:v for k,v in record.items() if k!='candidates'}),flush=True)
        (out/'all-actual-poses.json').write_text(json.dumps(saved,allow_nan=False,indent=2))
if __name__=='__main__':
    out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    with np.load(sys.argv[1]) as z:src={k:z[k] for k in z.files}
    solve(src,out)
