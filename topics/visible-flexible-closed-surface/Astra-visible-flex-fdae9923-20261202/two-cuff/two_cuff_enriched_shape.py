"""Keep all native/source waves and add two polarizations of genuinely higher angular modes."""
import argparse
import json
from collections import defaultdict
from functools import lru_cache
import numpy as np
from scipy.optimize import linprog
from two_cuff_contact import spectral
from two_cuff_fixed_shape import FixedProblem, meshes, digest
from two_cuff_forms import terms
from two_cuff_physical import rot
from two_cuff_source_basis import SourceField

def modes(m):
    return [(n,c,p) for n in range(6,m+1) for p in range(2) for c in range(3)]

@lru_cache(maxsize=128)
def extra_waves(m,ut):
    u=np.array(ut);angs=[[],[],[]]
    for n,c,p in modes(m):
        sine=(c==1)^(p==1);a=2*n*u
        f=np.zeros((len(u),3));w=f.copy()
        f[:,c]=np.sin(a) if sine else np.cos(a)
        w[:,c]=2*n*(np.cos(a) if sine else -np.sin(a))
        for out,v in zip(angs,(f,w+rot(f),-4*n*n*f+2*rot(w)+rot(rot(f)))):out.append(v)
    return tuple(np.stack(v,axis=2) for v in angs)

class RichField(SourceField):
    def __init__(self,j,m,y,u,L,width,b):
        super().__init__(j,5,y,u,L,width,b)
        if m==5:return
        old=self.nc;ch=[k[1:] for k in self.keys[:old]]+modes(m)
        self.keys=[(q,*k) for q in range(j) for k in ch]
        new=extra_waves(m,tuple(u));col=len(ch)-old
        self.base=[np.c_[a[:,:old],np.zeros((len(y),col)),a[:,old:]] for a in self.base]
        self.ang=tuple(np.concatenate((a[:,:,:old],b,a[:,:,old:]),axis=2) for a,b in zip(self.ang,new));self.nc=len(ch)

class RichProblem(FixedProblem):
    def batch(self,x,y,u,jac):
        model=RichField(*self.shape,y,u,*self.geom);mom=self.metric(tuple(y))
        if jac:
            model.jacobian();zero=np.zeros((len(y),1,len(x)))
            r,J,_=terms(model,x,True,1.,(1.,1.,1.),(mom,[zero]*5))
            v=r.reshape(-1,7);J=J.reshape(-1,7,len(x));gram,dg=spectral(v,J)
            idx=np.argmax(v[:,5:7],axis=1)+5
            return [dg,J[:,3],np.sign(v[:,3,None])*J[:,3],J[np.arange(len(v)),idx],-J[:,3]]
        _,s,t,ss,st,tt=model.fields(x);dot=lambda a,b:np.sum(a*b,axis=2)
        n=np.cross(s,t);det=dot(n,n);n/=np.sqrt(det)[:,:,None]
        E,F,G=dot(s,s),dot(s,t),dot(t,t);A,B,C=dot(n,ss),dot(n,st),dot(n,tt)
        K=(A*C-B*B)/det;h=(G*A-2*F*B+E*C)/(2*det)
        gap=np.sqrt(np.maximum(0,h*h-K));focal=np.abs(h)+gap
        e,g,ep,gp,gpp=mom;kg=-gpp/(2*e*g)+gp*gp/(4*e*g*g)+ep*gp/(4*e*e*g)
        a=E/e-1;c=G/g-1;gram=abs(a+c)/2+np.hypot((a-c)/2,F/np.sqrt(e*g))
        sig=np.where(y<.2,1.,-1.)[:,None];pos=kg>1e-5
        wrong=(gap-sig*h).max(1)>1e-5
        return [gram,K,abs(K-kg),focal,np.where(pos,-K,-1e3)],(int(pos.sum()),int(np.sum(pos[:,0]&wrong)))

def scan(problem,x,grids,keep,block=18):
    group=[{} for _ in range(5)];observations=[]
    for yy,uu in grids:
        peak=np.full(5,-np.inf);positive=wrong=0
        # Extremal actual ray within each physical angular sector on each circle.
        parts=np.array_split(np.arange(len(uu)),min(30,len(uu)))
        for y in np.array_split(yy,(len(yy)+block-1)//block):
            vals,counts=problem.batch(x,y,uu,False);positive+=counts[0];wrong+=counts[1]
            for k,v in enumerate(vals):
                if k==1:
                    i=np.arange(len(y));hi=v.argmax(1);lo=v.argmin(1);s=.5*(v[i,hi]-v[i,lo]);peak[k]=max(peak[k],s.max())
                    if keep:
                        for r in range(len(y)):
                            pt=(float(s[r]),float(y[r]),float(uu[hi[r]]),float(uu[lo[r]]))
                            slot=int(y[r]*240)
                            if slot not in group[k] or pt>group[k][slot]:group[k][slot]=pt
                    continue
                peak[k]=max(peak[k],v.max())
                if not keep:continue
                # Keep top (latitude,azimuth) cells, not thousands of repeated rays at the largest peak.
                for ids in parts:
                    loc=np.argmax(v[:,ids],axis=1);idx=ids[loc]
                    for r,i in enumerate(idx):
                        pt=(float(v[r,i]),float(y[r]),float(uu[i]),-1.)
                        slot=(int(y[r]*150),int(uu[i]*22))
                        if slot not in group[k] or pt>group[k][slot]:group[k][slot]=pt
        observations.append((peak.tolist(),positive,wrong))
    contacts=[]
    for k,d in enumerate(group):
        contacts.extend((k,*pt) for pt in sorted(d.values(),reverse=True)[:keep] if k!=4 or pt[0]>-1)
    return np.max([q[0] for q in observations],axis=0),observations,contacts

def run(a):
    data=np.load(a.parent);oldkeys=data['keys'];j,m=oldkeys[:,:2].max(0);j=max(j+1,a.radial);m=max(m,a.angular)
    p=RichProblem(a.source,a.target,(j,m));geom=p.geom;key=RichField(j,m,np.array([.33]),np.array([.54]),*geom).keys
    src=dict(zip(map(tuple,oldkeys),data['coeff']));x=np.array([src.get(k,0.) for k in key]);keys=np.array(key);grids=meshes(True)
    y=np.array([.01,.31,.51,.79,.99]);u=(np.arange(31)+.37)*np.pi/31
    oj,om=oldkeys[:,:2].max(0);old=RichField(oj+1,om,y,u,*geom);new=RichField(j,m,y,u,*geom)
    nesting=max(np.max(np.abs(l-r)) for l,r in zip(old.fields(data['coeff']),new.fields(x)))
    print('nested',len(x),digest(x),'physical_6jets',nesting,'metric',digest(p.x0),digest(p.v),flush=True)
    for step in range(a.steps):
        base,obs,contacts=scan(p,x,grids,a.keep);by=defaultdict(list)
        print('origin',step,base.tolist(),'wrong',sum(o[2] for o in obs),flush=True)
        for k,v,y,u,w in contacts:by[y].append((k,v,u,w))
        A=[];rhs=[];offset=np.array([0.,0.,0.,a.goal])
        for y,ls in by.items():
            us=np.unique([s for _,_,u,w in ls for s in (u,w) if s>=0]);rows=p.batch(x,np.array([y]),us,True)
            for k,v,u,w in ls:
                g=rows[k][np.searchsorted(us,u)]
                if k==1:g=.5*(g-rows[k][np.searchsorted(us,w)])
                if k==4:A.append(np.r_[g,0.]);rhs.append(a.sign_tol-v)
                else:
                    scale=base[k]-offset[k];A.append(np.r_[g/scale,-1.]);rhs.append((offset[k]-v)/scale)
        d=a.trust/(1+keys[:,0]/5+keys[:,1]/5)
        lp=linprog(np.r_[np.zeros(len(x)),1.],A_ub=A,b_ub=rhs,bounds=list(zip(-d,d))+[(0,None)],method='highs')
        if not lp.success:print('LP',lp.message,flush=True);break
        print('linear',step+1,len(A),lp.fun,flush=True)
        found=False
        for alpha in 2.**(-np.arange(13)):
            cand=x+alpha*lp.x[:-1];peak,ob,_=scan(p,cand,grids,0)
            if (peak[:4]<base[:4]).all() and all(s[2]<=t[2] for s,t in zip(ob,obs)):
                x=cand;found=True
                np.savez(a.output,keys=keys,coeff=x,length=geom[0],width=geom[1],b=geom[2])
                print('accepted',step+1,alpha,peak.tolist(),[q[2] for q in ob],digest(x),
                      'new_coeff_norm',np.linalg.norm(x[keys[:,1]>5]),flush=True);break
        if not found:print('unaccepted',step+1,peak.tolist(),flush=True);break
    peak,obs,_=scan(p,x,grids,0)
    print(json.dumps(dict(sha=digest(x),metrics=peak.tolist(),grids=obs)),flush=True)

if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('--source',default='active456.npz');a.add_argument('--target',default='target_fixed.npz')
    a.add_argument('--parent',default='focal684.npz');a.add_argument('--output',default='rich900.npz')
    a.add_argument('--radial',type=int,default=18);a.add_argument('--angular',type=int,default=7);a.add_argument('--keep',type=int,default=120)
    a.add_argument('--steps',type=int,default=3);a.add_argument('--goal',type=float,default=2.65);a.add_argument('--trust',type=float,default=.0005)
    a.add_argument('--sign-tol',type=float,default=3e-7);run(a.parse_args())
