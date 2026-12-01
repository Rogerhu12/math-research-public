"""A material annulus crossing each true curved/flat join, with both angular and radial freedoms."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy import sparse

p=importlib.util.spec_from_file_location('paired',Path(__file__).with_name('3f95_strong_waist_rich_projective_paired_positions.py'))
P=importlib.util.module_from_spec(p);p.loader.exec_module(P)
R=P.R;G=R.P.G;H=P.B.C.W.H
dot=R.dot

class Family:
    def __init__(self,base,c,ks,spans,lo,hi):
        self.previous=base;self.original=base.original;self.native=self.original;self.m=base.m
        self.paired=P.Paired(base);self.c=c;self.ks=ks;self.b=G.Radial(lo,hi,spans)
        if not max(1.02,base.previous.previous.base.cap)<lo<self.m.rf<hi<self.radius(.5)[0]:
            raise ValueError('invalid monotone common annulus')
    def radius(self,v):
        return H.terms(np.asarray(v),self.m.bs[0],1,self.m.rf,self.m.width)[:3]
    def inverse(self,R):
        v=np.clip((R-self.m.rf)/1.04,0.,.5)
        for _ in range(7):
            r,rv,_=self.radius(v);v=np.clip(v-(r-R)/rv,0.,.5)
        r,rv,_=self.radius(v)
        if np.max(abs(r-R))>8e-14 or np.min(rv)<=0:raise ArithmeticError('unpaid numerical inverse of the curved chart')
        return v
    def tensor(self,top):return self.c[int(not top)]
    def basis(self,r,u,h):
        return [self.b.basis(r,k) for k in range(3)],[G.harmonic(u-h,self.ks,k) for k in range(3)]
    def displacement(self,top,r,u,h):
        b,t=self.basis(r,u,h);c=self.tensor(top)
        return np.stack([np.einsum('in,jnk,ak->iaj',b[k],c,t[l],optimize=True) for k,l in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))])
    def bound(self,top):
        c=self.tensor(top);db=self.b.s.derivative()
        dr=np.einsum('ir,brm->bim',db.c[:len(db.t)-db.k-1],c)
        r,t=np.sum(np.max(abs(dr),axis=1),axis=1)
        s,v=np.sum(np.max(abs(c),axis=1)*np.abs(self.ks),axis=1)
        return float((1-r)*(1-v)-s*t) if max(r,v)<1 else -1.
    def base_r(self,top,r,u,h):
        a=np.empty((6,)+r.shape+(3,))
        for cur in (False,True):
            mask=r>self.m.rf if cur else r<=self.m.rf
            if not np.any(mask):continue
            q=r[mask]
            if cur:
                v=self.inverse(q);j=0 if top else 5;x=1-v if top else v
                _,r1,r2=self.radius(v);r1=r1*(-1 if top else 1)
            else:
                j=1 if top else 4;x=(self.m.rf-q)/self.m.flat if top else (q-1)/self.m.flat
                r1=np.full_like(x,self.m.flat*(-1 if top else 1));r2=np.zeros_like(x)
            y=self.paired.six(j,x,u[mask],h)
            y[1]/=r1[:,None];y[3]=(y[3]-y[1]*r2[:,None])/r1[:,None]**2;y[4]/=r1[:,None]
            a[:,mask]=y
        return a
    def evaluate_r(self,top,r,u,h):
        d=self.displacement(top,r,u,h)
        rr=r[:,None]+d[0,...,0];aa=u[None,:]+d[0,...,1]
        z=self.base_r(top,rr,aa,h)
        Q=d.copy();Q[1,...,0]+=1;Q[2,...,1]+=1
        tangent=np.stack((z[1],z[2]),-2)
        first=lambda J:np.einsum('...i,...ij->...j',J,tangent)
        def second(l,q,lc):
            return first(lc)+(l[...,0]*q[...,0])[...,None]*z[3]+(l[...,0]*q[...,1]+l[...,1]*q[...,0])[...,None]*z[4]+(l[...,1]*q[...,1])[...,None]*z[5]
        dx,du=Q[1:3]
        y=np.stack((z[0],first(dx),first(du),second(dx,dx,Q[3]),second(dx,du,Q[4]),second(du,du,Q[5])))
        return y,z,Q
    def six(self,j,x,u,h=0.):
        x=np.atleast_1d(np.asarray(x,float));u=np.atleast_1d(np.asarray(u,float))
        base=self.previous.six(j,x,u,h)
        if j in (2,3):return base
        dat=self.original._data(j,x);r=dat[0]
        mask=(r>self.b.left)&(r<self.b.right)
        if j in (0,5):mask&=((1-x if j==0 else x)<.5)
        if mask.any():
            y,_,_=self.evaluate_r(j<3,r[mask],u,h)
            r1=dat[4][mask,None,None];r2=dat[8][mask,None,None]
            y[3]=y[3]*r1**2+y[1]*r2;y[1]*=r1;y[4]*=r1
            base[:,mask]=y
        return base
    def jets(self,j,x,u,h=0.):return np.moveaxis(self.six(j,x,u,h),0,-2)

def load_family(position,reference,overlay,height,ray,material):
    base=R.load_family(position,reference,overlay,height,ray)
    with np.load(material,allow_pickle=False) as z:
        if str(z['source'])!=R.C.F.sha(Path(__file__)) or str(z['parent'])!=base.physical:raise ValueError('different physical parent/source')
        f=Family(base,z['c'],z['ks'],int(z['spans']),float(z['lo']),float(z['hi']))
    if min(f.bound(True),f.bound(False))<=.4:raise ValueError('material-chart derivative controls do not certify a diffeomorphism')
    f.identity=dict(parent=base.physical,archive=R.C.F.sha(material),target=f.original.metric_id,source=R.C.F.sha(Path(__file__)))
    f.physical=hashlib.sha256(json.dumps(f.identity,sort_keys=True).encode()).hexdigest();return f

class Grid:
    def __init__(self,f,top,n,a,off):
        self.f=f;self.top=top
        self.r=np.unique(np.r_[self.f.b.left+(self.f.b.right-self.f.b.left)*(np.arange(n)+off)/n,self.f.m.rf])
        self.u=2*np.pi*(np.arange(a)+off)/a;self.h=.3*off
        g=np.zeros((len(self.r),a,2,2));self.K=np.zeros((len(self.r),a))
        for cur in (True,False):
            mask=self.r>f.m.rf if cur else self.r<=f.m.rf
            if cur:
                v=f.inverse(self.r[mask]);j=0 if top else 5;x=1-v if top else v;_,r1,_=f.radius(v);r1*=(-1 if top else 1)
            else:
                j=1 if top else 4;x=(f.m.rf-self.r[mask])/f.m.flat if top else (self.r[mask]-1)/f.m.flat
                r1=np.full_like(x,f.m.flat*(-1 if top else 1))
            z,_,k=f.original.geometry(j,x,self.u);z[...,0,:]/=r1[:,None,None];z[...,:,0]/=r1[:,None,None]
            g[mask]=z;self.K[mask]=k
        self.inv=np.linalg.inv(np.linalg.cholesky(g));self.B,self.T=f.basis(self.r,self.u,self.h)
    def start(self):
        y,z,J=self.f.evaluate_r(self.top,self.r,self.u,self.h)
        self.J=J;self.z=z;self.y=y
        self.Y=self.inv@np.stack((y[1],y[2]),-2);self.Q=self.Y@self.Y.swapaxes(-2,-1)-np.eye(2)
        n=np.cross(y[1],y[2]);n/=np.linalg.norm(n,axis=-1)[...,None]
        a,b,c=[dot(n,v) for v in y[3:]]
        II=np.stack((np.stack((a,b),-1),np.stack((b,c),-1)),-2)
        # Orientation relative to increasing native chart x changes by sign(r_x).
        target_sign=np.where(self.r>self.f.m.rf,1.,-1.)*(-1. if self.top else 1.)
        ev=np.linalg.eigvalsh(target_sign[:,None,None,None]*(self.inv@II@self.inv.swapaxes(-2,-1)))
        self.signmargin=float(np.min(np.where(self.K>1e-6,ev[...,0],np.inf)))
        return float(np.max(abs(np.linalg.eigvalsh(self.Q))))
    def price(self,delta,N):
        c=delta.reshape(self.f.tensor(self.top).shape)
        D,Dr,Dt=[np.einsum('ir,ark,jk->ija',self.B[a],c,self.T[b],optimize=True) for a,b in ((0,0),(1,0),(0,1))]
        z=self.z;ar,at=self.J[1:3]
        dirs=np.stack((z[1],z[2]),-2)
        def change(v,dv):
            return np.einsum('...i,...ij->...j',dv,dirs)+(D[...,0]*v[...,0])[...,None]*z[3]+(D[...,0]*v[...,1]+D[...,1]*v[...,0])[...,None]*z[4]+(D[...,1]*v[...,1])[...,None]*z[5]
        lin=self.inv@np.stack((change(ar,Dr),change(at,Dt)),-2)
        Q=self.Q+lin@self.Y.swapaxes(-2,-1)+self.Y@lin.swapaxes(-2,-1)
        E,V=np.linalg.eigh(Q);rank=(E[...,1]>=-E[...,0]).astype(int)
        merit=np.take_along_axis(E,rank[...,None],axis=-1)[...,0]*(2*rank-1)
        rows=[];bb=[];seen=set()
        for idx in np.argsort(-merit,axis=None):
            i,j=np.unravel_index(idx,merit.shape);k=rank[i,j];key=(i//2,int((self.u[j]%(2*np.pi/3))*40),k)
            if key in seen:continue
            seen.add(key);ray=V[i,j,:,k];w=self.inv[i,j].T@ray;v=ray@self.Y[i,j]
            J=w[0]*ar[i,j]+w[1]*at[i,j]
            bases=[self.B[0][i,:,None]*self.T[0][j],w[0]*self.B[1][i,:,None]*self.T[0][j]+w[1]*self.B[0][i,:,None]*self.T[1][j]]
            row=np.stack([(v@(J[0]*z[a,i,j]+J[1]*z[b,i,j]))*bases[0]+(v@z[e,i,j])*bases[1] for e,a,b in ((1,3,4),(2,4,5))])
            sg=2*k-1;rows.append(np.r_[2*sg*row.ravel(),-1.]);bb.append(-sg*float(ray@self.Q[i,j]@ray))
            if len(rows)>=N:break
        return rows,bb,float(merit.max())

def main():
    p=argparse.ArgumentParser()
    for k in ('position','reference','overlay','height','ray','output'):p.add_argument(k,type=Path)
    p.add_argument('--spans',type=int,default=20);p.add_argument('--harmonics',type=int,default=3);p.add_argument('--rad',type=int,default=91);p.add_argument('--angles',type=int,default=55)
    p.add_argument('--steps',type=int,default=5);p.add_argument('--fixture',action='store_true')
    o=p.parse_args();base=R.load_family(o.position,o.reference,o.overlay,o.height,o.ray)
    if o.fixture:print(json.dumps(P.fixture(base)),flush=True)
    ks=np.array([0]+[k for j in range(1,o.harmonics+1) for k in (3*j,-3*j)])
    f=Family(base,np.zeros((2,2,o.spans-1,len(ks))),ks,o.spans,1.071,1.50)
    def save():
        tmp=o.output.with_suffix('.tmp.npz');np.savez(tmp,c=f.c,ks=f.ks,spans=o.spans,lo=f.b.left,hi=f.b.right,parent=base.physical,source=R.C.F.sha(Path(__file__)));tmp.replace(o.output)
    save()
    for top in (True,False):
        c=f.tensor(top);n=c.size
        grids=[Grid(f,top,o.rad+13*i,o.angles+6*i,off) for i,off in enumerate((.219,.703))]
        for step in range(o.steps):
            old=[g.start() for g in grids];oldmargin=min(g.signmargin for g in grids);rows=[];bb=[];dc=np.zeros(n);value=0
            for ex in range(18):
                peaks=[]
                for g in grids:
                    a,b,pk=g.price(dc,80);rows.extend(a);bb.extend(b);peaks.append(pk)
                if ex>2 and max(peaks)<=value*(1+1e-4)+1e-9:break
                result=linprog(np.r_[np.zeros(n),1.],A_ub=sparse.csr_matrix(np.array(rows)),b_ub=bb,
                    bounds=[(-.00065,.00065)]*n+[(0,None)],method='highs',options={'threads':1})
                if not result.success:break
                dc=result.x[:n];value=result.x[-1]
            initial=c.copy();win=False
            for alpha in (1.,.65,.4,.2,.1,.05,.018):
                c[:]=initial+alpha*dc.reshape(c.shape)
                if f.bound(top)<.4:continue
                peaks=[g.start() for g in grids];margin=min(g.signmargin for g in grids)
                if max(peaks)<max(old)*(1-1e-6) and margin>max(0.,min(.001,oldmargin*.7)):
                    win=True;save()
                    print(json.dumps(dict(top=top,step=step+1,alpha=alpha,peaks=peaks,old=old,sign_lower=margin,jacobian_bound=f.bound(top))),flush=True)
                    break
            if not win:c[:]=initial;break
    result=load_family(o.position,o.reference,o.overlay,o.height,o.ray,o.output)
    print(json.dumps(dict(physical=result.physical,identity=result.identity,complete=R.C.observe(result,173,151,9))),flush=True)
if __name__=='__main__':main()
