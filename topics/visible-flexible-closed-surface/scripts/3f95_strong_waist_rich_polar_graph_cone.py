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


def harmonic(theta,ks,d):
    return np.stack([np.cos(theta*abs(k)+(0 if k>=0 else -np.pi/2)+d*np.pi/2)*abs(k)**d for k in ks],-1)


class Family:
    def __init__(self,position,reference,overlay,basis,c,ks):
        self.previous=P.R.Family(position,reference,overlay)
        self.original=self.previous.original;self.native=self.original;self.m=self.previous.m
        self.basis=basis;self.c=c;self.ks=ks
    def six(self,j,x,u,h=0.):
        y=self.previous.six(j,x,u,h).copy();p,v,u,a,b,d=y
        rho=np.linalg.norm(p[...,:2],axis=-1);z=p[...,2].copy()
        er=p[...,:2]/rho[...,None];et=np.stack((-er[...,1],er[...,0]),-1)
        theta=np.arctan2(er[...,1],er[...,0])-h
        tr=[harmonic(theta,self.ks,i) for i in range(3)]
        rad=[self.basis.basis(rho,i) for i in range(3)]
        q=np.clip(z+.5,0,1);S=C.STEP(q);use=(z>-.5)&(z<.5)
        Sp=C.STEP.deriv(1)(q)*use;Spp=C.STEP.deriv(2)(q)*use
        def pol(i,b):
            a=np.einsum('...r,brk,...k->...b',rad[i],self.c,tr[b],optimize=True)
            return a[...,1]+S*(a[...,0]-a[...,1]),a[...,0]-a[...,1]
        H,V0=pol(0,0);hr,Vr=pol(1,0);ht,Vt=pol(0,1);hrr=pol(2,0)[0];hrt=pol(1,1)[0];htt=pol(0,2)[0]
        grad=hr[...,None]*er+(ht/rho)[...,None]*et
        G=np.concatenate([grad,(Sp*V0)[...,None]],-1)
        matrix=np.zeros(rho.shape+(3,3))
        outer=lambda a,b:a[...,None]*b[...,None,:]
        matrix[...,:2,:2]=hrr[...,None,None]*outer(er,er)+(hrt/rho-ht/rho**2)[...,None,None]*(outer(er,et)+outer(et,er))+(hr/rho+htt/rho**2)[...,None,None]*outer(et,et)
        matrix[...,2,:2]=matrix[...,:2,2]=Sp[...,None]*(Vr[...,None]*er+(Vt/rho)[...,None]*et)
        matrix[...,2,2]=Spp*V0
        for i,v1,v2 in ((3,v,v),(4,v,u),(5,u,u)):
            y[i,...,2]+=dot(G,y[i])+np.einsum('...i,...ij,...j->...',v1,matrix,v2)
        y[1,...,2]+=dot(G,v);y[2,...,2]+=dot(G,u);y[0,...,2]+=H
        return y
    def jets(self,j,x,u,h=0.):return np.moveaxis(self.six(j,x,u,h),0,-2)


class Grid:
    def __init__(self,f,upper,nr,nu,shift):
        blocks=[];self.ks=f.ks;self.outer_sign=-1 if upper else 1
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
                Tg=np.einsum('nij,nj->ni',invg,np.stack((dot(Y[1,:,:2],et),dot(Y[2,:,:2],et)),-1))
                blocks.append((r,Kg,H,sig,Z,Rg,res,np.arctan2(er[:,1],er[:,0]),Tg))
        self.r,self.K,self.H,self.sig,self.Z,self.Rg,self.res,self.theta,self.Tg=[np.concatenate(v) for v in zip(*blocks,strict=True)]
        self.B0=f.basis.basis(self.r,0);self.tr=[harmonic(self.theta,self.ks,d) for d in range(3)];self.B1=f.basis.basis(self.r,1);self.B2=f.basis.basis(self.r,2)
        self.owncap=np.maximum(2.61,np.max(abs(np.linalg.eigvalsh(self.H)),axis=1)+.015)
    def eval(self,c):
        r=self.r
        J,J1,J2=self.tr
        c=c.reshape(self.B1.shape[1],len(self.ks))
        z0=self.B0@c;z1=self.B1@c;z2=self.B2@c
        dr=(z1*J).sum(1);dt=(z0*J1).sum(1)/r
        H=self.H.copy()
        H[:,0,0]+=(z2*J).sum(1)
        H[:,0,1]+=(z1*J1).sum(1)/r-dt/r
        H[:,1,0]=H[:,0,1]
        H[:,1,1]+=dr/r+(z0*J2).sum(1)/r**2
        ev,vec=np.linalg.eigh(H)
        d=dr[:,None]*self.Rg+dt[:,None]*self.Tg
        g=self.res+self.Z[:,:,None]*d[:,None,:]+d[:,:,None]*self.Z[:,None,:]+d[:,:,None]*d[:,None,:]
        gram=np.max(abs(np.linalg.eigvalsh(g)),axis=1)
        return ev,vec,gram
    def inequalities(self,c,margin,maxcuts):
        ev,vec,gram=self.eval(c)
        rows=[];bounds=[];report=[]
        for typ in ('cooriented','high','low'):
            if typ=='cooriented':
                sign=self.sig;rank=np.where(sign>0,0,1);goal=np.full(len(ev),margin)
                wanted=(self.K>1e-8)|((self.sig==self.outer_sign)&(self.r>1.131))
            else:
                sign=np.full(len(ev),1. if typ=='low' else -1.)
                rank=np.full(len(ev),0 if typ=='low' else 1,dtype=int)
                goal=-self.owncap;wanted=np.ones(len(ev),bool)
            ix=np.arange(len(ev));ray=vec[ix,:,rank];d=goal-sign*ev[ix,rank]
            report.append(float(np.max(d[wanted])))
            order=np.flatnonzero(wanted&(d>2e-8))
            order=order[np.argsort(-d[order])]
            selected=[];seen=set()
            for i in order:
                key=(int(self.r[i]*1600),int((self.theta[i]%(2*np.pi/3))*24),int(ray[i,0]**2*15))
                if key in seen:continue
                seen.add(key);selected.append(i)
                if len(selected)>=maxcuts:break
            for i in selected:
                er,et=ray[i];r=self.r[i]
                bs=[a[i,:,None] for a in (self.B0,self.B1,self.B2)]
                J,J1,J2=[a[i,None,:] for a in self.tr]
                row=er*er*bs[2]*J+2*er*et*(bs[1]/r-bs[0]/r**2)*J1+et*et*(bs[1]*J/r+bs[0]*J2/r**2)
                rows.append(-sign[i]*row.ravel());bounds.append(sign[i]*float(ray[i]@self.H[i]@ray[i])-goal[i])
        return rows,bounds,report,float(gram.max())


def solve(grids,b,ks,steps,margin):
    nk=len(ks);nn=b.spans-1;n=nn*nk
    c=np.zeros(n)
    # Limit every angular coefficient's derivatives by true de Boor derivative controls.
    # c0,c3,cs3,... each receive their own derivative epigraph to regularize the entire continuum.
    AA=[];bb=[]
    for j in range(nk):
        for order,slack in ((1,0),(3,1)):
            db=b.s.derivative(order);controls=db.c[:len(db.t)-db.k-1]
            for row in controls:
                for sign in (1.,-1.):
                    full=np.zeros(n+2*nk);full[j:n:nk]=sign*row;full[n+slack*nk+j]=-1
                    AA.append(full);bb.append(0.)
    for step in range(steps):
        rows=[];rhs=[];reports=[];peaks=[]
        for g in grids:
            a,d,rep,peak=g.inequalities(c,margin,70)
            rows.extend(a);rhs.extend(d);reports.append(rep);peaks.append(peak)
        print(json.dumps(dict(exchange=step,debts=np.max(reports,0).tolist(),peak=max(peaks),added=len(rows))),flush=True)
        if not rows:break
        AA.extend([np.r_[row,np.zeros(2*nk)] for row in rows]);bb.extend(rhs)
        objective=np.r_[np.zeros(n),np.ones(nk),np.full(nk,.000045)]
        sol=linprog(objective,A_ub=np.array(AA),b_ub=np.array(bb),bounds=[(-.009,.009)]*n+[(0,.25)]*nk+[(0,1500)]*nk,
            method='highs',options=dict(primal_feasibility_tolerance=4e-9,dual_feasibility_tolerance=4e-9))
        if not sol.success:raise ArithmeticError(('actual tensor graph LP',sol.message))
        c=sol.x[:n]
    return c.reshape(nn,nk)


def main():
    p=argparse.ArgumentParser()
    for n in ('position','reference','overlay','out'):p.add_argument(n,type=Path)
    p.add_argument('--left',type=float,default=1.071);p.add_argument('--right',type=float,default=1.34)
    p.add_argument('--spans',type=int,default=24);p.add_argument('--modes',type=int,default=2)
    p.add_argument('--rad',type=int,default=233);p.add_argument('--angles',type=int,default=55)
    p.add_argument('--exchange',type=int,default=25);p.add_argument('--margin',type=float,default=.006)
    o=p.parse_args();o.out.mkdir(parents=True,exist_ok=True)
    ks=np.array([0]+[k for j in range(1,o.modes+1) for k in (3*j,-3*j)])
    b=Radial(o.left,o.right,o.spans)
    f=Family(o.position,o.reference,o.overlay,b,np.zeros((2,b.spans-1,len(ks))),ks)
    for j,upper in enumerate((True,False)):
        gs=[Grid(f,upper,o.rad,o.angles,.237),Grid(f,upper,o.rad+40,o.angles+12,.751)]
        f.c[j]=solve(gs,b,ks,o.exchange,o.margin)
        del gs
        g=Grid(f,upper,2*o.rad+57,2*o.angles+21,.533)
        _,_,report,peak=g.inequalities(f.c[j],o.margin,8)
        ev,_,gram=g.eval(f.c[j])
        pure=np.where(g.sig>0,ev[:,0],-ev[:,1]);ell=g.K>1e-8
        print(json.dumps(dict(holdout='upper' if upper else 'lower',debt=report,metric=peak,
           min_signed_hessian=float(pure[ell].min()),tested_elliptic=int(ell.sum()),wrong=int((pure[ell]<=0).sum()))),flush=True)
        del g
    path=o.out/'field.npz'
    np.savez(path,c=f.c,ks=ks,left=o.left,right=o.right,spans=o.spans,previous=f.previous.physical,
          reference=f.original.metric_id,source=C.F.sha(Path(__file__)))
    print(json.dumps(dict(archive=C.F.sha(path),coefficient=hashlib.sha256(f.c.tobytes()).hexdigest(),
         rows=C.observe(f,171,131,9))),flush=True)


if __name__=='__main__':main()
