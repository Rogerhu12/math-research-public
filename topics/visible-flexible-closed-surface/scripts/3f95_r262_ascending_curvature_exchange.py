"""Signed spectral exchange subject to true first variations of active physical principal curvatures."""
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import linprog
KEYS=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
RESERVE=8.675

def loads(model, jets, nmax=48):
    _,V,U,A,B,D=jets
    cross=np.cross(U,V);area=np.linalg.norm(cross,axis=-1);normal=cross/area[...,None]
    dot=lambda p,q:np.einsum("...i,...i->...",p,q)
    E,F,G=dot(V,V),dot(V,U),dot(U,U)
    l,m,h=dot(normal,A),dot(normal,B),dot(normal,D)
    tr=(G*l-2*F*m+E*h)/area**2
    rad=np.sqrt(np.maximum(0.,tr**2/4-(l*h-m*m)/area**2))
    kmax=abs(tr)/2+rad
    # Retain distinct angular/radial maxima as well as every highest native site.
    sites=set(zip(*np.unravel_index(np.argpartition(kmax.ravel(),-nmax)[-nmax:],kmax.shape)))
    for a in range(0,len(model["t"]),6):
        for b in range(0,len(model["u"]),12):
            block=kmax[a:a+6,b:b+12]
            if block.max()>7.8:
                i,j=np.unravel_index(block.argmax(),block.shape);sites.add((a+i,b+j))
    R,T=model["ops"];rows=[];vals=[];witness=None
    for i,j in sorted(sites):
        v,u=V[i,j],U[i,j];n=normal[i,j]
        kv,d=eigh([[l[i,j],m[i,j]],[m[i,j],h[i,j]]],[[E[i,j],F[i,j]],[F[i,j],G[i,j]]])
        for z,k in enumerate(kv):
            if abs(k)<7.4:continue
            p,q=d[:,z];speed=p*v+q*u;acc=p*p*A[i,j]+2*p*q*B[i,j]+q*q*D[i,j]
            I=speed@speed
            proj=(acc-n*(n@acc))/(area[i,j]*I)
            # Normal is U cross V. Differentiate the generalized Rayleigh quotient
            # with its actual stationary eigenvector, in both principal signs.
            cov={(1,0):np.cross(proj,u)-2*k*p*speed/I,(0,1):np.cross(v,proj)-2*k*q*speed/I,
                 (2,0):p*p*n/I,(1,1):2*p*q*n/I,(0,2):q*q*n/I}
            g=sum(np.outer(R[a][i],T[b][j].T@c) for (a,b),c in cov.items()).ravel()*np.sign(k)
            rows.append(g);vals.append(abs(k))
            if witness is None or abs(k)>witness[0]:
                witness=(float(abs(k)),i,j,p,q,g)
    nparam=R[0].shape[1]*T[0].shape[-1]
    return np.asarray(rows).reshape(-1,nparam),np.asarray(vals),witness

def value(jets,i,j):
    _,v,u,a,b,d=[y[i,j] for y in jets];n=np.cross(u,v);n/=np.linalg.norm(n)
    return max(abs(eigh([[n@a,n@b],[n@b,n@d]],[[v@v,v@u],[v@u,u@u]],eigvals_only=True)))

def check(fixed,model,x,witness):
    phi,i,j,p,q,g=witness
    direction=np.sin(1.318+np.arange(len(x))*.719);direction/=np.linalg.norm(direction)
    h=2e-8
    # Physical jets and generalized eigenvalues are independently evaluated on both sides.
    a=value(fixed.physical(model,x+h*direction),i,j)
    b=value(fixed.physical(model,x-h*direction),i,j)
    exact=float(g@direction);finite=float((a-b)/(2*h))
    if abs(finite-exact)>3e-5*(1+abs(exact)):
        raise ArithmeticError(("active physical curvature derivative failed",finite,exact))
    return dict(t=float(model["t"][i]),u=float(model["u"][j]),K=phi,principal=[float(p),float(q)],
                derivative=exact,centered_difference=finite)

def directions(fixed,models,x,obs,raw,J,validated):
    groups=[loads(m,fixed.physical(m,x)) for m in models]
    cuts=np.concatenate([v for v,w,z in groups]);kvals=np.concatenate([w for v,w,z in groups])
    if not len(kvals):return [],None
    i=max((i for i,z in enumerate(groups) if z[2] is not None),key=lambda i:groups[i][2][0])
    verified=check(fixed,models[i],x,groups[i][2]) if not validated else None
    peak=max(q["gram"] for q in obs)
    e,f,g=raw.T;mean=(e+g)/2;diff=(e-g)/2;radius=np.hypot(diff,f);angle=.5*np.arctan2(f,diff)
    mats=[];wall=[]
    for s in (-1.,1.):
        y=s*mean+radius;idx=np.flatnonzero(y>.53*peak);th=angle[idx]+(np.pi/2 if s<0 else 0.)
        co,si=np.cos(th),np.sin(th)
        mats.append(np.einsum("ij,ijk->ik",s*np.stack((co*co,2*co*si,si*si),axis=1),J[idx]))
        wall.append(y[idx])
    A=np.concatenate(mats);old=np.concatenate(wall)
    col=.012/np.maximum(1.,np.linalg.norm(A,axis=0)/np.sqrt(len(A)))
    out=[]
    for reserve in (RESERVE,8.64):
        # If a small number of baseline samples exceed the tighter reserve,
        # demand zero positive linearized slope on that wall.
        rhs=np.maximum(0.,reserve-kvals)
        for fraction in (1.,.25):
            sc=fraction*col
            AA=np.r_[np.c_[A*sc/peak,-np.ones(len(A))],np.c_[cuts*sc,np.zeros(len(cuts))]]
            bb=np.r_[-old/peak,rhs]
            sol=linprog(np.r_[np.zeros(len(sc)),1.],A_ub=AA,b_ub=bb,
                        bounds=[(-1.,1.)]*len(sc)+[(0.,1.00000001)],method="highs")
            if sol.success:out.append((f"curvature{reserve}-{fraction}",sc*sol.x[:-1]))
    return out,dict(linearized_curvature_rows=len(kvals),maximum=float(kvals.max()),derivative_gate=verified)
