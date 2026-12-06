"""Stable finite normal-chord transport and physical derivatives for compact spindle fields."""
import numpy as np

GAUSS_NODES,GAUSS_WEIGHTS=np.polynomial.legendre.leggauss(6)
FLIP=np.array([1.,1.,-1.])


def shape_matrix(field):
    if hasattr(field,'form'):return np.asarray(field.form)
    if hasattr(field,'inv2'):return np.diag(field.inv2)
    return np.eye(3)/field.r**2


def crossings(field,start,delta):
    """All intersections of the chord with this field's polynomial pieces."""
    q=shape_matrix(field).astype(np.longdouble)
    x=start.astype(np.longdouble)-field.C.astype(np.longdouble)
    d=delta.astype(np.longdouble)
    A=d@q@d;b=x@q@d;c=x@q@x
    if A<=0:raise ValueError("Degenerate material chord or cutoff form")
    cuts=[0.,1.]
    levels=[1.]
    if hasattr(field,'inner2'):levels.append(float(field.inner2))
    for level in levels:
        C=c-level
        disc=b*b-A*C
        if disc<=0:continue
        # Use the quadratic root product for the root near the segment endpoint.
        v=-b-np.copysign(np.sqrt(disc),b)
        if v==0:continue
        for root in (v/A,C/v):
            if 0<root<1:cuts.append(float(root))
    return np.unique(cuts)


def directional_integrals(field,P,D,U):
    """Return integral (1-t) Hess(f)(P+tD)[U,U] and source gradient per chord."""
    J=np.zeros(len(P));grad=np.zeros_like(P)
    lengths=np.linalg.norm(D,axis=1)
    offset=field.C-P
    t=np.clip(np.einsum('ni,ni->n',offset,U)/lengths,0.,1.)
    distance=np.linalg.norm(offset-t[:,None]*D,axis=1)
    ids=np.flatnonzero(distance<=field.r+4e-13*(1+np.linalg.norm(field.C)+field.r))
    if not len(ids):return grad,J
    source_value,g=field.read(P[ids],1);grad[ids]=g
    target_value=field.read((P+D)[ids],0)[0]
    # A field entered and left completely cannot change either endpoint or the
    # source normal. Taylor's integral remainder then vanishes exactly here.
    needed=ids[(source_value!=0)|(target_value!=0)|np.any(g!=0,axis=1)]
    nodes=[];weights=[];owners=[]
    for i in needed:
        cuts=crossings(field,P[i],D[i])
        for lo,hi in zip(cuts,cuts[1:]):
            half=(hi-lo)/2
            ts=(lo+hi)/2+half*GAUSS_NODES
            nodes.extend(P[i]+ts[:,None]*D[i])
            weights.extend(GAUSS_WEIGHTS*half*(1.-ts))
            owners.extend([i]*len(ts))
    if nodes:
        ids_q=np.asarray(owners)
        _,_,H=field.read(np.asarray(nodes),2)
        d2=np.einsum('ni,nij,nj->n',U[ids_q],H,U[ids_q])
        np.add.at(J,ids_q,np.asarray(weights)*d2)
    return grad,J


def columns(P,Q,N,sign,fields,mirror=True):
    P=np.asarray(P,float);Q=np.asarray(Q,float);N=np.asarray(N,float)
    sign=np.asarray(sign,float)
    if P.ndim!=2 or P.shape[1]!=3 or N.shape!=P.shape or Q.shape!=P.shape or sign.shape!=(len(P),):
        raise ValueError("Wrong ordered endpoints, normals, or signs")
    if np.any(abs(sign)!=1) or np.max(abs(np.linalg.norm(N,axis=1)-1),initial=0)>2e-8:
        raise ValueError("The source normal must be unit, with a separate signed order")
    N=N/np.linalg.norm(N,axis=1)[:,None]
    D=Q-P;d=np.linalg.norm(D,axis=1)
    if np.any(d<=0):raise ValueError("A true signed chord needs distinct endpoints")
    U=D/d[:,None]
    Nl=N.astype(np.longdouble);Dl=Q.astype(np.longdouble)-P.astype(np.longdouble)
    base=np.asarray(2*sign*(Nl*Dl).sum(axis=1)/(Dl*Dl).sum(axis=1),float)
    jac=np.zeros((len(P),len(fields),3,3));remainder=np.zeros((len(P),len(fields),3))
    for j,f in enumerate(fields):
        for reflection in ((np.ones(3),FLIP) if mirror else (np.ones(3),)):
            grad,J=directional_integrals(f,P*reflection,D*reflection,U*reflection)
            e=f.e*reflection;g=grad*reflection
            jac[:,j]+=np.einsum('i,nj->nij',e,g)
            remainder[:,j]+=J[:,None]*e
    au=np.einsum('nmij,nj->nmi',jac,U)
    vec=au+d[:,None,None]*remainder
    n_jac_n=np.einsum('ni,nmij,nj->nm',N,jac,N)
    grad=2*sign[:,None]*np.einsum('ni,nmi->nm',N,remainder)
    grad+=base[:,None]*(n_jac_n-2*np.einsum('ni,nmi->nm',U,vec))
    return dict(P=P,Q=Q,N=N,sign=sign,d=d,u=U,k=base,jac=jac,remainder=remainder,derivative=grad)


def finite(data,c):
    """Actual finite values, with one shared coefficient per upper/lower field."""
    c=np.asarray(c,float)
    A=np.eye(3)[None]+np.einsum('nmij,m->nij',data['jac'],c)
    J=np.einsum('nmi,m->ni',data['remainder'],c)
    if np.any(np.linalg.det(A)<=0):raise ArithmeticError("The physical source Jacobian reversed")
    m=np.linalg.solve(A.transpose(0,2,1),data['N'][...,None])[...,0]
    secant=np.einsum('nij,nj->ni',A,data['u'])+data['d'][:,None]*J
    numerator=data['k']+2*data['sign']*np.einsum('ni,ni->n',m,J)
    denominator=np.linalg.norm(m,axis=1)*np.einsum('ni,ni->n',secant,secant)
    if np.any(denominator<=0):raise ArithmeticError("New ordered endpoints coincide")
    return numerator/denominator


def witness_arrays(record):
    cases=[];labels=[]
    for i,group in enumerate(record['near']):
        for sg,w in zip((-1,1),group['signed']):
            if w is not None:
                cases.append((w,sg));labels.append(f"near-{i}-{sg}")
    for group in record['far']:
        w=group['witness']
        if w is not None:
            cases.append((w,int(group['sign'])));labels.append(f"far-{group['sign']}")
    return (np.array([w['P'] for w,s in cases]),np.array([w['Q'] for w,s in cases]),
            np.array([w['N'] for w,s in cases]),np.array([s for w,s in cases]),labels)

def axial_columns(speed,c,z0,z1,P,Q,N,sign):
    """Differentiate B-spline speed controls at a nonzero vertical deformation.
    
    z0,z1 are the endpoints' physical heights before the current speed map.
    P,Q,N and sign are from the current actual shape. There is no inverse solve.
    """
    c=np.asarray(c,float);z0=np.asarray(z0,float);z1=np.asarray(z1,float)
    P,Q,N,sign=np.asarray(P),np.asarray(Q),np.asarray(N),np.asarray(sign)
    empty=columns(P,Q,N,sign,[],mirror=False)
    d,U,N,k=empty['d'],empty['u'],empty['N'],empty['k']
    B,_,_=speed.read(z0);v0=1+B@c
    if min(v0)<=0:raise ArithmeticError("The parent axial map is not increasing")
    slope=B/v0[:,None];J=np.zeros((len(P),len(c)))
    knts=np.r_[speed.grid,np.asarray(speed.root_band)]
    cuts=np.unique(np.r_[knts,-knts,0.])
    xi,w=np.polynomial.legendre.leggauss(4)
    nodes=[];weights=[];owners=[]
    for i,dz in enumerate(z1-z0):
        if dz==0:continue
        zcut=cuts[(cuts>min(z0[i],z1[i]))&(cuts<max(z0[i],z1[i]))]
        s0=np.r_[0.,np.sort((zcut-z0[i])/dz),1.]
        for l,h in zip(s0,s0[1:]):
            s=(h+l)/2+xi*((h-l)/2)
            nodes.extend(z0[i]+s*dz)
            weights.extend(w*(h-l)/2*(1-s)*(dz/d[i])**2)
            owners.extend([i]*len(w))
    if nodes:
        ix=np.asarray(owners);_,Bp,_=speed.read(np.asarray(nodes))
        corrected=Bp-(Bp@c)[:,None]*slope[ix]
        np.add.at(J,ix,np.asarray(weights)[:,None]*corrected)
    nz=N[:,2];uz=U[:,2]
    derivative=(k*(nz*nz-2*uz*uz))[:,None]*slope+2*(sign*nz-k*d*uz)[:,None]*J
    return dict(k=k,d=d,u=U,N=N,sign=sign,slope=slope,J=J,derivative=derivative)


def axial_finite(data,delta):
    """Finite change between two positive vertical coordinate maps on the same endpoints."""
    scale=1+data['slope']@delta
    if np.any(scale<=0):raise ArithmeticError("The proposed vertical map is not positive at a signed source")
    J=data['J']@delta
    M=data['N'].copy();M[:,2]/=scale
    chord=data['u'].copy();chord[:,2]=scale*chord[:,2]+data['d']*J
    return (data['k']+2*data['sign']*M[:,2]*J)/(np.linalg.norm(M,axis=1)*np.einsum('ij,ij->i',chord,chord))
