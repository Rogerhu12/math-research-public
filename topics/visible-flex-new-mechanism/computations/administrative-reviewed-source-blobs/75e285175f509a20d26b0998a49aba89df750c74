"""Positive physical linear maps fitted to the generalized Gram spectrum on the fixed material."""
from fractions import Fraction as Q
import numpy as np
from scipy.optimize import linprog
from r940b_rational_whole_endpoint_hulls_and_two_handed_material_displacements import certificate


def dyad(v):
    return np.array([*v[:3]**2,2*v[0]*v[1],2*v[0]*v[2],2*v[1]*v[2]])


def unpack(x):
    a,b,c,d,e,f=x[:6]
    return np.array([[a,d,e],[d,b,f],[e,f,c]])


def balanced(T):
    eig=np.linalg.eigvalsh(T@T.swapaxes(1,2))
    scale=np.sqrt(2/(eig.min()+eig.max()))
    return float(scale)*np.eye(3)


def fit(T):
    """Rayleigh cuts for the two-sided Loewner band. Retain only evaluated SPD maps."""
    T=np.asarray(T)
    I=np.eye(3);L=balanced(T);H=L@L.T
    best=None;rows=[];rhs=[]
    lo=max(1.e-12,min(1.,H[0,0])*1.e-5)
    hi=max(16.,H[0,0]*16.)
    def ray(v,sg,bound,err):
        rows.append(np.r_[sg*dyad(v),err]);rhs.append(bound)
    for v in I:
        ray(v,-1.,-lo,0.);ray(v,1.,hi,0.)
    for _ in range(22):
        eig,V=np.linalg.eigh(H)
        for j,v in enumerate(V.T):
            if eig[j]<lo:ray(v,-1.,-lo,0.)
            if eig[j]>hi:ray(v,1.,hi,0.)
        frame=(V*np.sqrt(np.clip(eig,lo,hi)))@V.T
        frame=(frame+frame.T)/2
        G=T@frame
        zz=np.linalg.eigvalsh(G@G.swapaxes(1,2))
        eta=float(np.max(abs(zz-1)))
        if best is None or eta<best[0]:best=(eta,frame)
        E,U=np.linalg.eigh((T@H)@T.swapaxes(1,2))
        for side,sg in ((0,-1.),(1,1.)):
            loss=sg*(E[:,side]-1.)
            for i in np.argsort(loss)[-10:]:
                ray(U[i,:,side]@T[i],sg,sg,-1.)
        sol=linprog([0.]*6+[1.],A_ub=rows,b_ub=rhs,bounds=[(-hi,hi)]*6+[(0.,None)],method='highs')
        if not sol.success:break
        if sol.fun>=best[0]-1.e-8:break
        H=unpack(sol.x)
    return best[1],dict(training_eta=best[0],ray_rows=len(rows),matrix_eigenvalue_box=[lo,hi])


def strictly_positive(A):
    if not np.isfinite(A).all() or not np.array_equal(A,A.T):return False
    a,b,c,d,e,f=[Q(float(x)) for x in (A[0,0],A[1,1],A[2,2],A[0,1],A[0,2],A[1,2])]
    return a>0 and a*b>d*d and a*b*c+2*d*e*f>a*f*f+b*e*e+c*d*d


def frame_at(knots,frames,t):
    if t<=knots[0]:return frames[0]
    if t>=knots[-1]:return frames[-1]
    k=np.searchsorted(knots,t,side='right')-1
    u=(t-knots[k])/(knots[k+1]-knots[k]);w=u**3*(10-15*u+6*u*u)
    return (1-w)*frames[k]+w*frames[k+1]


def end_certificate(model,P,frames):
    # The actual endpoints have exact-real controls P A; rounded array products here
    # need explicit cushions before transferring a strict whole-image certificate.
    rounded=P.copy();errors=[]
    for i,L in ((0,frames[0]),(3,frames[-1])):
        rounded[i]=P[i]@L
        old=[[Q(float(x)) for x in v] for v in P[i]]
        cols=[[Q(float(x)) for x in col] for col in L.T]
        error=max(sum(abs(sum(a*b for a,b in zip(v,col,strict=True))-Q(float(y)))
                      for col,y in zip(cols,row,strict=True)) for v,row in zip(old,rounded[i],strict=True))
        errors.append(error)
    receipt=certificate(model,rounded);U=Q(receipt['initial_diameter_upper'])
    D=U+2*errors[0];penalty=sum(errors)
    image=max(Q(0),Q(receipt['image_over_whole_D_lower'])*U-penalty)
    mat=max(image,Q(receipt['material_over_whole_D_lower'])*U-penalty)
    return dict(initial_diameter_upper=str(D),material_over_whole_D_lower=str(mat/D),
                image_over_whole_D_lower=str(image/D),exact_endpoint_product_errors=list(map(str,errors)),
                rounded_rational_receipt=receipt)
