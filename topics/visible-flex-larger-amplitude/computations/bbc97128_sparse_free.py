"""Fit the D2 closed Cartesian surface with a free flat polar plane and one material anchor."""
import argparse
import json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline
from scipy.linalg import qr
from scipy.sparse.linalg import spsolve
from bbc97128_world_metric import Bridge
from bbc97128_free_polar_audit import Raw, audit

class Model:
    def __init__(self,K,J,L,tstar,angle,amp,nu,radial,settings):
        if nu%4 or K<2 or J<3:raise ValueError('bad Fourier or radial dimensions')
        self.k,self.j,self.l,self.tw,self.nu=K,J,L,tstar,nu
        self.rows=[];self.next=0;n=J+3
        knots=np.r_[np.zeros(4),np.arange(1,J)/J,np.ones(4)]
        self.B=BSpline(knots,np.eye(n),3)
        for c in range(3):
            for k in range(int(c==1),K+1):
                if k%2!=int(c>0):continue
                free=[1]+list(range(3,n-3)) if c==0 else [0]+list(range(2,n-3))
                A=np.zeros((n,len(free)));p0=np.zeros(n)
                for j,i in enumerate(free):A[i,j]=1
                if c==0:A[2,0]=3
                else:A[1,0]=1
                if (c==0 and k==0) or (c>0 and k==1):
                    v=np.zeros(n);v[-3:]=1;A=np.column_stack((A,v))
                rd=(L if c==1 else -L) if c>0 and k==1 else 0.
                p0[-2]=-rd/(3*J);p0[-3]=-rd/J
                ids=np.arange(self.next,self.next+A.shape[1]);self.next+=len(ids)
                self.rows.append((c,k,A,p0,ids))
        self.anchor=np.zeros((2,self.next));offset=0.;B=self.B(tstar)
        cs,sn=np.cos(angle),np.sin(angle)
        for c,k,A,p0,ids in self.rows:
            w=cs*(1-np.cos(k*np.pi/2)) if c==0 else sn*(np.sin(k*np.pi/2) if c==1 else 1.)
            self.anchor[0,ids]=w*(B@A);offset+=w*(B@p0)
            if c>0 and k==1:self.anchor[1,ids[-1]]=1
        self.rhs=np.array((amp-offset,0.))
        piv=qr(self.anchor,mode='economic',pivoting=True)[2][:2]
        self.kept=kk=np.setdiff1d(np.arange(self.next),piv)
        self.xp=np.zeros(self.next);self.xp[piv]=np.linalg.solve(self.anchor[:,piv],self.rhs)
        T=sparse.lil_matrix((self.next,len(kk)));T[kk,np.arange(len(kk))]=1
        T[piv,:]=-np.linalg.solve(self.anchor[:,piv],self.anchor[:,kk]);self.T=T.tocsr()
        self.peak=settings.get('peak',0.);self.u=np.arange(nu)*2*np.pi/nu
        self.active=np.arange(nu//4+1);self.w=np.full(len(self.active),2.);self.w[[0,-1]]=np.sqrt(2)
        self.grid=np.linspace(0,1,radial*J+1);self.settings=settings
        self.rings=None if settings.get('stream',False) else [self.ring(t,settings) for t in self.grid]
    def iterate_rings(self):
        if self.rings is not None:return iter(self.rings)
        return (self.ring(t,self.settings) for t in self.grid)
    def ring(self,t,settings):
        b=Bridge();b.nt=1;b.nu=self.nu
        for key,value in settings.items():setattr(b,key,value)
        slots=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)];B=np.array([self.B(t,i)/self.l**i for i in range(3)])
        b.base=np.zeros((6,3,self.nu));mats=[[[] for _ in slots] for _ in range(3)];ids=[[],[],[]]
        for c,k,A,p0,glob in self.rows:
            R=B@A;active=np.flatnonzero(np.max(abs(R),axis=0)>1e-12)
            ids[c].extend(glob[active]);fn=np.sin if c==1 else np.cos
            for i,(a,d) in enumerate(slots):
                u=k**d*fn(k*self.u+d*np.pi/2);b.base[i,c]+=(B[a]@p0)*u
                mats[c][i].append(u[:,None]*R[a,active])
        b.b=[np.array([np.column_stack(x) for x in group]) for group in mats]
        b.nc=[len(i) for i in ids];b.ob=np.zeros(3);b.OM=[np.zeros(sz) for sz in b.nc];b.proj=[v[0] for v in b.b]
        b.basedisp=b.base[0];return b,np.concatenate([np.asarray(v,dtype=np.intp) for v in ids])
    def initial(self,raw):
        t=np.linspace(0,1,3*self.j+2);B=self.B(t);old=raw.sp(t);x=np.zeros(self.next)
        for c,k,A,p0,idx in self.rows:
            vals=old[:,c,k] if k<=raw.k else np.zeros(len(t))
            x[idx]=np.linalg.lstsq(B@A,vals-B@p0,rcond=1e-12)[0]
        return x[self.kept]
    def residual(self,z):
        x=self.xp+self.T@z;out=[]
        for b,ids in self.iterate_rings():
            r=b.build(x[ids]).reshape(-1,self.nu)
            if self.peak>0:r[:2]*=np.sqrt(1+(r[:2]/self.peak)**2)
            out.append((r[:,self.active]*self.w).ravel())
        return np.concatenate(out)
    def normal(self,z):
        x=self.xp+self.T@z;H=np.zeros((self.next,self.next));g=np.zeros(self.next)
        for b,ids in self.iterate_rings():
            r=b.build(x[ids]).reshape(-1,self.nu);dr=b.build(x[ids],True).reshape(-1,self.nu,len(ids))
            if self.peak>0:
                q=(r[:2]/self.peak)**2;w=np.sqrt(1+q);dr[:2]*=((1+2*q)/w)[:,:,None];r[:2]*=w
            dr=(dr[:,self.active,:]*self.w[:,None]).reshape(-1,len(ids));r=(r[:,self.active]*self.w).ravel()
            H[np.ix_(ids,ids)]+=dr.T@dr;g[ids]+=dr.T@r
        return (self.T.T@sparse.csr_matrix(H)@self.T).tocsc(),self.T.T@g
    def write(self,z,file):
        x=self.xp+self.T@z;rows=[];end={};scale=2**45
        for c,k,A,p0,ids in self.rows:
            v=A@x[ids]+p0;cf=[Q(round(a*scale),scale) for a in v];rd=Q(0);rc=Q(0)
            if c==0 and k==0:end[0]=cf[-1];rc=end[0]
            if c>0 and k==1:
                if c==1:end[1]=-cf[-1]
                rd=Q(str(self.l))*(1 if c==1 else -1);rc=end[1]*(-1 if c==1 else 1)
            if c==0:cf[0]=Q(0);cf[2]=3*cf[1]
            else:cf[1]=cf[0]
            cf[-1]=rc;cf[-2]=rc-rd/(3*self.j);cf[-3]=3*cf[-2]-2*rc
            rows.append(dict(component=c,frequency=k,coefficients=list(map(str,cf))))
        d=dict(radial_intervals=self.j,angular_order=self.k,meridian_scale=str(self.l),pole_x=str(end[0]),
               flat_radius=str(end[1]),arclength_clock=True,witness_t=str(Q(self.tw).limit_denominator(10000)),rows=rows)
        Path(file).write_text(json.dumps(d,separators=(',',':'))+'\n')

def optimize(b,z,count,file):
    damping=1e-3;res=b.residual(z);cost=.5*np.dot(res,res)
    for i in range(count):
        H,grad=b.normal(z);scale=np.maximum(H.diagonal(),1e-5);done=False
        for retry in range(9):
            dx=spsolve(H+sparse.diags(damping*scale,format='csc'),-grad)
            trial=b.residual(z+dx);new=.5*np.dot(trial,trial)
            if np.isfinite(new) and new<cost:
                z+=dx;res=trial;old=cost;cost=new;damping=max(1e-9,damping*.5);done=True;break
            damping*=5
        if i%10==0 or i==count-1:
            print(json.dumps(dict(it=i,cost=cost,damping=damping,gradient=float(np.max(abs(grad))),parameters=len(z))),flush=True)
            b.write(z,file)
        if not done or old-cost<1e-16*max(1,cost):break
    b.write(z,file)
    return z

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('source');p.add_argument('out')
    for name,v in [('k',18),('j',16),('rt',3),('steps',60)]:p.add_argument('--'+name,type=int,default=v)
    p.add_argument('--nu',type=int);p.add_argument('--stream',action='store_true')
    for name,v in [('peak',0),('fair',.14),('sw',8),('amp',.512),('angle',1.04),('gauge',.01),('cw',.7),('rk',3.74),('rad',1.269),('rw',6),('support',.258)]:
        p.add_argument('--'+name,type=float,default=v)
    d=p.parse_args();raw=Raw(d.source);nu=d.nu or 4*d.k
    opts=dict(arc=True,rel=True,exactk=True,cw=d.cw,rw=d.rw,kr=d.rk,rb=d.rad,gauge=d.gauge,
              arc_fair=d.fair,ball_weight=8.,mirror_ball=.258,support_weight=d.sw,support=d.support,peak=d.peak,stream=d.stream)
    b=Model(d.k,d.j,raw.l,float(raw.tw),d.angle,d.amp,nu,d.rt,opts);optimize(b,b.initial(raw),d.steps,d.out)
    print(json.dumps(audit(Raw(d.out),6,max(100,8*d.k),False)),flush=True)
