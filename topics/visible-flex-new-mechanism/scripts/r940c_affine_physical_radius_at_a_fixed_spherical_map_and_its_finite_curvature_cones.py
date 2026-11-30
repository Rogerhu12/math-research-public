"""Finite metric and physical principal-curvature cones for an affine radial displacement at a fixed angular map."""
import numpy as np
from scipy import sparse
from scipy.optimize import linprog
from r935_whole_core_sparse_cartesian_spline_differential import scaled
from r940c_quadratic_darboux_residual_and_consistent_spherical_direction_two_jets import dotjets,power,times
from r940c_elimination_of_the_radius_at_the_actual_spherical_directions import sphere,selected
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


class DirectRadius:
    def __init__(self,w,sp,q,c):
        self.w=w;self.sp=sp;self.q=np.array(q,copy=True);self.c=np.array(c,copy=True)
    def six(self,k,t,p):
        z=self.w.six(k,t,p).copy();z[:,0]-=self.c
        raw=np.stack([a@self.q for a in self.sp.at(k,t,p)],axis=1)
        P,_=sphere(z+raw[:,:,1:]);R=power(dotjets(z,z),.5)+raw[:,:,0]
        if np.any(R[:,0]<=0):raise ValueError('nonpositive trial radial function')
        Y=times(R,P);Y[:,0]+=self.c
        return Y


def six_column(raw,P,j):
    M,T,V,A,B,C=raw;x,vt,vp,tt,tp,pp=P[:,:,j].T
    return (scaled(T,x)+scaled(M,vt),scaled(V,x)+scaled(M,vp),
            scaled(A,x)+2*scaled(T,vt)+scaled(M,tt),
            scaled(B,x)+scaled(T,vp)+scaled(V,vt)+scaled(M,tp),
            scaled(C,x)+2*scaled(V,vp)+scaled(M,pp))


def shear(a,b,c,p,q,u,v):
    return scaled(a,p*u)+scaled(b,p*v+q*u)+scaled(c,q*v)


def produce_fields(rows,angular,sp):
    pieces=[];Yall=[];scales=[]
    for k,t,p,geo,Y,z,P,I,w,raw,old in rows:
        v=np.stack([s@angular for s in raw],axis=1)
        pv,_=sphere(z+v); yy=times(power(dotjets(z,z),.5),pv)
        _,_,m,_,_=geo;D=geo[0]
        pieces.append([six_column(raw,pv,j) for j in range(3)])
        Yall.append(yy);scales.append(np.column_stack((m,D)))
    col=[[sparse.vstack([a[d][j] for a in pieces],format='csr') for j in range(5)] for d in range(3)]
    return np.concatenate(Yall),np.vstack(scales),col


def align(Y,col,scale):
    T=Y[:,1:3];raw=Y[:,3:]
    I=T@T.swapaxes(1,2);L=np.linalg.inv(np.linalg.cholesky(I))
    N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
    ii=np.einsum('ni,nki->nk',N,raw)
    s=L@ii[:,[0,1,1,2]].reshape(-1,2,2)@L.swapaxes(1,2)
    eig,V=np.linalg.eigh(s);W=V.swapaxes(1,2)@L
    tang=W@T
    raw_matrix=raw[:,[0,1,1,2]].reshape(-1,2,2,3)
    rr=np.einsum('nai,nijv,nbj->nabv',W,raw_matrix,W).reshape(-1,4,3)[:,[0,1,3]]
    Gamma=rr@T.swapaxes(1,2)@np.linalg.inv(I)
    H=rr-Gamma@T
    dl=[[],[],[]];dt=[[],[]];dA=[[],[]]
    for j in range(3):
        a,b,h,l,k=col[j]
        for i in range(2):
            dt[i].append(scaled(a,W[:,i,0])+scaled(b,W[:,i,1]))
            dA[i].append(scaled(col[j][i],1/scale[:,i]))
        for d,(i,f) in enumerate(((0,0),(0,1),(1,1))):
            hh=shear(h,l,k,W[:,i,0],W[:,i,1],W[:,f,0],W[:,f,1])
            dl[d].append(hh-scaled(a,Gamma[:,d,0])-scaled(b,Gamma[:,d,1]))
    A=T/scale[:,:,None];U,S,Vh=np.linalg.svd(A,full_matrices=False)
    return A,U@Vh,dA,tang,dt,H,dl


def delta(coeff,x):
    return np.stack([np.column_stack([a@x for a in group]) for group in coeff],axis=1)


def dot_matrix(parts,normal):
    return sum((scaled(A,normal[:,i]) for i,A in enumerate(parts)),sparse.csr_matrix(parts[0].shape))


def tangent_row(parts,v,axis):
    return scaled(dot_matrix(parts[0],axis),v[:,0])+scaled(dot_matrix(parts[1],axis),v[:,1])


def cone_values(data,q,eta,rho,cap):
    A,U,dA,T,dT,H,dH=data
    X=A+delta(dA,q);newT=T+delta(dT,q);newH=H+delta(dH,q);out=[]
    ax=np.sqrt(1+eta);lo=np.sqrt(max(0.,1-eta))
    orders=(('g-upper',X,None,ax),('g-lower',X,U,lo),('physical-tangent',newT,T,rho))
    for label,Z,W,bound in orders:
        if W is None:
            v=np.linalg.eigh(Z@Z.swapaxes(1,2))[1][:,:,1]
            tv=np.einsum('ni,nij->nj',v,Z);n=np.linalg.norm(tv,axis=1);axis=tv/np.maximum(n,1e-12)[:,None]
            ex=n-bound;der=tangent_row(dA,v,axis)
        else:
            Q=Z@W.swapaxes(1,2);ev,V=np.linalg.eigh((Q+Q.swapaxes(1,2))/2);v=V[:,:,0]
            axis=np.einsum('ni,nij->nj',v,W);der=-tangent_row(dA if label=='g-lower' else dT,v,axis)
            ex=bound-ev[:,0]
        out.append((label,ex,der))
    for side in (0,2):
        for sign in (-1,1):
            h=newH[:,side]+sign*newH[:,1];n=np.linalg.norm(h,axis=1);u=h/np.maximum(n,1.e-12)[:,None]
            der=dot_matrix([a+sign*b for a,b in zip(dH[side],dH[1],strict=True)],u)
            out.append((f'physical-second-{side}-{sign}',n-cap*rho**2,der))
    return out


@measured('true_affine_radial_space_two_metric_spectra_and_four_physical_principal_curvature_cones')
def solve_cones(world,sp,groups,c,angular,eta0,tau):
    rows=selected(world,sp,groups,c)
    Y,scale,col=produce_fields(rows,angular,sp)
    dat=align(Y,col,scale);tr=[];results=[]
    for eta,rho in ((.85*eta0,.982),(.70*eta0,.988),(.94*eta0,.993)):
        x=np.zeros(sp.size);const=[];lhs=[];history=[];winner=None
        cap=.9975/tau
        for it in range(6):
            rows=cone_values(dat,x,eta,rho,cap)
            current=max(float(np.max(a)) for _,a,_ in rows)
            history.append(dict(iteration=it,eta_curvature_max_violation=current,
                                per_class={k:float(a.max()) for k,a,_ in rows}))
            if it and (winner is None or current<winner[0]):winner=(current,x.copy())
            if current<2e-6:break
            for k,a,d in rows:
                sel=np.argsort(a)[-45:];sel=sel[a[sel]>-1e-4]
                if not len(sel):continue
                dd=d[sel];lhs.append(sparse.hstack((dd,-np.ones((len(sel),1))),format='csr'))
                const.append(np.asarray(dd@x-a[sel]))
            if not lhs:break
            sol=linprog(np.r_[np.zeros(sp.size),1.],A_ub=sparse.vstack(lhs,format='csr'),b_ub=np.concatenate(const),
                        bounds=[(-.18,.18)]*sp.size+[(0,None)],method='highs',options={'time_limit':12.})
            history[-1]['LP']=sol.message
            if not sol.success:break
            x=sol.x[:-1]
        if winner is not None:
            r,q=winner;results.append((np.column_stack((q,angular)),dict(affine_radius=True,goal_eta=eta,rho=rho,cone_excess=r)))
        tr.append(dict(eta=eta,rho=rho,sampled_rows=len(Y),unknowns=sp.size,iterations=history))
    return results,tr
