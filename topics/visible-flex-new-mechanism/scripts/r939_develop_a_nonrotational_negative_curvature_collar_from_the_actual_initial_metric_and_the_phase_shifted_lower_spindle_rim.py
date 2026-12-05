"""Develop actual shifted lower boundary frames by the deficit Gauss--Codazzi system on the fixed first image."""
import numpy as np


def tensor(W):
    T=np.swapaxes(W[1:3],0,1);n=len(T)
    A=np.stack((W[3],W[4],W[4],W[5]),axis=1).reshape(n,2,2,3)
    N=np.cross(T[:,1],T[:,0]);N/=np.linalg.norm(N,axis=1)[:,None]
    g=T@T.transpose(0,2,1);inv=np.linalg.inv(g)
    b=-np.einsum('ni,njki->njk',N,A)
    gamma=np.einsum('nijk,nlk,nlm->nijm',A,T,inv)
    return dict(X=W[0],T=T,N=N,g=g,inv=inv,b=b,Gamma=gamma,K=np.linalg.det(b)/np.linalg.det(g))


def flux_and_source(b0,Gamma,D):
    a=b0[:,1,1]+D[:,0];b=b0[:,0,1]+D[:,1]
    k=np.linalg.det(b0)
    if np.min(abs(a))<1e-7 or np.min(a)*np.max(a)<=0:raise FloatingPointError('Characteristic material latitude')
    h=(k+b*b)/a
    B=np.zeros_like(b0);B[:,0,0]=h;B[:,0,1]=B[:,1,0]=b;B[:,1,1]=a
    diff=B-b0
    source1=np.einsum('ni,ni->n',Gamma[:,0,1],diff[:,:,1])-np.einsum('ni,ni->n',Gamma[:,1,1],diff[... ,0,:])
    source2=np.einsum('ni,ni->n',Gamma[:,0,0],diff[:,:,1])-np.einsum('ni,ni->n',Gamma[:,0,1],diff[... ,0,:])
    return np.column_stack((diff[:,0,1],diff[:,0,0])),np.column_stack((source1,source2)),B


def speed_bound(B,k):
    return float(np.max((abs(B[:,0,1])+np.sqrt(np.maximum(0.,-k)))/abs(B[:,1,1])))


def ring_derivative(V,modes=None):
    n=len(V);f=np.fft.rfft(V,axis=0);freq=np.arange(len(f),dtype=float)
    if n%2==0:freq[-1]=0.
    if modes is not None:freq[modes+1:]=0.
    mult=(1j*freq).reshape((-1,)+(1,)*(V.ndim-1))
    return np.fft.irfft(mult*f,n=n,axis=0)


def evolution(B,Gamma,D,du):
    flux,source,form=flux_and_source(B,Gamma,D)
    # Lax--Friedrichs viscosity acts on the transported difference only.
    # It vanishes on the original exact reference at every angular resolution.
    k=np.linalg.det(B);v=(abs(form[:,0,1])+np.sqrt(np.maximum(0.,-k)))/abs(form[:,1,1])
    face=(flux+np.roll(flux,-1,axis=0))/2+np.maximum(v,np.roll(v,-1))[:,None]*(np.roll(D,-1,axis=0)-D)/2
    return (face-np.roll(face,1,axis=0))/du+source,form


def column_frame(T,N):
    e=T[:,1]/np.linalg.norm(T[:,1],axis=1)[:,None]
    return np.stack((e,np.cross(N,e),N),axis=2)


def spin(omega):
    n=len(omega);M=np.zeros((n,3,3));x,y,z=omega.T
    M[:,0,1]=-z;M[:,0,2]=y;M[:,1,0]=z;M[:,1,2]=-x;M[:,2,0]=-y;M[:,2,1]=x
    a=np.linalg.norm(omega,axis=1)
    return np.eye(3)+np.sinc(a/np.pi)[:,None,None]*M+.5*np.sinc(a/(2*np.pi))[:,None,None]**2*(M@M)


def stationary(grid,key,j,v):
    return (1-v)*grid[key][j]+v*grid[key][j+1]


def upper_curvatures(g,form):
    W=np.linalg.inv(np.linalg.cholesky(g));return np.linalg.eigvalsh(W@form@W.transpose(0,2,1))


def develop(grid,x,phase_shift,r,save=True):
    # The phase is an exact integer shift on this periodic grid.
    n=grid['X'].shape[1];du=2*np.pi/n
    G0,T0,N0,b0,X0=(grid[k][0] for k in ('g','T','N','b','X'))
    shift=lambda v:np.roll(v,-phase_shift,axis=0)
    R=column_frame(shift(T0),shift(N0))@column_frame(T0,N0).transpose(0,2,1)
    P=np.einsum('nij,nkj->nki',R,T0)
    J=(P@shift(T0).transpose(0,2,1))@np.linalg.inv(shift(G0))
    B=J@shift(b0)@J.transpose(0,2,1)
    d=B-b0;D=np.column_stack((d[:,1,1],d[:,0,1]))
    dx=shift(X0)-X0
    eps=abs(np.linalg.norm(shift(T0)[:,1],axis=1)/np.linalg.norm(T0[:,1],axis=1)-1)
    boundary=dict(speed_relative=float(eps.max()),K_difference=float(np.max(abs(shift(grid['K'][0])-grid['K'][0]))),
                  given_form_determinant=float(np.max(abs(np.linalg.det(B)-np.linalg.det(b0)))),
                  geometric_frame_first_error=float(np.max(abs(P-shift(T0)))))
    history=[];pack=[]
    for j in range(len(x)):
        refT,refX,refN,refg,refb,refgamma=(grid[k][j] for k in ('T','X','N','g','b','Gamma'))
        _,_,B=flux_and_source(refb,refgamma,D)
        Y=refX+dx;actual_T=np.einsum('nij,nkj->nki',R,refT)
        # Differentiate only the departure on each circle, adding the actual original tangent.
        trueU=refT[:,1]+ring_derivative(dx)
        matT=actual_T.copy();matT[:,1]=trueU
        matg=matT@matT.transpose(0,2,1)
        L=np.linalg.inv(np.linalg.cholesky(refg))
        mu=np.linalg.eigvalsh(L@matg@L.transpose(0,2,1))
        kap=upper_curvatures(refg,B)
        history.append(dict(x=float(x[j]),closure=float(np.max(np.linalg.norm(trueU-actual_T[:,1],axis=1))),
                     spectrum=float(np.max(abs(mu-1))),arc_length=float(du*np.linalg.norm(trueU,axis=1).sum()),
                     formal_curvature=float(abs(kap).max()),radius_times_formal_curvature=float(r*abs(kap).max()),minimum_abs_a=float(np.min(abs(B[:,1,1]))),
                     Xshift=float(np.linalg.norm(dx,axis=1).max())))
        if save:pack.append(np.concatenate((Y,actual_T[:,0],actual_T[:,1],(R@refN[:,:,None])[:,:,0],B.reshape(n,4)),axis=1))
        if j==len(x)-1:return history,np.asarray(pack),boundary,'end of sampled negative strip'
        width=x[j+1]-x[j];vmax=speed_bound(B,np.linalg.det(refb))
        pieces=max(2,int(np.ceil(3*width*vmax/du)))
        if pieces>128:return history,np.asarray(pack),boundary,'characteristic speed exceeds current discretization'
        ds=width/pieces
        for h in range(pieces):
            v=h/pieces;w=(h+.5)/pieces
            def at(key,z):return stationary(grid,key,j,z)
            f,_=evolution(at('b',v),at('Gamma',v),D,du)
            midpoint=D+.5*ds*f;g,Bmid=evolution(at('b',w),at('Gamma',w),midpoint,du)
            if speed_bound(Bmid,np.linalg.det(at('b',w)))*ds/du>.75:
                return history,np.asarray(pack),boundary,'interior CFL restriction'
            if abs(Bmid).max()>2000 or not np.isfinite(g).all():return history,np.asarray(pack),boundary,'unbounded numerical form'
            ref=at('T',w);nor=at('N',w)
            db=Bmid[:,0]-at('b',w)[:,0]
            dual=np.einsum('ni,nij,njk->nk',db,np.linalg.inv(ref@ref.transpose(0,2,1)),ref)
            omega=np.cross(nor,dual)
            half=R@spin(ds*omega/2)
            dx+=ds*np.einsum('nij,nj->ni',half-np.eye(3),ref[:,0])
            R=R@spin(ds*omega);D+=ds*g
    raise RuntimeError('Unexpected empty Cauchy grid')
