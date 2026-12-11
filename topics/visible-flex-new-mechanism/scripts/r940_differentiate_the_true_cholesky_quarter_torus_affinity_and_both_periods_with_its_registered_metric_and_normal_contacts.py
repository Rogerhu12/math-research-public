"""Intrinsic and extrinsic derivatives for a trace-free post-affine Gram change on an actual registered torus."""
import numpy as np
from scipy.spatial import cKDTree
from complete_unmarked_flat_density_thresholds import Distribution
from material_and_physical_shear_jet_rows import E,normal_rule


def square(c):
    return np.eye(3)+np.einsum('k,kij->ij',c,E)


def coords(H):
    root=np.sqrt(np.linalg.det(H))
    return np.array([np.log(H[0,0]/root),H[0,1]/root])


def intrinsic(T,c,derivative=False):
    C=np.linalg.cholesky(square(c));U=T@C
    d=Distribution(U);p=d.p;H=p.H
    value=np.r_[coords(H),d.affinity]
    if not derivative:return value
    # At the base clock, the symmetric square-root direction and the Cholesky
    # direction differ only by one infinitesimal ambient rotation.
    V=np.linalg.inv(C);S=V@E@V.T
    dU=.5*np.einsum('nmij,kjl->knmil',U,S)
    dG=np.einsum('nmia,kab,nmjb->knmij',T,E,T,optimize=True)
    tr=np.einsum('nmij,knmij->knm',p.inverse,dG)
    dP=.5*tr[...,None,None]*p.C-p.density[...,None,None]*(p.inverse@dG@p.inverse)
    dh=np.mean(p.D.swapaxes(-1,-2)@dP@p.D,axis=(1,2))
    dl=.5*np.einsum('ij,kji->k',np.linalg.inv(H),dh)
    # The negative threshold -1 is active everywhere, and J(-1)=2+2B.
    grad=d.world_gradient([-1.],[.5])
    db=np.einsum('nmij,knmij->k',grad,dU)/(T.shape[0]*T.shape[1])
    J=np.vstack((dh[:,0,0]/H[0,0]-dl,dh[:,0,1]/np.sqrt(np.linalg.det(H))-value[1]*dl,db))
    return value,J


def area_scale(U,c):
    C=np.linalg.cholesky(square(c));n,w=normal_rule(U@C)
    V=np.linalg.inv(C);S=V@E@V.T
    a=.5*(np.trace(S,axis1=1,axis2=2)-np.einsum('i,ia,kab,ib->k',w,n,S,n,optimize=True))
    return a


def tensor(T,scale,c,da,top=16):
    G=scale*scale*(T@square(c)@T.swapaxes(1,2))
    ev,W=np.linalg.eigh(G);rows=[]
    for j,sign in ((0,-1),(1,1)):
        y=sign*(ev[:,j]-1);ix=np.argsort(y)[-top:]
        wv=scale*np.einsum('ij,ijd->id',W[ix,:,j],T[ix])
        jac=np.einsum('ia,kab,ib->ik',wv,E,wv)-ev[ix,j,None]*da
        rows.append((sign*jac,y[ix]))
    return rows,np.array([1-ev[:,0].min(),ev[:,1].max()-1])


def contacts(F,c,scale,da,r,count=10):
    C=np.linalg.cholesky(square(c));ic=np.linalg.inv(C);S=ic@E@ic.T
    g=scale*(F@C);x=g[:,0];t=g[:,1:3]
    n=np.cross(t[:,0],t[:,1]);n/=np.linalg.norm(n,axis=1,keepdims=True)
    w=np.linalg.inv(np.linalg.cholesky(t@t.swapaxes(1,2)))
    b=np.einsum('nkd,nd->nk',g[:,[3,4,4,5]],n).reshape(-1,2,2)
    curvature,U=np.linalg.eigh(w@b@w.swapaxes(1,2))
    direction=U.swapaxes(1,2)@(w@t);tree=cKDTree(x)
    rows=[];scores=[r*np.abs(curvature).max()]
    def cut(y,vec,normal):
        ix=np.argsort(y)[-count:]
        nd=np.einsum('ia,kab,ib->ik',normal[ix],S,normal[ix])
        vd=np.einsum('ia,kab,ib->ik',vec[ix],S,vec[ix])
        rows.append((y[ix,None]*(.5*(nd+da)-vd),y[ix]-1))
    for j in (0,1):
        for sign in (-1,1):cut(sign*r*curvature[:,j],direction[:,j],n)
    for sign in (-1,1):
        ix=tree.query(x+sign*r*n,k=2)[1];d=x[ix]-x[:,None];dd=(d*d).sum(-1);other=ix!=np.arange(len(x))[:,None]
        if np.any(other&(dd<=0)):raise ArithmeticError('coincident different material sites')
        hit=np.divide(2*sign*r*np.einsum('nsd,nd->ns',d,n),dd,out=np.full_like(dd,-np.inf),where=other)
        j=np.argmax(hit,axis=1);i=np.arange(len(x));y=hit[i,j]
        vec=d[i,j]/np.sqrt(dd[i,j])[:,None];scores.append(max(0.,float(y.max())))
        cut(y,vec,n)
    return rows,np.array(scores)

def extreme_stretches(P):
    """Directed physical length maximum and tangent-area range of the full positive world Gram."""
    from fractions import Fraction
    from flint import arb
    eye=np.array([[arb(int(i==j)) for j in range(3)] for i in range(3)],object)
    def det(B):
        return B[0,0]*(B[1,1]*B[2,2]-B[1,2]**2)-B[0,1]*(B[0,1]*B[2,2]-B[1,2]*B[0,2])+B[0,2]*(B[0,1]*B[1,2]-B[1,1]*B[0,2])
    def pd(B):
        return B[0,0]>0 and B[0,0]*B[1,1]-B[0,1]**2>0 and det(B)>0
    def exact(z):
        return arb(z.numerator)/z.denominator
    cap=Fraction(2)
    while not pd(eye*exact(cap)-P):cap*=2
    lower=Fraction(0);hi=cap
    for _ in range(68):
        z=(lower+hi)/2
        if pd(P-eye*exact(z)):lower=z
        else:hi=z
    lo=Fraction(0);upper=cap
    for _ in range(68):
        z=(lo+upper)/2
        if pd(eye*exact(z)-P):upper=z
        else:lo=z
    if lower<=0:raise ArithmeticError('world Gram is not verified positive')
    detp=det(P)
    return (exact(upper).sqrt().upper(),(detp/exact(upper)).sqrt().lower(),(detp/exact(lower)).sqrt().upper())


def directed_marks(physical,denominator,old,den,atoms,beta,ep,marks):
    from flint import arb
    from directed_equal_area_post_affinities import directed_cholesky
    from signed_directed_quaternion_support import quadratic
    labels,X,chord=marks;Ls=[];stretch=[]
    eye=np.array([[arb(int(i==j)) for j in range(3)] for i in range(3)],object)
    for t in (0,-1):
        u=np.einsum('k,kij->ij',old[t],atoms)
        a=np.einsum('k,kij->ij',physical[t],E.astype(np.int64))
        P=eye+np.array([arb(int(x))/(16*den) for x in u.flat],object).reshape(3,3)
        Q=eye+np.array([arb(int(x))/denominator for x in a.flat],object).reshape(3,3)
        A=directed_cholesky(P)@directed_cholesky(Q)
        Ls.append(A);stretch.append(extreme_stretches(A@A.T))
    U0,l0,h0=stretch[0];_,l1,h1=stretch[1];sl,su=map(arb,ep['relative_scales'])
    low=(sl*(l0/h1).sqrt()).lower();high=(su*(h0/l1).sqrt()).upper()
    D=arb(ep['raw_diameter'])*U0;signs=[]
    for row,sg in zip(ep['signed'],(1,-1)):
        ids=[labels.index(int(k)) for k in row['labels']]
        A,B,T=quadratic(X[0,ids]@Ls[0],X[1,ids]@Ls[1],dict(labels=list(range(len(ids))),weights=row['weights'],sign=sg))
        if not B>0:return dict(valid=False)
        if T/B<low:val=A+B*low**2-2*T*low
        elif T/B>high:val=A+B*high**2-2*T*high
        else:val=A-T*T/B
        signs.append((val.sqrt()/D).lower() if val>0 else arb(0))
    v=chord@Ls[1];b=arb(beta).sqrt()
    image=(arb(ep['physical_s0'][0])*b*(sl*(v@v).sqrt()/h1.sqrt()-D/l0.sqrt())/2).lower()
    diam=(arb(ep['initial_physical_diameter'])*b*U0/l0.sqrt()).upper()
    return dict(valid=bool(min(signs)>arb(3)/10 and image>0),signed=list(map(str,signs)),image=str(image),
                initial_diameter_upper=str(diam),physical_length_and_two_area_limits=[list(map(str,x)) for x in stretch])
