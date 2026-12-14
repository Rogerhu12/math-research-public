"""Whole physical position derivative at the new start, with the imposed spindle germ."""
import json,os
from pathlib import Path
import numpy as np
from scipy.sparse import csr_matrix,hstack,vstack,eye
from scipy.sparse.linalg import lsmr
from r940_evaluate_the_complete_new_initial_cap_with_two_oblique_physical_planes import Inclined
from r940_vary_the_complete_initial_cap_and_both_physical_return_disks_in_one_common_tensor_fit import fib,frames,unit,angles,gate,smooth,area_weight
from r940_actual_marked_parabolic_initial_sphere_and_protected_polar_output_positions import jet

def mask(P):
    s,v=angles(P);c=1.383+.323*np.exp(-(v/.185)**4)
    return (abs(s/c)**256+abs(v/1.009)**256)**(1./256)

def prescribed(P):
    s,v=angles(P);z=np.sin(v)
    # The polar logarithm is needed only in the strict interior of the cutoff.
    zz=np.clip(z,-.999,.999)
    c=np.cos(v)
    V=np.column_stack([c*(np.cos(s)+s*np.sin(s)),c*(np.sin(s)-s*np.cos(s)),z-np.arctanh(zz)])
    cutoff=1-smooth((mask(P)-1.018)/.27)
    return V*cutoff[:,None]

def basis(P,C,h):
    d=np.sqrt(np.maximum(0.,2-2*np.clip(P@C.T,-1.,1.)))/h
    return np.maximum(0,1-d)**4*(1+4*d)*gate(P)[:,None]

def matrices(obj,P,C,hs):
    s,v=angles(P);X,U,V,_=jet(obj,s,v)
    a=np.linalg.norm(np.cross(U,V),axis=1)
    e=np.linalg.norm(U,axis=1);f=np.sum(U*V,axis=1)/e**2
    ux=U/e[:,None];vx=(V-f[:,None]*U)*(e/a)[:,None]
    T,B=frames(P);eps=8.e-6
    c0=prescribed(P)
    def diff(fun,dir):return (fun(unit(P+eps*dir))-fun(unit(P-eps*dir)))/(2*eps)
    a0=diff(prescribed,T);b0=diff(prescribed,B)
    v0=(b0-f[:,None]*a0)*(e/a)[:,None];u0=a0/e[:,None]
    load=np.column_stack([2*np.sum(ux*u0,axis=1),np.sqrt(2)*np.sum(ux*v0+vx*u0,axis=1),2*np.sum(vx*v0,axis=1)])
    operators=[]
    for pts,h in zip(C,hs):
        fun=lambda p:basis(p,pts,h)
        du=diff(fun,T);dv=diff(fun,B)
        mv=csr_matrix((dv-f[:,None]*du)*(e/a)[:,None])
        mu=csr_matrix(du/e[:,None])
        parts=[[],[],[]]
        for k in range(3):
            parts[0].append(mu.multiply((2*ux[:,k])[:,None]))
            parts[1].append(mv.multiply((np.sqrt(2)*ux[:,k])[:,None])+mu.multiply((np.sqrt(2)*vx[:,k])[:,None]))
            parts[2].append(mv.multiply((2*vx[:,k])[:,None]))
        operators.append(vstack([hstack(row) for row in parts]))
    return hstack(operators).tocsr(),load.T.ravel(),a,mask(P)

def diag(op,load,coef,area,where):
    re=(op@coef+load).reshape(3,-1);x,f,z=re
    spec=(np.abs(x+z)+np.hypot(x-z,np.sqrt(2)*f))/2
    return dict(rms=float(np.sqrt(np.average(np.sum(re**2,axis=0),weights=area))),
                quantiles=np.quantile(spec,[.5,.9,.99,.999,1.]).tolist(),
                hard=float(spec[where<.999].max()),outer=float(spec[where>1.02].max()))

def main():
    size=int(os.environ['CENTERS'])
    base=Inclined(1400)
    init=[];hs=[]
    for n,h in [(110,.90),(size,min(.68,7.8/np.sqrt(size)))]:
        raw=fib(2*n,.315+n);init.append(raw[gate(raw)>.001]);hs.append(h)
    train=fib(5600,.45);test=fib(11900,1.249)
    fit,b,at,mask0=matrices(base,train,init,hs)
    val,d,av,mask1=matrices(base,test,init,hs)
    w=np.tile(np.sqrt(at/at.mean()),3)
    F=fit.multiply(w[:,None]).tocsr()
    scales=np.sqrt(np.asarray(F.power(2).sum(axis=0)).ravel());scales=np.maximum(scales,1.e-6)
    A=F.multiply(1/scales).tocsr();rows=[]
    for penalty in [.06,.012,.002]:
        sol=lsmr(A,-b*w,damp=penalty,atol=1e-7,btol=1e-7,maxiter=1300)
        coef=sol[0]/scales
        info=dict(centers=[len(v) for v in init],regularization=penalty,iterations=int(sol[2]),
                  coefficient_norm=float(np.linalg.norm(coef)),training=diag(fit,b,coef,at,mask0),
                  true_whole_disk_test=diag(val,d,coef,av,mask1))
        print('REAL_START_COMPLETE_LINEARIZED_METRIC',json.dumps(info),flush=True);rows.append(info)
    np.savez_compressed('initial-first-derivative.npz',coef=coef,c=base.c)
    Path('linearized-actual-full-disk.json').write_text(json.dumps(rows,indent=2))

if __name__=='__main__':main()
