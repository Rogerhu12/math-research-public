"""Whole retained tangent space Gauss-Newton step in the fitted waist metric.

Each Fourier mode has its exact radial block of J^T W J assembled in banded
form. The global matrix-free solve retains the coupling among all modes.
"""
import argparse
import hashlib
import importlib.util
from pathlib import Path

import numpy as np
from scipy.linalg import cholesky_banded,cho_solve_banded
from scipy.sparse import csr_matrix


def load(name):
    s=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


A=load('3f95_strong_waist_r410_span_exchange')
SQRT2=np.sqrt(2.)


class System:
    def __init__(self,grids,c,power,damp):
        self.shape=c.shape
        self.rows=[]
        self.target=[]
        self.damp=damp
        self.norm_blocks=np.zeros((c.shape[1],6,c.shape[0]))
        peak=max(g.score(c)[0]['peak'] for g in grids)
        for grid in grids:
            H,D=grid.harm[:2]
            for _,_,rb,base,E,G in grid.records:
                r0,r1=rb[:2]
                x=(base[...,1,:]+np.einsum('rk,ukd->rud',r1@c,H,optimize=True))/np.sqrt(E)[...,None]
                y=(base[...,2,:]+np.einsum('rk,ukd->rud',r0@c,D,optimize=True))/np.sqrt(G)[...,None]
                e,f,g=A.dd(x,x)-1,A.dd(x,y),A.dd(y,y)-1
                residual=np.stack([e,SQRT2*f,g],axis=-1)
                error=(abs(e+g)+np.hypot(e-g,2*f))/2
                weight=.06+.94*(error/peak)**power
                self.target.append(residual)
                self.rows.append((csr_matrix(r1),csr_matrix(r0),H,D,x,y,1/np.sqrt(E),1/np.sqrt(G),weight))
                # Per-mode p and q are the coefficients of r1 and r0 in each
                # of the three normalized components. Only F has both parts.
                px=2*np.einsum('rud,ukd->ruk',x,H,optimize=True)/np.sqrt(E)[:,:,None]
                py=SQRT2*np.einsum('rud,ukd->ruk',y,H,optimize=True)/np.sqrt(E)[:,:,None]
                qx=SQRT2*np.einsum('rud,ukd->ruk',x,D,optimize=True)/np.sqrt(G)[:,:,None]
                qy=2*np.einsum('rud,ukd->ruk',y,D,optimize=True)/np.sqrt(G)[:,:,None]
                w=weight[:,:,None]
                pp=(w*(px*px+py*py)).sum(axis=1)
                pq=(w*(py*qx)).sum(axis=1)
                qq=(w*(qx*qx+qy*qy)).sum(axis=1)
                for k in range(6):
                    n=c.shape[0]-k
                    self.norm_blocks[:,k,:n]+=(pp.T@(r1[:,:n]*r1[:,k:])+
                        pq.T@(r1[:,:n]*r0[:,k:]+r0[:,:n]*r1[:,k:])+qq.T@(r0[:,:n]*r0[:,k:]))
        self.penalty=np.maximum(self.norm_blocks[:,0,:].T,1e-12)*damp
        blocks=self.norm_blocks.copy()
        blocks[:,0,:]+=self.penalty.T
        self.inverses=[cholesky_banded(z,lower=True,check_finite=False) for z in blocks]

    def forward(self,c):
        out=[]
        for r1,r0,H,D,x,y,e,g,w in self.rows:
            v=np.einsum('rk,ukd->rud',r1@c,H,optimize=True)*e[:,:,None]
            u=np.einsum('rk,ukd->rud',r0@c,D,optimize=True)*g[:,:,None]
            out.append(np.stack((2*A.dd(x,v),SQRT2*(A.dd(y,v)+A.dd(x,u)),2*A.dd(y,u)),axis=-1))
        return out

    def back(self,arrays):
        out=np.zeros(self.shape)
        for (r1,r0,H,D,x,y,e,g,w),z in zip(self.rows,arrays):
            ee,ff,gg=np.moveaxis(z*w[:,:,None],-1,0)[:,:,:,None]
            a=e[:,:,None]*(2*ee*x+SQRT2*ff*y)
            b=g[:,:,None]*(SQRT2*ff*x+2*gg*y)
            p=np.einsum('rud,ukd->rk',a,H,optimize=True)
            q=np.einsum('rud,ukd->rk',b,D,optimize=True)
            out+=r1.T@p+r0.T@q
        return out

    def normal(self,c):
        return self.back(self.forward(c))+self.penalty*c

    def precondition(self,z):
        return np.stack([cho_solve_banded((fac,True),z[:,k],check_finite=False)
                         for k,fac in enumerate(self.inverses)],axis=1)

    def solve(self,nit):
        rhs=-self.back(self.target)
        res=rhs.copy()
        z=self.precondition(res)
        direction=z.copy()
        c=np.zeros(self.shape)
        rz=(res*z).sum()
        history=[]
        for i in range(nit):
            proj=self.normal(direction)
            ratio=rz/(proj*direction).sum()
            c+=ratio*direction
            res-=ratio*proj
            z=self.precondition(res)
            next_rz=(res*z).sum()
            direction=z+(next_rz/rz)*direction
            rz=next_rz
            if i in (0,9,39,nit-1):
                history.append([i+1,float(np.linalg.norm(res)/np.linalg.norm(rhs))])
            if np.linalg.norm(res)<1e-8*np.linalg.norm(rhs):break
        return c,history

    def solve_banded(self,return_factor=False):
        # H[i+d,i] is a full Fourier-by-Fourier block. The quintic local
        # support has d<=5, also beside the triple knot at the equator.
        nr,nm=self.shape
        blocks=np.zeros((6,nr,nm,nm))
        for r1,r0,H,D,x,y,e,g,weight in self.rows:
            r,s=r1.toarray(),r0.toarray()
            for it in range(len(r)):
                rr,ss=r[it],s[it]
                live=np.flatnonzero((rr!=0)|(ss!=0))
                if not len(live):continue
                if live[-1]-live[0]>5:raise ValueError('non-local spline basis')
                mul=np.sqrt(weight[it])[:,None]
                p=2*e[it,0]*mul*np.einsum('ud,ukd->uk',x[it],H)
                q=SQRT2*e[it,0]*mul*np.einsum('ud,ukd->uk',y[it],H)
                a=SQRT2*g[it,0]*mul*np.einsum('ud,ukd->uk',x[it],D)
                b=2*g[it,0]*mul*np.einsum('ud,ukd->uk',y[it],D)
                pp=p.T@p+q.T@q
                qq=a.T@a+b.T@b
                pq=q.T@a
                for no,i in enumerate(live):
                    for j in live[:no+1]:
                        blocks[i-j,j]+=rr[i]*rr[j]*pp+ss[i]*ss[j]*qq+rr[i]*ss[j]*pq+ss[i]*rr[j]*pq.T
        band=np.zeros((6*nm,nr*nm))
        for d in range(6):
            for b in range(nm):
                rows=np.arange(b if d==0 else 0,nm)
                cols=np.arange(nr-d)*nm+b
                band[(d*nm+rows-b)[:,None],cols]=blocks[d,:nr-d,rows,b]
        del blocks
        band[0]+=self.penalty.ravel()
        rhs=-self.back(self.target)
        rng=np.random.default_rng(4102)
        u=rng.standard_normal(self.shape)
        v=u.ravel()
        assembled=band[0]@v**2
        for k in range(1,len(band)):
            assembled+=2*band[k,:-k]@(v[k:]*v[:-k])
        matrix_free=(u*self.normal(u)).sum()
        defect=abs(assembled-matrix_free)/max(1.,abs(matrix_free))
        if defect>3e-12:raise ArithmeticError(('complete band versus true operator',defect))
        scale=1/np.sqrt(band[0])
        band[0]*=scale**2
        for k in range(1,len(band)):band[k,:-k]*=scale[k:]*scale[:-k]
        fac=cholesky_banded(band,lower=True,overwrite_ab=True,check_finite=False)
        dc=(scale*cho_solve_banded((fac,True),rhs.ravel()*scale,check_finite=False)).reshape(self.shape)
        residual=np.linalg.norm(rhs-self.normal(dc))/np.linalg.norm(rhs)
        info=dict(relative_quadratic_difference=float(defect),relative_normal_residual=float(residual),
                       unknowns=nr*nm,stored_lower_diagonals=6*nm)
        return (dc,info,scale,fac) if return_factor else (dc,info)

    def check(self):
        rng=np.random.default_rng(411)
        c=rng.normal(size=self.shape)
        z=[rng.normal(size=y.shape) for y in self.target]
        lhs=sum((a*b*w[:,:,None]).sum() for a,b,(*_,w) in zip(self.forward(c),z,self.rows))
        rhs=(c*self.back(z)).sum()
        col=min(3,self.shape[1]-1)
        single=c*0
        single[:,col]=c[:,col]
        v=self.normal(single)
        block=self.norm_blocks[col]
        t=single[:,col]
        expected=(block[0]*t*t).sum()+(self.penalty[:,col]*t*t).sum()
        for k in range(1,6):expected+=2*(block[k,:-k]*t[:-k]*t[k:]).sum()
        return [float(abs(lhs-rhs)/max(1.,abs(lhs),abs(rhs))),
                float(abs(expected-(single*v).sum())/max(1.,abs(expected)))]


def main():
    p=argparse.ArgumentParser()
    for name in ('parent','reference','out'):p.add_argument(name,type=Path)
    p.add_argument('--spans',type=int,default=128);p.add_argument('--degree',type=int,default=61)
    p.add_argument('--angles-sector',type=int,default=61);p.add_argument('--steps',type=int,default=4)
    p.add_argument('--iterations',type=int,default=200)
    p.add_argument('--powers',type=int,nargs='+',default=[4,12])
    p.add_argument('--damping',type=float,default=2e-5)
    p.add_argument('--direct',action='store_true')
    o=p.parse_args();o.out.mkdir(parents=True,exist_ok=True)
    F=A.W.Waist(o.parent,o.reference)
    s=A.N.Eq.space(A.N.A,F.m,o.spans,np.arange(1,o.degree+1),3)
    physics=A.N.Physical(s);raw=A.N.Eq.load(o.parent,s);c=A.unpack(physics,raw)
    if not np.array_equal(physics.pack(c),raw):raise ValueError('D3 native parent or transfer')
    grids=[A.Grid(F,s,physics,o.spans+(12 if i==2 else 0),o.angles_sector+3*i,off) for i,off in enumerate((0.,.5,.217))]
    def save(path,y):np.savez(path,c=physics.pack(y),spans=s.spans,ks=s.ks,eps=F.m.eps,roots=F.m.bs,equator_multiplicity=3)
    A.emit('modal-full-gram-start',field=F.field_id,metric=F.metric_id,unknowns=c.size,rows=[g.score(c)[0] for g in grids])
    save(o.out/'field.npz',c)
    for step in range(o.steps):
        old=[g.score(c)[0]['peak'] for g in grids]
        winner=None
        for power in o.powers:
            op=System(grids,c,power,o.damping)
            if step==0 and power==o.powers[0]:
                checks=op.check()
                if max(checks)>2e-10:raise ArithmeticError(('adjoint and modal normal block',checks))
                A.emit('modal-normal-real-operator-check',relative_errors=checks)
            dc,history=op.solve_banded() if o.direct else op.solve(o.iterations)
            for scale in (1.,.7,.45,.24,.12,.05):
                y=c+scale*dc
                obs=[g.score(y)[0] for g in grids]
                if all(r['peak']<old[i] and r['K']<2.700 and r['rho']>.40 and r['D']<3.70 and r['support']>.370 and r['offset']<1.8 for i,r in enumerate(obs)):
                    peak=max(r['peak'] for r in obs)
                    if winner is None or peak<winner[0]:
                        save(o.out/'candidate.npz',y);m=A.Witness.compute(o.out/'candidate.npz')
                        if m['decimal_lower_down']>.1852:winner=(peak,y,obs,scale,power,history,m['decimal_lower_down'])
            del op
        if winner is None:
            A.emit('modal-full-gram-stopped',step=step+1,old=old);break
        _,c,obs,scale,power,history,mat=winner
        save(o.out/'field.npz',c)
        A.emit('modal-full-gram-physical-step',step=step+1,rows=obs,scale=scale,power=power,cg=history,material_lower=mat,
               field=hashlib.sha256(physics.pack(c).tobytes()).hexdigest())
    A.emit('modal-full-gram-terminal',rows=[g.score(c)[0] for g in grids],field=hashlib.sha256(physics.pack(c).tobytes()).hexdigest())


if __name__=='__main__':main()
