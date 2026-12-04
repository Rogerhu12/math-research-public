"""Minimax rows for the Gaussian curvature of the Cartesian immersion and its signed positive islands."""
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
import r938_exchange_the_actual_metric_curvature_and_moving_normal_ball_extrema_of_the_frozen_spindle_world as old

sp=old.sp


def geometry_and_errors(W,param,B,sign):
    p,v,acc,lam,prime=param
    T,U,N,area,E,V,k,axes=old.features(W,p,lam)
    a=sp.dot(N,W[3])/lam**2
    b=sp.dot(N,W[4])/(lam*p)
    c=sp.dot(N,W[5])/p**2
    K=(a*c-b*b)/area**2
    target=(v*prime-acc*lam)/(lam**3*p)
    index=0 if sign==1 else 1
    deficit=np.where(target>0,target/B**2-sign*k[:,index]/B,-np.inf)
    return (T,U,N,area,k,axes,a,b,c,K,target,index),np.abs(K-target)/B**2,deficit


def cartesian_rows(g,ids,weights):
    basis=g.basis
    out=np.zeros((len(ids),3,basis.n))
    for xyz in range(3):
        for order,coef in zip(sp.ORD,weights,strict=True):
            if coef is not None:
                out[:,xyz]+=coef[:,xyz,None]*basis.matrix(g.f,*order,xyz,ids)
    return out.reshape(len(ids),-1)


def derivative_columns(g,W,f,ids,mode,B,sign):
    T,U,N,area,k,axes,a,b,c,K,target,which=f
    p,_,_,lam,_=g.param
    t,u,n,d=T[ids],U[ids],N[ids],area[ids]
    P,L=p[ids],lam[ids]
    if mode=='gauss':
        A,Bm,C,Kg=a[ids],b[ids],c[ids],K[ids]
        e,h,g1=sp.dot(t,t),sp.dot(t,u),sp.dot(u,u)
        zt=C/L**2;zm=-2*Bm/(L*P);zu=A/P**2
        w=zt[:,None]*W[3,ids]+zm[:,None]*W[4,ids]+zu[:,None]*W[5,ids]
        w=(w-sp.dot(w,n)[:,None]*n)/d[:,None]
        qt=np.cross(w,u)-2*Kg[:,None]*(g1[:,None]*t-h[:,None]*u)
        qu=np.cross(t,w)-2*Kg[:,None]*(e[:,None]*u-h[:,None]*t)
        scale=1/(d**2*B**2)
        return (None,qt*(scale/L)[:,None],qu*(scale/P)[:,None],(zt*scale)[:,None]*n,
                (zm*scale)[:,None]*n,(zu*scale)[:,None]*n)
    # For the minimum signed generalized eigenvalue, differentiation uses its actual
    # first-form unit eigenvector. At multiplicity this is one active Rayleigh direction.
    ka=k[ids,which];aa,bb=axes[ids,:,which].T
    at,bu=aa/L,bb/P
    vel=at[:,None]*W[1,ids]+bu[:,None]*W[2,ids]
    s2=at[:,None]**2*W[3,ids]+(2*at*bu)[:,None]*W[4,ids]+bu[:,None]**2*W[5,ids]
    wn=(s2-sp.dot(s2,n)[:,None]*n)/(d*L*P)[:,None]
    qt=np.cross(wn,W[2,ids])-2*(ka*at)[:,None]*vel
    qu=np.cross(W[1,ids],wn)-2*(ka*bu)[:,None]*vel
    sc=-sign/B
    return (None,sc*qt,sc*qu,(sc*at**2)[:,None]*n,(2*sc*at*bu)[:,None]*n,(sc*bu**2)[:,None]*n)


def rows(grid,W,B,H,op,check):
    C,V,F=old.physical_rows(grid,W,B,H,op)
    f,gauss,definite=geometry_and_errors(W,grid.param,B,op['positive_sign'])
    raw=(f[9]-f[10])/B**2
    rows=[C];vals=[V];families=[F];diagnostic=[]
    def append(mode,ids,sg,base,fam):
        if not len(ids):return
        w=derivative_columns(grid,W,f,ids,mode,B,op['positive_sign'])
        mat=cartesian_rows(grid,ids,w)*sg
        rows.append(mat);vals.append(base);families.append(np.full(len(ids),fam,dtype=int))
        if check:
            # Check the same selected world variations at a fixed material label.
            ncol=mat.shape[1];vec=np.sin(np.arange(ncol)*.137+.93);vec/=np.linalg.norm(vec)
            D=grid.change(vec)[:,ids]
            test=min(2e-5,1e-5/max(1.,np.max(np.linalg.norm(D,axis=2))))
            sub=tuple(x[ids] for x in grid.param)
            def val(q):
                fs,_,df=geometry_and_errors(q,sub,B,op['positive_sign'])
                return (fs[9]-fs[10])/B**2*sg if mode=='gauss' else df
            diff=(val(W[:,ids]+test*D)-val(W[:,ids]-test*D))/(2*test)
            use=np.ones(len(ids),dtype=bool) if mode=='gauss' else abs(f[4][ids,1]-f[4][ids,0])>1e-5
            diagnostic.append(dict(family=fam,sign=sg,rows=int(use.sum()),step=test,
                  derivative_error=float(np.max(abs(diff-mat@vec)[use],initial=0.)),
                  maximum_slope=float(np.max(abs(mat@vec),initial=0.))))
    for sg in (-1,1):
        ids=old.worst(sg*raw,grid.s,grid.u,op,op['gauss_sites'])
        append('gauss',ids,sg,sg*raw[ids],5)
    good=np.flatnonzero(np.isfinite(definite))
    ids=good[old.worst(definite[good],grid.s[good],grid.u[good],op,op['positive_sites'])]
    append('signed',ids,1,definite[ids],6)
    return np.vstack(rows),np.concatenate(vals),np.concatenate(families),diagnostic


def readings(grid,W,B,H,op):
    phys,_=grid.read(W,B,op)
    f,gauss,df=geometry_and_errors(W,grid.param,B,op['positive_sign'])
    i,j=int(np.argmax(gauss)),int(np.argmax(df))
    return np.r_[phys['peak'],gauss[i],max(0.,df[j])],dict(physical=phys,
        absolute_Gauss=float(gauss[i]*B**2),signed_deficit=float(df[j]*B),
        gauss_site=[float(grid.s[i]),float(grid.u[i]),float(f[9][i]),float(f[10][i])],
        signed_site=[float(grid.s[j]),float(grid.u[j]),float(f[4][j,0]),float(f[4][j,1]),float(f[10][j])],
        positive_sites=int(np.isfinite(df).sum()),opposite_sample_count=int(np.sum((f[10]>0)&(op['positive_sign']*f[4][:,f[11]]<=0))))


def exchange(grids,states,peaks,B,H,op,it):
    info=[rows(g,W,B,H,op,it==0) for g,W in zip(grids,states,strict=True)]
    A=np.vstack([d[0] for d in info]);V=np.concatenate([d[1] for d in info]);F=np.concatenate([d[2] for d in info])
    scale=op['coefficient_size'][it%len(op['coefficient_size'])]/np.maximum(np.max(abs(A),axis=0),op['coefficient_floor'])
    ns=A.shape[1];nc=7;ep=np.eye(nc)[F]
    cuts=[np.column_stack((A*scale,-ep))];rhs=[-V]
    weights=np.array(op['merit_weights']);obj=np.r_[np.zeros(ns),weights]
    caps=np.maximum(peaks,np.array([np.max(V[F==j],initial=0.) for j in range(nc)]))+np.array(op['linear_slack'])
    bounds=[(-1,1)]*ns+[(0,float(x)) for x in caps]
    logs=[];proposal=None
    for ix in range(op['exchanges']):
        mat=csr_matrix(np.vstack(cuts));sol=linprog(obj,A_ub=mat,b_ub=np.concatenate(rhs),bounds=bounds,method='highs')
        log=dict(success=bool(sol.success),rows=mat.shape[0],message=str(sol.message));logs.append(log)
        if not sol.success:break
        proposal=sol.x[:ns]*scale
        log['epigraph']=sol.x[ns:].tolist()
        more=[];limits=[];tr=np.array(op['jet_trust'])
        for g in grids:
            D=g.change(proposal)
            for k,(dr,du) in enumerate(sp.ORD):
                mag=np.linalg.norm(D[k],axis=1)
                ids=old.worst(mag/tr[k],g.s,g.u,op,op['trust_sites'])
                ids=ids[mag[ids]>tr[k]*1.001]
                if len(ids):
                    ray=D[k,ids]/mag[ids,None]
                    J=np.concatenate([ray[:,a,None]*g.basis.matrix(g.f,dr,du,a,ids) for a in range(3)],axis=1)
                    more.append(np.column_stack((J*scale,np.zeros((len(ids),nc)))));limits.extend([tr[k]]*len(ids))
        log['additional_trust_cuts']=len(limits)
        if not limits or ix+1==op['exchanges']:break
        cuts+=more;rhs.append(np.asarray(limits))
    if proposal is not None:
        actual=np.max([np.linalg.norm(g.change(proposal),axis=2).max(axis=1) for g in grids],axis=0)
        shrink=min(1.,np.min(np.array(op['jet_trust'])/actual.clip(1e-16)))
        proposal*=shrink;logs[-1].update(unscaled_all_six=actual.tolist(),actual_scale=float(shrink))
    return proposal,logs,[d[3] for d in info]
