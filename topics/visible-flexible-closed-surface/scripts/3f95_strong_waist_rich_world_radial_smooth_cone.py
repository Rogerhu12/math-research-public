"""World-radial height contacts on the actual R436 position and its fixed fitted metric.

On either graph the horizontal projection stays literal. The world Hessian is the
old Hessian plus d'' er er^T + (d'/rho) et et^T, so each signed supporting line of
the two-by-two convexity matrix is an affine inequality in the height coefficients.
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog

p=importlib.util.spec_from_file_location('parent',Path(__file__).with_name('3f95_strong_waist_rich_complete_cauchy_parent.py'))
P=importlib.util.module_from_spec(p);p.loader.exec_module(P)
C=P.C
dot=C.F.dot


class Radial:
    def __init__(self,left,right,spans):
        self.left,self.right,self.spans=left,right,spans
        knots=np.r_[np.full(5,left),np.linspace(left,right,spans+1),np.full(5,right)]
        self.s=BSpline(knots,np.eye(spans+5)[:,3:-3],5)
    def basis(self,r,d):
        return self.s(np.clip(r,self.left,self.right),d)*((r>self.left)&(r<self.right))[...,None]


class Family:
    def __init__(self,position,reference,overlay,basis,c):
        self.previous=P.R.Family(position,reference,overlay)
        self.original=self.previous.original;self.native=self.original;self.m=self.previous.m
        self.basis=basis;self.c=c
    def six(self,j,x,u,h=0.):
        y=self.previous.six(j,x,u,h).copy()
        p,v,u,a,b,d=y;rho=np.linalg.norm(p[...,:2],axis=-1);z=p[...,2].copy()
        if np.any(rho<=0):raise ValueError('meridian crosses axis')
        er=p[...,:2]/rho[...,None]
        vv,uu=dot(er,v[...,:2]),dot(er,u[...,:2])
        rxx=dot(er,a[...,:2])+(dot(v[...,:2],v[...,:2])-vv**2)/rho
        rxu=dot(er,b[...,:2])+(dot(v[...,:2],u[...,:2])-vv*uu)/rho
        ruu=dot(er,d[...,:2])+(dot(u[...,:2],u[...,:2])-uu**2)/rho
        # Ambient globally C2 split, flat for z outside [-.5,.5].
        q=np.clip(z+.5,0,1);s=C.STEP(q);use=(z>-.5)&(z<.5)
        sd=C.STEP.deriv(1)(q)*use;sdd=C.STEP.deriv(2)(q)*use
        vvz=v[...,2].copy();uuz=u[...,2].copy()
        raw=[self.basis.basis(rho,i)@self.c.T for i in range(3)]
        H,Hr,Hrr=[t[...,1]+s*(t[...,0]-t[...,1]) for t in raw]
        Hz=sd*(raw[0][...,0]-raw[0][...,1]);Hzz=sdd*(raw[0][...,0]-raw[0][...,1])
        Hrz=sd*(raw[1][...,0]-raw[1][...,1])
        for idx,(ri,rj,rij,zi,zj) in enumerate(((vv,vv,rxx,vvz,vvz),(vv,uu,rxu,vvz,uuz),(uu,uu,ruu,uuz,uuz)),3):
            y[idx,...,2]+=Hr*rij+Hz*y[idx,...,2]+Hrr*ri*rj+Hrz*(ri*zj+rj*zi)+Hzz*zi*zj
        y[0,...,2]+=H;y[1,...,2]+=Hr*vv+Hz*vvz;y[2,...,2]+=Hr*uu+Hz*uuz
        return y
    def jets(self,j,x,u,h=0.):return np.moveaxis(self.six(j,x,u,h),0,-2)


class Grid:
    def __init__(self,f,upper,nr,nu,shift):
        blocks=[]
        u=2*np.pi*(np.arange(nu)+shift)/nu
        for j in ((1,0) if upper else (4,5)):
            grid=np.unique(np.r_[np.linspace(0,1,nr+1),(np.arange(nr)+shift)/nr,.975,.025])
            # Evaluate the entire relevant hemisphere, including both collared and uncollared charts.
            for x in np.array_split(grid,max(1,len(grid)//24)):
                y=f.previous.six(j,x,u,0.)
                g,_,K=f.original.geometry(j,x,u)
                R=np.linalg.norm(y[0,...,:2],axis=-1)
                active=(R>f.basis.left)&(R<f.basis.right)
                if not active.any():continue
                Y=y[:,active];r=R[active];Kg=K[active];g=g[active]
                if np.min(abs(Y[0,:,2]))<=.5:raise ValueError('sample touches the ambient height split')
                J=np.stack((Y[1,:,:2],Y[2,:,:2]),-1)
                inv=np.linalg.inv(J)
                grad=np.einsum('nji,nj->ni',inv,np.stack((Y[1,:,2],Y[2,:,2]),-1))
                n=np.cross(Y[1],Y[2]);nz=n[:,2]/np.linalg.norm(n,axis=-1)
                if np.min(abs(nz))<.66:raise ValueError('poorly conditioned horizontal graph')
                a,b,d=[w[:,2]-dot(grad,w[:,:2]) for w in Y[3:]]
                M=np.stack((np.stack((a,b),-1),np.stack((b,d),-1)),-2)
                H=np.swapaxes(inv,-1,-2)@M@inv
                er=Y[0,:,:2]/r[:,None];et=np.stack((-er[:,1],er[:,0]),-1)
                mat=np.stack((er,et),-1)
                H=np.swapaxes(mat,-1,-2)@H@mat
                invg=np.linalg.inv(np.linalg.cholesky(g))
                Z=np.einsum('nij,nj->ni',invg,np.stack((Y[1,:,2],Y[2,:,2]),-1))
                Rg=np.einsum('nij,nj->ni',invg,np.stack((dot(Y[1,:,:2],er),dot(Y[2,:,:2],er)),-1))
                T=Y[1:3].transpose(1,0,2)
                res=invg@(T@np.swapaxes(T,-1,-2))@np.swapaxes(invg,-1,-2)-np.eye(2)
                # Boundary conditions of the already cooriented flat part and the convex outer wall.
                sig=np.sign(nz)*(1 if j in (0,5) else -1)
                blocks.append((r,Kg,H,sig,Z,Rg,res))
        self.outer_sign=-1. if upper else 1.
        self.r,self.K,self.H,self.sig,self.Z,self.Rg,self.res=[np.concatenate(v) for v in zip(*blocks,strict=True)]
        self.B1=f.basis.basis(self.r,1);self.B2=f.basis.basis(self.r,2)
        self.owncap=np.maximum(2.61,np.max(abs(np.linalg.eigvalsh(self.H)),axis=1)+.015)
    def eval(self,c):
        d=self.B1@c;M=self.H.copy();M[:,0,0]+=self.B2@c;M[:,1,1]+=d/self.r
        ev,vec=np.linalg.eigh(M)
        g=self.res+(self.Z[:,:,None]*self.Rg[:,None,:]+self.Rg[:,:,None]*self.Z[:,None,:])*d[:,None,None]
        g+=self.Rg[:,:,None]*self.Rg[:,None,:]*d[:,None,None]**2
        gram=np.max(abs(np.linalg.eigvalsh(g)),axis=1)
        return ev,vec,gram
    def inequalities(self,c,marg,maxcuts):
        ev,vec,gram=self.eval(c)
        rows=[];bounds=[];report=[]
        # Strict positivity where K>0 is the primary geometric condition. The positive floor gives numerical margin.
        for typ in ('cooriented','high','low'):
            if typ=='cooriented':
                sign=self.sig;rank=np.where(sign>0,0,1);goal=np.full(len(ev),marg)
                wanted=(self.K>1e-8)|((self.sig==self.outer_sign)&(self.r>1.126))
            else:
                sign=np.full(len(ev),1. if typ=='low' else -1.)
                rank=np.full(len(ev),0 if typ=='low' else 1,dtype=int)
                goal=-self.owncap;wanted=np.ones(len(ev),bool)
            ids=np.arange(len(ev));ray=vec[ids,:,rank];val=ev[ids,rank]*sign;debt=goal-val
            report.append(float(np.max(debt[wanted])))
            order=np.argsort(-np.where(wanted,debt,-np.inf))
            selected=[]
            seen=set()
            for i in order:
                if debt[i]<=5e-9 or not wanted[i] or len(selected)>=maxcuts:break
                key=(round(float(self.r[i])*20000),round(float(ray[i,0]**2)*100))
                if key not in seen:selected.append(i);seen.add(key)
            for i in selected:
                rr,tt=ray[i]
                base=sign[i]*float(ray[i]@self.H[i]@ray[i])
                row=sign[i]*(rr**2*self.B2[i]+tt**2*self.B1[i]/self.r[i])
                rows.append(-row);bounds.append(base-goal[i])
        return rows,bounds,report,float(gram.max())


def solve(grids,basis,dense,turns,margin):
    n=basis.spans-1;c=np.zeros(n)
    r=np.linspace(basis.left,basis.right,8*basis.spans+1)
    b1=basis.basis(r,1);b2=basis.basis(r,2)
    # Uniform derivative controls regularize the return even in non-elliptic material.
    AA=list(np.c_[np.r_[b1,-b1],-np.ones(2*len(r)),np.zeros(2*len(r))]);bb=[0.]*(2*len(r))
    AA.extend(np.c_[np.r_[b2,-b2],np.zeros((2*len(r),2))]);bb.extend([2.62]*(2*len(r)))
    der=basis.s.derivative(3)
    dc=der.c[:len(der.t)-der.k-1]
    AA.extend(np.c_[np.r_[dc,-dc],np.zeros(2*len(dc)),-np.ones(2*len(dc))]);bb.extend([0.]*(2*len(dc)))
    for k in range(turns):
        rows=[];bounds=[];reports=[];peaks=[]
        for g in grids:
            rr,bb0,reps,peak=g.inequalities(c,margin,110)
            rows.extend(rr);bounds.extend(bb0);reports.append(reps);peaks.append(peak)
        print(json.dumps(dict(exchange=k,debt=np.max(reports,axis=0).tolist(),active_samples=sum(len(g.r) for g in grids),metric_peak=max(peaks),added=len(rows))),flush=True)
        if not rows:break
        AA.extend([np.r_[row,0.,0.] for row in rows]);bb.extend(bounds)
        sol=linprog(np.r_[np.zeros(n),1.,.00015],A_ub=np.array(AA),b_ub=np.array(bb),
            bounds=[(-.008,.008)]*n+[(0,.18),(0,800.)],method='highs',
            options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
        if not sol.success:raise ArithmeticError(('real graph inequalities',sol.message,k))
        c=sol.x[:-2]
    return c


def main():
    p=argparse.ArgumentParser()
    for name in ('position','reference','overlay','out'):p.add_argument(name,type=Path)
    p.add_argument('--left',type=float,default=1.071);p.add_argument('--right',type=float,default=1.34)
    p.add_argument('--spans',type=int,default=34);p.add_argument('--rad',type=int,default=250)
    p.add_argument('--angles',type=int,default=59);p.add_argument('--exchange',type=int,default=20)
    p.add_argument('--margin',type=float,default=.018)
    o=p.parse_args();o.out.mkdir(parents=True,exist_ok=True)
    b=Radial(o.left,o.right,o.spans);f=Family(o.position,o.reference,o.overlay,b,np.zeros((2,b.spans-1)))
    for i,upper in enumerate((True,False)):
        G=Grid(f,upper,o.rad,o.angles,.314)
        G2=Grid(f,upper,o.rad+39,o.angles+18,.763)
        c=solve([G,G2],b,None,o.exchange,o.margin);f.c[i]=c
        _,_,debt,gram=G.inequalities(c,o.margin,5)
        hold=Grid(f,upper,2*o.rad+17,2*o.angles+17,.537)
        _,_,debt2,gram2=hold.inequalities(c,o.margin,5)
        print(json.dumps(dict(upper=upper,training_debt=debt,holdout_debt=debt2,training_gram=gram,holdout_gram=gram2)),flush=True)
        del G,G2,hold
    path=o.out/'field.npz'
    np.savez(path,c=f.c,left=o.left,right=o.right,spans=o.spans,previous=f.previous.physical,
             reference=f.original.metric_id,source=C.F.sha(Path(__file__)))
    print(json.dumps(dict(archive=C.F.sha(path),coefficient=hashlib.sha256(f.c.tobytes()).hexdigest(),
         rows=C.observe(f,181,139,9))),flush=True)


if __name__=='__main__':main()
