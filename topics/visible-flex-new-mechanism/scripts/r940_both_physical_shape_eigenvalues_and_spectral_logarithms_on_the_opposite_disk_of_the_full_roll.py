"""Physical log metric, principal stretches and shape eigenvalues on the full polar disk."""
import numpy as np
import r940_jointly_solve_the_regular_opposite_disk_of_the_actual_even_moving_ribbon as disk
from r940_jointly_solve_the_regular_opposite_disk_of_the_actual_even_moving_ribbon import measure,dot,pull,monomial
import scipy.linalg as sl

def free_functions(rad,na,shift,degree,depth):
    rho=1-rad
    angle=2*np.pi*(np.arange(na)+shift)/na
    cols=[]
    for m in range(degree+1):
        u=np.exp(1j*m*angle)
        for p,k in depth:
            phi=pull(m,monomial(m+k,p,rho),rho)
            z=(phi[:,:,None]*u).reshape(6,-1)
            cols.append(z.real)
            if m: cols.append(z.imag)
    return np.stack(cols,axis=-1)

def matrix(X):
    return X[...,[0,1,1,2]].reshape(*X.shape[:-1],2,2)

def vector(A):
    return np.stack([A[...,0,0],np.sqrt(2)*A[...,0,1],A[...,1,1]],axis=-1)

def loss(U,cfg,grid,level,Jac=None):
    F,N,area,G,H=measure(U,cfg['scale'])
    t,n=area.shape
    A,B=F[:,1],F[:,2]
    a,b,c=np.moveaxis(G,-1,0)
    if area.min()<level["guard"]:
        if Jac is None:return float('inf')
        raise ValueError("area guard at new grid")
    S,Q=np.linalg.eigh(matrix(G))
    if S.min()<.00001:
        if Jac is None:return float("inf")
        raise ValueError("stretch guard")
    logS=np.log(S)
    lo=np.minimum(0.,logS-np.log(level["eigenlow"]))
    hi=np.maximum(0.,logS-np.log(level["eigenhigh"]))
    lag=level['aw']*(lo+hi)
    J=Q.swapaxes(-1,-2)
    C=vector((Q*logS[...,None,:])@J)
    Y=level["metric"]*(C-C.mean(axis=0,keepdims=True))
    power=np.sum(Y*Y)+np.sum(lag*lag)
    I=(Q*(1/np.sqrt(S))[...,None,:])@J
    D,L=np.linalg.eigh(I@matrix(H)@I)
    W=I@L
    R=cfg["R"]
    kappa=R*np.abs(D)-level['budget']
    penalty=level["curvature"]*np.maximum(0,kappa)
    power+=np.sum(penalty**2)
    if Jac is None:return float(power)
    s1,s2=cfg["scale"]
    weights=np.array([1.,s1,s2,s1*s1,s1*s2,s2*s2])
    V=Jac/weights[:,None,None]
    k=V.shape[-1]; d=3*k
    diag=np.zeros((d*t,d*t))
    rhs=np.zeros(d*t)
    JJ=[]
    D2=area**2
    def integrate(j,M,e):
        q=M.reshape(len(M),d)
        w=slice(d*j,d*(j+1))
        diag[w,w]+=q.T@q
        rhs[w]-=q.T@e
    for j in range(t):
        P=A[j,:,None,:];Z=B[j,:,None,:]
        DU=V[1,:,:,None];DV=V[2,:,:,None]
        dG=np.stack([2*DU*P,np.sqrt(2)*(DU*Z+DV*P),2*DV*Z],axis=1).reshape(n,3,d)
        # Orthogonal action of the two principal axes on symmetric matrices
        x,z=Q[j,:,0,0],Q[j,:,1,0]
        u,v=Q[j,:,0,1],Q[j,:,1,1]
        L1=np.stack([x*x,np.sqrt(2)*x*z,z*z],axis=1)
        L2=np.stack([np.sqrt(2)*x*u,x*v+z*u,np.sqrt(2)*z*v],axis=1)
        L3=np.stack([u*u,np.sqrt(2)*u*v,v*v],axis=1)
        Rot=np.stack([L1,L2,L3],axis=1)
        g=S[j,:,1]-S[j,:,0]
        slope=np.divide(logS[j,:,1]-logS[j,:,0],g,out=2/S[j].sum(axis=-1),where=g>1.e-9)
        coeff=np.stack([1/S[j,:,0],slope,1/S[j,:,1]],axis=1)
        DD=coeff[:,:,None]*(Rot@dG)
        T=level["metric"]*(Rot.transpose(0,2,1)@DD)
        JJ.append(T.reshape(n*3,d))
        for r in range(2):
            m=lag[j,:,r]!=0
            if m.any():integrate(j,level['aw']*DD[m,2*r],lag[j,m,r])
            m=penalty[j,:,r]>0
            if not m.any():continue
            f=W[j,m,0,r];g=W[j,m,1,r]
            H1=f[:,None]**2;H2=(f*g)[:,None];H3=g[:,None]**2
            Y0=F[j,3,m]*H1+2*F[j,4,m]*H2+F[j,5,m]*H3
            da=dot(Y0,A[j,m]);db=dot(Y0,B[j,m])
            e=(c[j,m]*da-b[j,m]*db)/D2[j,m]
            h=(a[j,m]*db-b[j,m]*da)/D2[j,m]
            I2=V[3,m]*H1+2*V[4,m]*H2+V[5,m]*H3-e[:,None]*V[1,m]-h[:,None]*V[2,m]
            d2=N[j,m,None,:]*I2[:,:,None]
            I1=V[1,m]*f[:,None]+V[2,m]*g[:,None]
            tang=A[j,m]*f[:,None]+B[j,m]*g[:,None]
            lam=D[j,m,r,None,None]
            M=R*level["curvature"]*np.sign(lam)*(d2-2*lam*tang[:,None,:]*I1[:,:,None])
            integrate(j,M,penalty[j,m,r])
    for i,M in enumerate(JJ):
        h=slice(i*d,(i+1)*d)
        rhs[h]-=M.T@Y[i].ravel()
        for j in range(i+1):
            g=slice(j*d,(j+1)*d)
            B=(float(i==j)-1/t)*(M.T@JJ[j])
            diag[h,g]+=B
            if i!=j:diag[g,h]+=B.T
    return float(power),diag,rhs

disk.node=disk.node.replace("data.push(...Y)","for(let y of Y)data.push(y)")
disk.loss=loss
disk.free_functions=free_functions
if __name__=='__main__':disk.main()
