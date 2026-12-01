"""Low-memory block QR for the same undivided q151 Hermite residual."""
import numpy as np
from scipy.linalg import solve_triangular
from annulus_lobatto import R,W,physical,interpolated

def correction(model,t,state,scale,parameter_rhs=False):
    y,v=np.split(state,2,axis=1);n,k=y.shape;m=model.M;p=m+1;q=1+int(parameter_rhs)
    model.scale=scale;bc=model.bc(y[0],y[-1]);jl,jr=model.bc_jac(y[0],y[-1])
    h=np.diff(t);mid=(t[:-1]+t[1:])/2;ym,vm=interpolated(y,v,h,.5)
    basis=np.empty((n,k,m));part=np.empty((n,k,q));trans=np.empty((n-1,m,m));sources=np.empty((n-1,m,q))
    def frame(c,b):
        orth,tri=np.linalg.qr(c.T,mode='complete')
        return orth[:,p:],orth[:,:p]@solve_triangular(tri[:p].T,b,lower=True,check_finite=False)
    left=np.zeros((p,q));left[:,0]=bc[m:];basis[0],part[0]=frame(jl[m:],left)
    for i in range(0,n-1,12):
        j=min(n-1,i+12);sl=slice(i,j);neighbor=slice(i,j+1)
        fn,_,fyn,fvn=physical(model,t[neighbor],y[neighbor],v[neighbor],True)
        zn=np.linalg.solve(fvn,np.concatenate((fyn,fn[:,:,None]),axis=2))
        Z=zn[:,:,:k];w=zn[:,:,k:]
        f,_,fy,fv=physical(model,mid[sl],ym[sl],vm[sl],True);hh=h[sl,None,None]
        cv=hh*fy/8-fv/4;dv=-hh*fy/8-fv/4;L=fy/2-1.5*fv/hh-cv@Z[:-1];J=fy/2+1.5*fv/hh-dv@Z[1:]
        b=f-(cv@w[:-1]+dv@w[1:])[:,:,0]
        for a in range(i,j):
            z=a-i;orth,tr=np.linalg.qr(L[z]@basis[a],mode='complete')
            rhs=-L[z]@part[a];rhs[:,0]+=b[z];u=orth.T@np.hstack((rhs,J[z]))
            basis[a+1],part[a+1]=frame(u[m:,q:],u[m:,:q]);nextblock=u[:m,q:]
            back=solve_triangular(tr[:m],np.hstack((u[:m,:q]-nextblock@part[a+1],nextblock@basis[a+1])),check_finite=False)
            sources[a]=back[:,:q];trans[a]=back[:,q:]
    right=np.zeros((m,q));right[:,0]=bc[:m]
    if parameter_rhs:right[:,1]=model.H/(R*W)
    c=np.linalg.solve(jr[:m]@basis[-1],right-jr[:m]@part[-1])
    result=np.empty((n,2*k,q));dy=result[:,:k];dy[-1]=part[-1]+basis[-1]@c
    for i in range(n-2,-1,-1):
        c=sources[i]-trans[i]@c;dy[i]=part[i]+basis[i]@c
    del part,basis,sources,trans
    for i in range(0,n,12):
        sl=slice(i,i+12);f,_,fy,fv=physical(model,t[sl],y[sl],v[sl],True)
        rhs=-(fy@dy[sl]);rhs[:,:,0]+=f
        result[sl,k:]=np.linalg.solve(fv,rhs)
    if parameter_rhs:return result[:,:,0],result[:,:,1]
    return result[:,:,0]
