"""Angle-dependent radial material diffeomorphisms of the complete six-chart cooriented family."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy import sparse

p=importlib.util.spec_from_file_location('ray_family',Path(__file__).with_name('3f95_strong_waist_rich_projective_graph_family.py'))
R=importlib.util.module_from_spec(p);p.loader.exec_module(R)
G=R.P.G
dot=R.dot

class Family:
    def __init__(self,base,coef,modes,spans,vlo,vhi):
        self.previous=base;self.original=base.original;self.native=self.original;self.m=base.m
        self.coef=coef;self.ks=modes;self.spans=spans;self.vlo=vlo;self.vhi=vhi
        self.b={0:G.Radial(1-vhi,1-vlo,spans),5:G.Radial(vlo,vhi,spans)}
    def part(self,j):return self.coef[0 if j==0 else 1]
    def derivatives(self,j,x,u,h):
        c=self.part(j)
        bs=[self.b[j].basis(x,k) for k in range(3)]
        az=[G.harmonic(u-h,self.ks,k) for k in range(3)]
        return [bs[a]@c@az[b].T for a,b in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
    def evaluate(self,j,x,u,h,raw=False):
        x=np.atleast_1d(x);u=np.atleast_1d(u)
        if j not in self.b:
            z=self.previous.six(j,x,u,h)
            return (z,z) if raw else z
        b=self.b[j]
        used=(x>b.left)&(x<b.right)
        z=self.previous.six(j,x,u,h)
        if not used.any():return (z,z) if raw else z
        d,r,t,rr,rt,tt=self.derivatives(j,x[used],u,h);r+=1.
        xi=x[used,None]+d
        # Each column has a single native angular coordinate; all radial material coordinates are exact evaluations.
        original=np.stack([self.previous.six(j,xi[:,k],u[k:k+1],h)[:,:,0] for k in range(len(u))],axis=2)
        p,v,w,a,c,k=original
        r,t,rr,rt,tt=[q[...,None] for q in (r,t,rr,rt,tt)]
        out=np.stack((p,v*r,w+v*t,a*r*r+v*rr,(a*t+c)*r+v*rt,k+2*c*t+a*t*t+v*tt))
        z[:,used]=out
        if not raw:return z
        local=z.copy();local[:,used]=original
        return z,local
    def six(self,j,x,u,h=0.):return self.evaluate(j,x,u,h)
    def jets(self,j,x,u,h=0.):return np.moveaxis(self.six(j,x,u,h),0,-2)
    def derivative_bound(self,j):
        b=self.b[j].s.derivative()
        C=b.c[:len(b.t)-b.k-1]@self.part(j)
        return float(np.sum(np.max(abs(C),axis=0)))

def load_family(position,reference,overlay,polar,ray,material):
    base=R.load_family(position,reference,overlay,polar,ray)
    with np.load(material,allow_pickle=False) as z:
        if str(z['parent'])!=base.physical or str(z['source'])!=R.C.F.sha(Path(__file__)):raise ValueError('different complete base or evaluator')
        f=Family(base,z['coefficients'],z['modes'],int(z['spans']),float(z['vlo']),float(z['vhi']))
    if any(f.derivative_bound(j)>=.8 for j in (0,5)):raise ValueError('material map lacks monotonicity margin')
    f.identity=dict(parent=base.physical,archive=R.C.F.sha(material),target=f.original.metric_id,source=R.C.F.sha(Path(__file__)),
        coefficient=hashlib.sha256(f.coef.tobytes()).hexdigest())
    f.physical=hashlib.sha256(json.dumps(f.identity,sort_keys=True).encode()).hexdigest()
    return f

class Grid:
    def __init__(self,f,j,nr,nu,shift):
        self.j=j;self.f=f;b=f.b[j]
        self.x=b.left+(b.right-b.left)*(np.arange(nr)+shift)/nr
        self.u=2*np.pi*(np.arange(nu)+shift)/nu;self.h=shift*.35
        g=f.original.geometry(j,self.x,self.u)[0]
        self.inv=np.linalg.inv(np.linalg.cholesky(g))
        self.bs=[b.basis(self.x,k) for k in range(2)];self.az=[G.harmonic(self.u-self.h,f.ks,k) for k in range(2)]
    def base(self):
        y,raw=self.f.evaluate(self.j,self.x,self.u,self.h,raw=True)
        self.y,self.raw=y,raw
        self.shift,self.rx,self.t,*_=self.f.derivatives(self.j,self.x,self.u,self.h);self.rx+=1.
        v=np.stack((y[1],y[2]),-2)
        z=self.inv@v
        self.Q=z@z.swapaxes(-2,-1)-np.eye(2)
        return self.Q
    def price(self,delta,max_rows):
        f=self.f
        c=delta.reshape(f.part(self.j).shape)
        b0,b1=self.bs;a0,a1=self.az
        d=b0@c@a0.T;dx=b1@c@a0.T;du=b0@c@a1.T
        px=self.raw[1];pxx=self.raw[3];pxu=self.raw[4]
        vx=pxx*(d*self.rx)[...,None]+px*dx[...,None]
        vu=(pxx*self.t[...,None]+pxu)*d[...,None]+px*du[...,None]
        y=np.stack((self.y[1],self.y[2]),-2);dy=np.stack((vx,vu),-2)
        z=self.inv@y;dz=self.inv@dy
        Q=self.Q+z@dz.swapaxes(-2,-1)+dz@z.swapaxes(-2,-1)
        ev,vec=np.linalg.eigh(Q)
        rank=(ev[...,1]>=-ev[...,0]).astype(int)
        vals=np.take_along_axis(ev,rank[...,None],axis=-1)[...,0]*(2*rank-1)
        order=np.argsort(-vals,axis=None);rows=[];bounds=[];seen=set()
        for index in order:
            i,k=np.unravel_index(index,vals.shape)
            key=(i//2,int((self.u[k]%(2*np.pi/3))*28),rank[i,k])
            if key in seen:continue
            seen.add(key)
            r=vec[i,k,:,rank[i,k]];w=self.inv[i,k].T@r
            t=w[0]*self.y[1,i,k]+w[1]*self.y[2,i,k]
            g0=t@(pxx[i,k]*(self.rx[i,k]*w[0]+self.t[i,k]*w[1])+pxu[i,k]*w[1])
            g1=t@px[i,k]
            basis=(g0*b0[i,:,None]+g1*w[0]*b1[i,:,None])*a0[k]+g1*w[1]*b0[i,:,None]*a1[k]
            sign=2*rank[i,k]-1
            rows.append(np.r_[2*sign*basis.ravel(),-1.]);bounds.append(-sign*float(r@self.Q[i,k]@r))
            if len(rows)>=max_rows:break
        return rows,bounds,float(vals.max())

def fit(f,j,opts,save):
    grids=[Grid(f,j,opts.rad+12*i,opts.angles+6*i,off) for i,off in enumerate((.209,.677))]
    c=f.part(j);n=c.size
    print(json.dumps(dict(chart=j,training_points=sum(len(g.x)*len(g.u) for g in grids))),flush=True)
    for i in range(opts.steps):
        for g in grids:g.base()
        peak=max(np.max(abs(np.linalg.eigvalsh(g.Q))) for g in grids)
        rows=[];bounds=[];delta=np.zeros(n)
        for ex in range(16):
            largest=0.
            for g in grids:
                a,b,p=g.price(delta,60);rows.extend(a);bounds.extend(b);largest=max(largest,p)
            if ex>=2 and largest<=value*(1+1e-4)+1e-9:break
            lp=linprog(np.r_[np.zeros(n),1.],A_ub=sparse.csr_matrix(np.array(rows)),b_ub=bounds,
                bounds=[(-.0007,.0007)]*n+[(0.,None)],method='highs',options=dict(threads=1))
            if not lp.success:break
            delta=lp.x[:n];value=lp.x[-1]
        old=c.copy();winner=None
        for alpha in (1.,.6,.3,.12,.035):
            c[:]=old+alpha*delta.reshape(old.shape)
            if f.derivative_bound(j)>=.35:continue
            actual=max(np.max(abs(np.linalg.eigvalsh(g.base()))) for g in grids)
            if actual<peak*(1-1e-6):
                winner=(alpha,actual);break
        if winner is None:c[:]=old;break
        save()
        print(json.dumps(dict(chart=j,step=i+1,alpha=winner[0],before=peak,after=winner[1],derivative_bound=f.derivative_bound(j))),flush=True)

def main():
    p=argparse.ArgumentParser()
    for k in ('position','reference','overlay','height','ray','output'):p.add_argument(k,type=Path)
    p.add_argument('--spans',type=int,default=24);p.add_argument('--harmonics',type=int,default=3)
    p.add_argument('--rad',type=int,default=77);p.add_argument('--angles',type=int,default=47);p.add_argument('--steps',type=int,default=4)
    o=p.parse_args();base=R.load_family(o.position,o.reference,o.overlay,o.height,o.ray)
    ks=np.array([0]+[k for j in range(1,o.harmonics+1) for k in (3*j,-3*j)])
    f=Family(base,np.zeros((2,o.spans-1,len(ks))),ks,o.spans,.018,.48)
    def save():
        temp=o.output.with_suffix('.partial.npz')
        np.savez(temp,coefficients=f.coef,modes=ks,spans=o.spans,vlo=f.vlo,vhi=f.vhi,parent=base.physical,source=R.C.F.sha(Path(__file__)))
        temp.replace(o.output)
    save()
    for j in (0,5):fit(f,j,o,save)
    save()
    f=load_family(o.position,o.reference,o.overlay,o.height,o.ray,o.output)
    print(json.dumps(dict(identity=f.identity,physical=f.physical,complete=R.C.observe(f,119,97,5))),flush=True)
if __name__=='__main__':main()
