"""Literal full time/angle/XYZ normal matrix with a periodic meridian border.

The only partition is algebraic: remove the first p radial blocks from the
periodic degree-p spline, factor the remaining band and its exact Schur
complement. No Jacobian entries or physical variables are dropped.
"""
import gc
import hashlib
import importlib.util
from pathlib import Path
import resource
import time

import numpy as np
from scipy.linalg import cholesky_banded, cho_solve_banded, cho_factor, cho_solve
from scipy.linalg.blas import dsbmv


def module(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    value=importlib.util.module_from_spec(spec);spec.loader.exec_module(value)
    return value


P=module('3f95_root_complete_spacetime_block_preconditioner')
S,R,B=P.S,P.R,P.B


class CompleteNormal:
    def __init__(self,gs,obs,weights,scale,regularization):
        s=gs[0].s
        self.shape=s.shape
        nt,nr,na,nc=s.shape
        if nc!=3:raise ValueError('three literal Cartesian coordinates required')
        self.nr,self.block_size=nr,nt*na*nc
        self.order=np.moveaxis(np.arange(s.size).reshape(s.shape),1,0).ravel()
        active_rows=[[np.flatnonzero((g.R[0][x]!=0)|(g.R[1][x]!=0))
                      for x in range(len(g.labels))] for g in gs]
        radius=max(len(a)-1 for rows in active_rows for a in rows)
        self.cut=radius
        if not 0<self.cut<nr:raise ValueError(('no nonempty periodic border/interior',radius,nr))
        self.nb=self.cut*self.block_size
        self.ni=s.size-self.nb
        self.bandwidth=min(self.ni-1,(radius+1)*self.block_size-1)
        self.border=np.zeros((self.nb,self.nb),order='F')
        self.cross=np.zeros((self.ni,self.nb),order='F')
        self.band=np.zeros((self.bandwidth+1,self.ni),order='F')
        m=self.block_size
        self.local_difference=np.arange(m)[:,None]-np.arange(m)[None,:]
        self.local_columns=np.arange(m)[None,:]
        self.tri=np.tril_indices(m)
        start=time.monotonic()
        root2=np.sqrt(2.)
        for ig,(g,z,w,rows) in enumerate(zip(gs,obs,weights,active_rows,strict=True)):
            v,u=z[2],z[3]
            for x,active in enumerate(rows):
                interior=active[active>=self.cut]
                if len(interior) and interior[-1]-interior[0]>radius:
                    raise ValueError('literal periodic support escapes the retained full band')
                vv,uu=v[:,x],u[:,x]
                ll,bb,mm=(a[x][None,:,None] for a in (g.l,g.b,g.m))
                av=np.stack((ll*vv,(ll*uu+bb*vv)/root2,bb*uu),axis=2)
                au=np.stack((np.zeros_like(vv),mm*vv/root2,mm*uu),axis=2)
                sw=np.sqrt(w[:,x])[:,:,None,None,None]
                jv=(np.einsum('ua,huqc->huqac',g.U[0],av,optimize=True)*sw).reshape(len(g.h),-1,na*nc)
                ju=(np.einsum('ua,huqc->huqac',g.U[1],au,optimize=True)*sw).reshape(len(g.h),-1,na*nc)
                hh=(jv.transpose(0,2,1)@jv,jv.transpose(0,2,1)@ju,ju.transpose(0,2,1)@ju)
                tvv,tvu,tuu=[np.einsum('ht,hs,hab->tasb',g.T,g.T,h,optimize=True).reshape(m,m) for h in hh]
                r0,r1=g.R[0][x],g.R[1][x]
                for ip,p in enumerate(active):
                    for q in active[:ip+1]:
                        block=(r1[p]*r1[q]*tvv+r1[p]*r0[q]*tvu+
                               r0[p]*r1[q]*tvu.T+r0[p]*r0[q]*tuu)
                        self.add_block(int(p),int(q),block)
                if (x+1)%40==0 or x+1==len(rows):
                    R.emit('actual-complete-periodic-normal-assembly',grid=ig+1,
                           radial_rows=x+1,total_radial_rows=len(rows),
                           unknowns=s.size,block_size=m,border_unknowns=self.nb,
                           interior_bandwidth=self.bandwidth,
                           elapsed_seconds=time.monotonic()-start,
                           max_rss_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
            if hasattr(g,'release_linear'):g.release_linear(z)
        self.border[np.diag_indices(self.nb)]+=regularization**2
        self.band[0]+=regularization**2
        coordinate=np.broadcast_to(scale[...,None],s.shape).ravel()[self.order]
        sb,si=coordinate[:self.nb],coordinate[self.nb:]
        self.border*=sb[:,None];self.border*=sb[None,:]
        self.cross*=si[:,None];self.cross*=sb[None,:]
        for k in range(self.bandwidth+1):self.band[k,:self.ni-k]*=si[k:]*si[:self.ni-k]
        self.bytes=self.border.nbytes+self.cross.nbytes+self.band.nbytes
        R.emit('assembled-literal-complete-periodic-normal',unknowns=s.size,
               border_unknowns=self.nb,interior_unknowns=self.ni,
               interior_bandwidth=self.bandwidth,bytes=self.bytes,
               actual_points=sum(g.npoints for g in gs),all_couplings_retained=True,
               elapsed_seconds=time.monotonic()-start)

    def add_block(self,p,q,block):
        m=self.block_size
        if p<self.cut:
            rp,cq=slice(p*m,(p+1)*m),slice(q*m,(q+1)*m)
            self.border[rp,cq]+=block
            if p!=q:self.border[cq,rp]+=block.T
        elif q<self.cut:
            self.cross[(p-self.cut)*m:(p-self.cut+1)*m,q*m:(q+1)*m]+=block
        else:
            col=(q-self.cut)*m
            if p==q:
                i,j=self.tri
                self.band[i-j,col+j]+=block[i,j]
            else:
                self.band[(p-q)*m+self.local_difference,col+self.local_columns]+=block

    def matvec(self,x):
        y=np.asarray(x)[self.order]
        b,i=y[:self.nb],y[self.nb:]
        z=np.r_[self.border@b+self.cross.T@i,
                self.cross@b+dsbmv(self.bandwidth,1.,self.band,i,lower=1)]
        out=np.empty_like(z);out[self.order]=z
        return out

    def verify(self,normal):
        rng=np.random.default_rng(1201260301)
        errors=[]
        for _ in range(2):
            x=rng.normal(size=len(self.order))
            a,b=self.matvec(x),normal(x)
            errors.append(float(np.max(abs(a-b))/max(1.,float(np.max(abs(b))))))
        if max(errors)>3e-11:raise ArithmeticError(('complete band differs from the actual J and adjoint',errors))
        R.emit('actual-complete-normal-independent-matvec-check',relative_errors=errors,
               physical_variables=len(self.order),synthetic_matrix=False)
        return errors

    def factor(self):
        start=time.monotonic()
        self.factor_i=cholesky_banded(self.band,lower=True,overwrite_ab=True,check_finite=True)
        del self.band
        self.green=cho_solve_banded((self.factor_i,True),self.cross,check_finite=False)
        schur=self.border-self.cross.T@self.green
        symmetry=float(np.max(abs(schur-schur.T))/max(1.,float(np.max(abs(schur)))))
        if symmetry>3e-11:raise ArithmeticError(('complete Schur asymmetry',symmetry))
        self.factor_b=cho_factor(np.asfortranarray((schur+schur.T)*.5),lower=True,
                                 overwrite_a=True,check_finite=True)
        del self.border,self.cross,schur
        gc.collect()
        R.emit('factorized-literal-complete-periodic-normal',unknowns=len(self.order),
               border_unknowns=self.nb,interior_unknowns=self.ni,
               symmetry=symmetry,elapsed_seconds=time.monotonic()-start,
               max_rss_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
        return self

    def __call__(self,rhs):
        rhs=np.asarray(rhs)
        if rhs.ndim not in (1,2) or rhs.shape[0]!=len(self.order):raise ValueError('foreign complete right hand side')
        ordered=rhs[self.order]
        b,i=ordered[:self.nb],ordered[self.nb:]
        xb=cho_solve(self.factor_b,b-self.green.T@i,check_finite=False)
        xi=cho_solve_banded((self.factor_i,True),i,check_finite=False)-self.green@xb
        out=np.empty_like(rhs);out[self.order]=np.concatenate((xb,xi),axis=0)
        return out


class CompletePhysicalRiesz:
    method='literal-complete-periodic-normal-inverse'
    def __init__(self,s,c,scale,inverse):
        self.shape,self.field=s.shape,B.sha(c)
        self.scale=np.broadcast_to(scale[...,None],s.shape).ravel().copy()
        self.inverse=inverse

    def apply(self,rhs):return self.scale*self.inverse(self.scale*np.asarray(rhs).ravel())

    def contact_map(self,jac,c,scale):
        if c.shape!=self.shape or B.sha(c)!=self.field or not np.array_equal(
                np.broadcast_to(scale[...,None],self.shape).ravel(),self.scale):
            raise ValueError('foreign physical contact matrix or scaling')
        white=jac.multiply(self.scale).tocsr()
        n=jac.shape[0];gram=np.empty((n,n))
        for a in range(0,n,32):
            b=min(a+32,n)
            gram[:,a:b]=white@self.inverse(white[a:b].T.toarray())
        symmetry=float(np.max(abs(gram-gram.T))/max(1.,float(np.max(abs(gram)))))
        if symmetry>3e-9:raise ArithmeticError(('full inverse contact Gram symmetry',symmetry))
        gram=(gram+gram.T)*.5
        R.emit('actual-complete-periodic-normal-riesz-contact-gram',rows=n,
               unknowns=c.size,relative_symmetry=symmetry,all_couplings_retained=True)
        return gram,lambda weights:self.apply(jac.T@weights)


def constrained_solve(inverse,normal,b,ell,target):
    """Solve the actual one-halfspace quadratic and verify its true KKT residual."""
    x=inverse(b)
    raw_prediction=float(ell@x)
    constrained=raw_prediction<target
    q=inverse(ell) if constrained else None
    denominator=float(ell@q) if constrained else None
    if constrained and denominator<=0:raise ArithmeticError('nonpositive material Schur denominator')
    if constrained:x+=q*((target-float(ell@x))/denominator)
    ell2=float(ell@ell)
    project=lambda v:v-ell*(float(ell@v)/ell2)
    norm=(np.linalg.norm(project(b-normal(target*ell/ell2))) if constrained else np.linalg.norm(b))
    norm=max(float(norm),1e-300)
    for refinement in range(6):
        r=b-normal(x)
        relative=float(np.linalg.norm(project(r) if constrained else r)/norm)
        if relative<=2e-9:break
        if refinement==5:
            raise ArithmeticError(('literal full direct normal solve did not reach tolerance',relative))
        d=inverse(r)
        if constrained:d+=q*((target-float(ell@x)-float(ell@d))/denominator)
        x+=d
    if constrained and abs(float(ell@x)-target)>1e-9:raise ArithmeticError('literal full direct material equality')
    increment=float(ell@x)
    slack=increment-target
    multiplier=-float(ell@r)/ell2 if constrained else 0.
    kkt=float(np.linalg.norm(r+multiplier*ell)/max(
        float(np.linalg.norm(b))+abs(multiplier)*np.sqrt(ell2),1e-300))
    primal_violation=max(0.,-slack)
    dual_violation=max(0.,-multiplier)
    dual_tolerance=64*np.finfo(float).eps*max(1.,float(np.linalg.norm(b))/np.sqrt(ell2),abs(multiplier))
    complementary=abs(multiplier*slack)
    if (primal_violation>1e-11*max(1.,abs(target),abs(increment)) or
            dual_violation>dual_tolerance or kkt>2e-9 or
            complementary>1e-11*max(1.,abs(multiplier*target))):
        raise ArithmeticError(('actual full KKT feasibility',primal_violation,
                               dual_violation,kkt,complementary))
    return x,dict(constrained=bool(constrained),raw_predicted_increment=raw_prediction,
                  projected_normal_relative=relative,refinement_steps=refinement,
                  predicted_increment=increment,actual_solver_tolerance=2e-9,
                  material_multiplier=multiplier,primal_violation=primal_violation,
                  dual_violation=dual_violation,full_KKT_relative=kkt,
                  complementary_slackness_error=complementary)


def solve_direction(gs,obs,c,regularization,hot,iterations):
    solve_direction.contact_riesz=None
    s=gs[0].s
    weights,scale=P.weights_and_scale(gs,obs,regularization,hot)
    normal=P.normal_operator(gs,obs,weights,scale,regularization)
    full=CompleteNormal(gs,obs,weights,scale,regularization)
    full.verify(normal);full.factor()
    b=np.zeros(s.shape);rhsnorm2=0.
    for g,z,w in zip(gs,obs,weights,strict=True):
        b-=g.tangent_adjoint(z[1]*w[...,None],z[2],z[3])
        rhsnorm2+=float(np.sum(w[...,None]*z[1]**2))
    b=(b*scale[...,None]).ravel()
    material,gradient=getattr(s,'optimization_material',s.registration)(c,True)
    ell=(gradient*scale[...,None]).ravel()
    if float(ell@ell)<1e-25:raise ArithmeticError('degenerate literal material covector')
    target=s.material_floor+getattr(s,'material_headroom',.00015)-material
    x,report=constrained_solve(full,normal,b,ell,target)
    direction=x.reshape(s.shape)*scale[...,None]
    residual2=regularization**2*float(np.sum(direction**2))
    for g,z,w in zip(gs,obs,weights,strict=True):
        row=g.tangent(direction,z[2],z[3])+z[1]
        residual2+=float(np.sum(w[...,None]*row**2))
    solve_direction.contact_riesz=CompletePhysicalRiesz(s,c,scale,full)
    R.emit('actual-literal-complete-periodic-normal-direction',field=B.sha(c),
           parent=s.identity(),solver='full-periodic-band-Schur-Cholesky',
           unknowns=s.size,actual_points=sum(g.npoints for g in gs),
           regularization=regularization,hot=hot,material_before=material,
           material_witness=getattr(s,'material_witness','weighted-all-O3-rms'),
           predicted_material=material+float(ell@x),
           relative_residual=float(np.sqrt(residual2/rhsnorm2)),
           direction=B.sha(direction),source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
           original_iteration_limit=iterations,**report,whole_continuous_proof=False)
    return direction
