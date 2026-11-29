#!/usr/bin/env python3
"""Banded Gauss--Newton derivative for the moving diagonal angular-mean target."""
import numpy as np


def metric_blocks(E,F,G,e,g,dE,dF,dG):
    """Differentiate E/e-1, sqrt(2/(eg))*F, G/g-1 on one radius.

    e=mean(E), g=mean(G) over the same angles. Each derivative column
    is one currently supported radial/angular coefficient.
    """
    re,rg=dE/e,dG/g
    de_over_e=re.mean(axis=0)
    dg_over_g=rg.mean(axis=0)
    cf=np.sqrt(2/(e*g))
    return (re-(E/e)[:,None]*de_over_e,
            cf*(dF-.5*F[:,None]*(de_over_e+dg_over_g)),
            rg-(G/g)[:,None]*dg_over_g)


def normal_system(band,model,x,target,opts):
    """Assemble the dynamic-target normal system, preserving the original penalties.

    `band` is 3f95_short_banded_bridge. Frozen-target fits continue to use
    that module's original normal_system. LM line search holds the current
    peak weights fixed and evaluates the moving target anew at each trial.
    """
    (P,V,U,A,B,D,n,area),met,op,supp,dirs=band.arrays(model,x,target)
    E=(V*V).sum(axis=-1)
    F=(V*U).sum(axis=-1)
    G=(U*U).sum(axis=-1)
    expected=np.stack((E.mean(axis=1),G.mean(axis=1)),axis=1)
    if not np.array_equal(target,expected) or np.any(expected<=0):
        raise ValueError('Expected the two positive current angular means on the same grid')
    w=1+opts.peak_weight*(op/max(op.max(),1e-18))**2
    rad0,ang0=model.factors[0,0]
    radial_count,channels=rad0.shape[1],ang0.shape[2]
    width=min(6,radial_count)*channels
    H=np.zeros((width,radial_count*channels))
    grad=np.zeros(radial_count*channels)
    for i in range(model.shape[0]):
        mask=np.any(np.stack([model.factors[a,0][0][i]!=0 for a in range(3)]),axis=0)
        active_radial=np.flatnonzero(mask)
        if not active_radial.size:
            continue
        # Include zero columns inside the support interval, if any. Banded
        # offsets below then index actual coefficient differences.
        ids=np.arange(active_radial[0],active_radial[-1]+1)
        if len(ids)>6:
            raise ValueError('Unexpected quintic radial support wider than six rows')
        flat=(ids[:,None]*channels+np.arange(channels)).ravel()

        def dot(row,key):
            vr,ang=model.factors[key]
            value=np.einsum('uc,uck->uk',row,ang)
            return (value[:,None,:]*vr[i,ids][None,:,None]).reshape(len(value),-1)

        dE=2*dot(V[i],(1,0))
        dF=dot(U[i],(1,0))+dot(V[i],(0,1))
        dG=2*dot(U[i],(0,1))
        e,g=target[i]
        blocks=metric_blocks(E[i],F[i],G[i],e,g,dE,dF,dG)
        J=[j*w[i,:,None] for j in blocks]
        residuals=[met[i,:,b]*w[i] for b in range(3)]
        # The objective's optional support is -P.n. R347 axial support is
        # evaluated separately by the design observer. The active design has sw=0.
        active=supp[i]<opts.support
        if opts.sw and active.any():
            tangent=-(P[i]-n[i]*(P[i]*n[i]).sum(axis=1)[:,None])/area[i,:,None]
            j=dot(-n[i],(0,0))+dot(np.cross(U[i],tangent),(1,0))+dot(np.cross(tangent,V[i]),(0,1))
            J.append(opts.sw*j[active])
            residuals.append(opts.sw*(supp[i,active]-opts.support))
        for y,z,speed,acc,speed2,k in dirs:
            active=abs(k[i])>opts.kappa
            if not opts.kw or not active.any():
                continue
            tangent=(acc[i]-n[i]*(acc[i]*n[i]).sum(axis=1)[:,None])/area[i,:,None]
            j=dot(np.cross(U[i],tangent)-2*(k[i]*y[i])[:,None]*speed[i],(1,0))
            j+=dot(np.cross(tangent,V[i])-2*(k[i]*z[i])[:,None]*speed[i],(0,1))
            for scalar,key in ((y[i]**2,(2,0)),(2*y[i]*z[i],(1,1)),(z[i]**2,(0,2))):
                j+=dot(n[i]*scalar[:,None],key)
            J.append(opts.kw*j[active]/speed2[i,active,None])
            residuals.append(opts.kw*(k[i,active]-np.clip(k[i,active],-opts.kappa,opts.kappa)))
        M=np.concatenate(J)
        r=np.concatenate(residuals)
        sub=M.T@M
        grad[flat]+=M.T@r
        for offset in range(len(flat)):
            H[offset,flat[:len(flat)-offset]]+=sub.diagonal(offset)
    return H,grad,w


def self_test():
    """Independent complex-step Jacobian of the nonlinear mean and scales."""
    rng=np.random.default_rng(346349)
    V=rng.normal(size=(11,3))+[1.4,.2,-.15]
    U=rng.normal(size=(11,3))+[.3,1.7,.25]
    dV=rng.normal(size=(11,3,7))
    dU=rng.normal(size=(11,3,7))
    dV[:,:,0],dU[:,:,0]=V,U
    def raw(v,u):
        return (v*v).sum(axis=1),(v*u).sum(axis=1),(u*u).sum(axis=1)
    def rows(v,u):
        e,f,g=raw(v,u)
        return np.stack((e/e.mean()-1,np.sqrt(2/(e.mean()*g.mean()))*f,g/g.mean()-1),axis=1)
    E,F,G=raw(V,U)
    dot=lambda a,b:np.einsum('uc,uck->uk',a,b)
    right=np.stack(metric_blocks(E,F,G,E.mean(),G.mean(),2*dot(V,dV),
                                 dot(U,dV)+dot(V,dU),2*dot(U,dU)),axis=1)
    oracle=np.stack([rows(V+1j*1e-25*dV[:,:,j],U+1j*1e-25*dU[:,:,j]).imag/1e-25
                     for j in range(dV.shape[2])],axis=2)
    error=float(np.max(np.abs(oracle-right)))
    scale_null=float(np.max(np.abs(right[:,:,0])))
    if error>1e-12 or scale_null>1e-12:
        raise ArithmeticError((error,scale_null))
    return dict(complex_step_max_abs=error,common_scale_null_max_abs=scale_null)


if __name__=='__main__':
    import json
    print(json.dumps(self_test(),allow_nan=False))
