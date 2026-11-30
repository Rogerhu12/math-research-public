"""Sparse joint variations of B's spatial metric and its positive radial material on the true shell."""
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import lsmr
from r935_whole_core_sparse_cartesian_spline_differential import scaled
from r940b_released_radial_three_component_metric_and_shared_spatial_cones import (
    reference,position,orientation,matrix,values,gram,coord_rows)
from r940b_frozen_radial_metric_intrinsic_curvature_and_joint_whole_Cartesian_jet_fits import radial
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def rows(P,a,b,c):
    return sparse.hstack((scaled(P,a),scaled(P,b),scaled(P,c)),format='csr')


def curvature_differential(mat,c,k,t):
    # All derivatives are in this patch's true radial parameter. K is invariant under the radial twist.
    s,st,stt=position(k,t);lo,hi=mat.edges[[0,-1]];u=np.clip(s,lo,hi)
    P=mat.b(u);Py=mat.b(u,1)*st[:,None];Pyy=mat.b(u,2)*st[:,None]**2+mat.b(u,1)*stt[:,None]
    outside=(s<=lo)|(s>=hi);P[outside]=0.;Py[outside]=0.;Pyy[outside]=0.
    X=reference(k,t,np.zeros_like(t),False);r,rt,rtt=X[:,[0,1,3],0].T
    zt,ztt=X[:,[1,3],2].T;m0=np.hypot(rt,zt);m0t=(rt*rtt+zt*ztt)/m0
    a,b,d=(P@c).T;a=a+1.;d=d+1.;at,bt,dt=(Py@c).T;dtt=(Pyy@c)[:,2]
    h=a-b*b/d;ratio=b/d;ratio_t=bt/d-b*dt/d**2
    ht=at-2*ratio*bt+ratio**2*dt
    D,Dt,m,mt,_,_,K=radial(mat,c,k,t)
    chi=r/(2*np.sqrt(d));chit=rt/(2*np.sqrt(d))-r*dt/(4*d**1.5)
    chitt=rtt/(2*np.sqrt(d))-rt*dt/(2*d**1.5)-r*dtt/(4*d**1.5)+3*r*dt**2/(8*d**2.5)
    vv=m0/(2*np.sqrt(h));vvt=m0t/(2*np.sqrt(h))-m0*ht/(4*h**1.5)
    Z=0*P;dD=np.hstack((Z,Z,chi[:,None]*P))
    dDt=np.hstack((Z,Z,chit[:,None]*P+chi[:,None]*Py))
    dDtt=np.hstack((Z,Z,chitt[:,None]*P+2*chit[:,None]*Py+chi[:,None]*Pyy))
    dh=np.hstack((P,-2*ratio[:,None]*P,ratio[:,None]**2*P))
    dht=np.hstack((Py,-2*(ratio_t[:,None]*P+ratio[:,None]*Py),
                   2*(ratio*ratio_t)[:,None]*P+ratio[:,None]**2*Py))
    dm=vv[:,None]*dh;dmt=vvt[:,None]*dh+vv[:,None]*dht
    Dtt=-K*D*m*m+Dt*mt/m
    gradient=(-(K/D)[:,None]*dD-dDtt/(D*m*m)[:,None]+
             (mt[:,None]*dDt+Dt[:,None]*dmt)/(D*m**3)[:,None]+
             (2*Dtt/(D*m**3)-3*Dt*mt/(D*m**4))[:,None]*dm)
    return K,gradient


def eigen(A,M):
    S=np.linalg.inv(np.linalg.cholesky(M))
    lam,V=np.linalg.eigh(S@gram(A)@S.swapaxes(1,2))
    return lam,S.swapaxes(1,2)@V


def physical_principals(Y,matrices,Kcap):
    T=Y[:,1:3];H=Y[:,3:];N=np.cross(T[:,0],T[:,1]);area=np.linalg.norm(N,axis=1);N/=area[:,None]
    S=np.linalg.inv(np.linalg.cholesky(gram(T)))
    II=np.einsum('nki,ni->nk',H,N)[:,[0,1,1,2]].reshape(-1,2,2)
    vals,V=np.linalg.eigh(S@II@S.swapaxes(1,2));V=S.swapaxes(1,2)@V
    TT,PP,XX,XP,YY=matrices;T0,T1=T[:,0],T[:,1]
    equations=[]
    for col in range(2):
        k=vals[:,col];v=V[:,:,col];t,p=v.T
        D2=scaled(XX,t*t)+scaled(XP,2*t*p)+scaled(YY,p*p)
        TV=T0*t[:,None]+T1*p[:,None];h=H[:,0]*t[:,None]**2+2*H[:,1]*(t*p)[:,None]+H[:,2]*p[:,None]**2
        projected=(h-np.sum(N*h,axis=1)[:,None]*N)/area[:,None]
        a=np.cross(T1,projected)-2*(k*t)[:,None]*TV
        b=np.cross(projected,T0)-2*(k*p)[:,None]*TV
        J=coord_rows(D2,N)+coord_rows(TT,a)+coord_rows(PP,b)
        equations.append((k/Kcap,J/Kcap))
    return equations


@measured('B_joint_sparse_true_spectrum_and_both_current_physical_and_target_curvature_jacobians')
def directions(w,sp,mat,co,groups,tau,iteration):
    blocks=[];rhs=[];regular=[];reg_rhs=[];geom=[];intrinsic=[];checks=[];nm=mat.n*3;nx=sp.size*3
    checked=set()
    for group in groups:
        for k,t,p,g in group:
            Y=w.six(k,t,p);A=Y[:,1:3]/np.sqrt(g)[:,:,None];A[:,0]*=orientation(k);P=mat.at(k,t)
            lam,V=eigen(A,matrix(P,co));err=np.max(abs(lam-1),axis=1)
            pick=np.unique(np.r_[np.argsort(err)[-130:],np.linspace(0,len(t)-1,min(200,len(t)),dtype=int)])
            ids=np.unique(t,return_index=True)[1]
            pick=np.unique(np.r_[pick,ids]);Y,A,lam,V,err,t,p,g=tuple(q[pick] for q in (Y,A,lam,V,err,t,p,g));P=P[pick]
            _,dt,dp,dtt,dtp,dpp=sp.at(k,t,p)
            T=scaled(dt,orientation(k)/np.sqrt(g[:,0]));F=scaled(dp,1/np.sqrt(g[:,1]))
            U=A.swapaxes(1,2)@V
            weights=np.sqrt(.16+3.*(err/max(.01,float(err.max())))**4)/np.sqrt(len(err))
            for i,j,fac in ((0,0,1.),(0,1,np.sqrt(2.)),(1,1,1.)):
                a,b=V[:,:,i].T;c,d=V[:,:,j].T
                X=coord_rows(scaled(T,a)+scaled(F,b),U[:,:,j])+coord_rows(scaled(T,c)+scaled(F,d),U[:,:,i])
                M=scaled(rows(P,a*c,a*d+b*c,b*d),-.5*(lam[:,i]+lam[:,j]))
                blocks.append(scaled(sparse.hstack((X,M),format='csr'),weights*fac))
                residual=1.-lam[:,i] if i==j else np.zeros(len(Y))
                rhs.append(residual*weights*fac)
            Kcap=.995/tau
            for value,J in physical_principals(Y,(dt,dp,dtt,dtp,dpp),Kcap):
                use=np.flatnonzero(abs(value)>.68)
                if len(use):
                    P0=sparse.csr_matrix((len(use),nm))
                    geom.append((value[use],sparse.hstack((J[use],P0),format='csr')))
            if k not in checked:
                tt=np.unique(t);tt=tt[tt>.009] if k.endswith('flat') else tt
                if not len(tt):continue
                K,G=curvature_differential(mat,co,k,tt);z=np.cos(np.arange(nm)*.77+.21).reshape(3,-1).T/np.sqrt(nm)
                h=4e-6;v=G@z.T.ravel();fd=(radial(mat,co+h*z,k,tt)[-1]-radial(mat,co-h*z,k,tt)[-1])/(2*h)
                er=float(np.max(abs(fd-v)/np.maximum(1.,abs(v))));checks.append(dict(patch=k,signed_curvature_error=er))
                if not np.isfinite(er) or er>4e-5:raise ArithmeticError('target curvature differential mismatch')
                intrinsic.append((K*tau*tau,sparse.hstack((sparse.csr_matrix((len(K),nx)),
                    sparse.csr_matrix(G*tau*tau)),format='csr')));checked.add(k)
    J=sparse.vstack(blocks,format='csr');b=np.concatenate(rhs)
    n=mat.n;D2=sparse.diags((np.ones(n-2),-2*np.ones(n-2),np.ones(n-2)),(0,1,2),shape=(n-2,n))
    R=sparse.hstack((sparse.csr_matrix((3*(n-2),nx)),sparse.block_diag([D2]*3)),format='csr')
    found=[];labels=[]
    for geomwt,matwt,curvewt in ((.4,.06,.5),(1.6,.18,1.1),(.85,.45,1.6)):
        x=np.zeros(nx+nm);active_history=[]
        for _ in range(5):
            m=[J,matwt*R];r=[b,-matwt*(R@np.r_[np.zeros(nx),co.T.ravel()])]
            for entries,scale,bound in ((geom,geomwt,.972),(intrinsic,curvewt,.962)):
                nn=0
                for value,diff in entries:
                    vv=value+diff@x;bad=np.flatnonzero(abs(vv)>bound)
                    if not len(bad):continue
                    if len(bad)>120:bad=bad[np.argsort(abs(vv[bad]))[-120:]]
                    nn+=len(bad);h=scale/np.sqrt(len(bad));m.append(h*diff[bad]);r.append(h*(np.sign(vv[bad])*bound-value[bad]))
                active_history.append(nn)
            L=sparse.vstack(m,format='csr');target=np.concatenate(r)
            norm=np.maximum(.035,np.sqrt(np.asarray(L.power(2).sum(axis=0)).ravel()))
            result=lsmr(L@sparse.diags(1/norm),target,damp=.009,atol=3e-7,btol=3e-7,maxiter=240)
            y=result[0]/norm
            if not np.all(np.isfinite(y)):raise ArithmeticError('nonfinite true coupled correction')
            if np.max(abs(y-x))<3e-5:x=y;break
            x=.25*x+.75*y
        shape=x[:nx].reshape(3,-1).T;q=x[nx:].reshape(3,-1).T
        size=max(np.max(np.linalg.norm(shape,axis=1))/.22,np.max(abs(q))/.22,1.)
        found.append((shape/size,q/size))
        labels.append(dict(partial_rows=J.shape[0],columns=J.shape[1],physical_weight=geomwt,
            true_curvature_weight=curvewt,material_regularization=matwt,active_history=active_history,
            predicted_rms=float(np.sqrt(np.mean((J@(x/size)-b)**2)))))
    return found,dict(signed_target_checks=checks,iterations=labels)
