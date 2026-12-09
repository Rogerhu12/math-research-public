"""Minimize the complete-disk Killing stream residual with a clamped boundary trace and differentiate its true position jets."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import lstsq

def flat_jets(jets,r,S):
    # jets may carry an extra trailing world direction; divide the radial/angular tensor by r only on the open quadrature grid.
    ext=(slice(None),)+(None,)*(jets.ndim-2);rr=r[ext]
    u=-S*jets[:,1];v=jets[:,2]/rr
    return np.stack((u,v),axis=1),np.stack((S*S*jets[:,3],-S*jets[:,4]/rr-v/rr,jets[:,5]/rr**2+u/rr),axis=1)
def scalar_bank(r,theta,knots,modes):
    sp=BSpline(knots,np.eye(len(knots)-4),3);z=r*r;b=sp(z);db=sp(z,1);dd=sp(z,2)
    g=(1-z[:,None])**2*b;dg=-2*(1-z[:,None])*b+(1-z[:,None])**2*db
    ddg=2*b-4*(1-z[:,None])*db+(1-z[:,None])**2*dd;chunks=[]
    for m in range(modes+1):
        v=r[:,None]**m;rm=v/r[:,None];rm2=rm/r[:,None]
        f=v*g;dr=m*rm*g+2*r[:,None]*v*dg
        ddr=m*(m-1)*rm2*g+(4*m+2)*v*dg+4*r[:,None]**2*v*ddg
        dtr=(m-1)*rm2*g+2*v*dg;dt2=m*(1-m)*rm2*g+2*v*dg
        sin=np.sin(m*theta)[:,None];cos=np.cos(m*theta)[:,None]
        for a,da in [(cos,-m*sin)]+([(sin,m*cos)] if m else []):
            chunks.append(np.stack((dr*a,rm*g*da,ddr*a,dtr*da,dt2*a),axis=1))
    return np.concatenate(chunks,axis=2)
def pack(B):
    return np.stack((B[:,0,0],2*B[:,0,1],B[:,1,1]),axis=1)
def sympack(f):
    return np.stack((f[:,[0,1]],f[:,[1,2]]),axis=1)
def potential(jets,r,th,w,S,rim,knots,modes):
    T,X2=flat_jets(jets,r,S);G=T@T.swapaxes(1,2);I=np.linalg.inv(G);L=np.linalg.inv(np.linalg.cholesky(G));J=np.sqrt(np.linalg.det(G));mu=w*J
    # U maps the two covector components to their actual ambient tangential gradient.
    U=T.swapaxes(1,2)@I;gam=X2@U;coef=[];H0=[];d0=[];h0=[];B0=[]
    for ids in np.array_split(np.arange(len(r)),max(1,(len(r)+124)//125)):
        f=scalar_bank(r[ids],th[ids],knots,modes);free=f.shape[2]
        ref=np.zeros((len(ids),5,1));ref[:,0,0]=S*rim*r[ids];ref[:,2,0]=ref[:,4,0]=S*rim
        f=np.concatenate((ref,f),axis=2)
        H=f[:,2:]-gam[ids]@f[:,:2];A=np.einsum('nai,nijk,nbj->nabk',L[ids],sympack(H),L[ids],optimize=True)
        e=np.stack(((A[:,0,0]-A[:,1,1])/np.sqrt(2),np.sqrt(2)*A[:,0,1]),axis=1)
        coef.append((e*np.sqrt(mu[ids])[:,None,None]).reshape(-1,free+1));d0.append(f[:,:2]);h0.append(H);B0.append(f[:,2:])
    R=np.concatenate(coef);q=R[:,0];D=R[:,1:];sc=1/np.maximum(np.sqrt(np.sum(D*D,axis=0)),1e-15);A=D*sc
    # The envelope derivative uses the unregularized least-squares solution. Keep its actual numerical rank.
    vfree,_,rank,singular=lstsq(A,-q,cond=None,lapack_driver="gelsd");c=sc*vfree
    z=np.r_[1.,c];df=np.concatenate(d0)@z;H=sympack(np.concatenate(h0)@z);Hflat=np.concatenate(B0)@z
    W=I@H;tr=np.trace(W,axis1=1,axis2=2);e=np.trace(W@W,axis1=1,axis2=2)-.5*tr*tr
    # Recompute pointwise by the square to avoid cancellation near an exact axisymmetric solution.
    A=L@H@L.swapaxes(1,2);e=.5*(A[:,0,0]-A[:,1,1])**2+2*A[:,0,1]**2
    P=I@H@I-.5*tr[:,None,None]*I
    pp=pack(P);Z=np.einsum("nij,nj->ni",I,df);g=np.einsum("nij,nj->ni",U,df)
    v=-2*np.einsum("na,naj->nj",pp,X2);u=np.einsum("nij,nj->ni",I@T,v)
    Tload=-2*I@H@I@H@I+tr[:,None,None]*(I@H@I)+.5*e[:,None,None]*I
    Tload-=.5*(u[:,:,None]*Z[:,None,:]+Z[:,:,None]*u[:,None,:])
    load1=mu[:,None,None]*(2*Tload@T+Z[:,:,None]*v[:,None,:])
    load2=-2*mu[:,None,None]*pp[:,:,None]*g[:,None,:]
    E=float(mu@e);res=q+D@c
    out=dict(energy=E,normalized=E/(S*rim)**2,area=float(mu.sum()),max_pointwise=float(e.max()),
             basis=len(c),rank=int(rank),smallest_scaled_singular=float(singular[-1]),unregularized_normal_residual=float(np.linalg.norm(A.T@res)),positive_minimum_area=float(J.min()))
    return out,c,load1,load2
def quadrature(nr,nt):
    from numpy.polynomial.legendre import leggauss
    x,w=leggauss(nr);r=(x+1)/2;th=2*np.pi*(np.arange(nt)+.213)/nt
    return np.repeat(r,nt),np.tile(th,nr),np.repeat(w*.5*r*2*np.pi/nt,nt)
