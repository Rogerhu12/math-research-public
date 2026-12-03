"""Finite latitude tests with opposed rolling balls and consistent normal choices.

All bounds returned by this NumPy reader use ordinary floating point. Equations
(1)-(4) in the corresponding theorem also apply to certified position/frame
balls with outward arithmetic. No third angular derivatives are evaluated.
"""
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components


def vecnorm(x):
    return np.linalg.norm(x,axis=-1)


def dot(x,y):
    return np.sum(x*y,axis=-1)


def curve_samples(X,Xu,Xuu):
    h=vecnorm(Xu)
    if h.min()<=0:raise ValueError('Degenerate angular tangent')
    e=Xu/h[:,None];C=(Xuu-e*dot(e,Xuu)[:,None])/h[:,None]**2;k=vecnorm(C)
    F=C/np.maximum(k[:,None],1e-280);B=np.cross(e,F)
    return np.asarray(X),k,F,B


def material_pairs(n,skip):
    # Opposite rolling balls apply to distant points as well as local pairs.
    direct=np.arange(n);i=[];j=[]
    for s in sorted(set(int(x)%n for x in skip)):
        if not 0<s<=n//2:continue
        q=direct if 2*s!=n else direct[:s]
        i.extend(q);j.extend((q+s)%n)
    return np.array(i,dtype=int),np.array(j,dtype=int)


def implications(n,i,j,forbid):
    """One vertex per signed normal; complement exchanges the last bit."""
    a=[];b=[]
    for p in (0,1):
        for q in (0,1):
            bad=forbid[p,q]
            left=2*i[bad]+p;right=2*j[bad]+q
            a.extend((left,right));b.extend((right^1,left^1))
    src=np.concatenate(a);dst=np.concatenate(b)
    graph=coo_matrix((np.ones(len(src),dtype=np.int8),(src,dst)),shape=(2*n,2*n)).tocsr()
    _,components=connected_components(graph,directed=True,connection='strong')
    clash=np.nonzero(components[::2]==components[1::2])[0]
    return clash


def cell(X,k,F,B,i,j,r,left,right,xerr,frameerr):
    # left/right are nonnegative absolute geodesic curvature. These midpoint
    # balls include every possible sign vector independently on the whole cell.
    low=np.arcsin(np.clip(left/k,0,1));hi=np.arcsin(np.clip(right/k,0,1));mid=.5*(low+hi)
    e=2*np.sin(.25*(hi-low))+frameerr
    base=np.sin(mid)[:,None]*B;q=np.cos(mid)[:,None]*F
    N=[base-q,base+q]
    dx=X[j]-X[i];d=vecnorm(dx)
    de=xerr[i]+xerr[j];ne=e[i]+e[j]
    slack=np.empty((2,2,len(i)))
    for a in (0,1):
        for b in (0,1):
            n1,n2=N[a][i],N[b][j]
            nl=np.maximum(0.,vecnorm(n1-n2)-ne)
            bl=np.maximum(0.,abs(dot(dx,n1+n2))-d*ne-2*de)
            slack[a,b]=r*r*nl*nl+2*r*bl-(d+de)**2
    # Protect roundoff around equality for this float diagnostic. This
    # absolute policy is reported and is not a directed-arithmetic proof.
    forbid=slack>2e-13
    scores=np.min(slack,axis=(0,1));h=int(np.argmax(scores))
    info=dict(left=float(left),right=float(right),maximum_single_pair_margin=float(scores[h]),
              strongest_pair=[int(i[h]),int(j[h])],four_squared_margins=slack[:,:,h].tolist(),
              forbidden_sign_pairs=int(forbid.sum()))
    if scores[h]>2e-13:
        info['status']='one pair excludes the whole cell';return info
    clash=implications(len(k),i,j,forbid)
    info['status']='inconsistent sign clauses' if len(clash) else 'unresolved sign cell'
    info['first_conflicting_vertex']=int(clash[0]) if len(clash) else None
    return info


def test(X,Xu,Xuu,required_r,skip,bins=12,position_error=0.,normal_error=0.):
    """Use a given error on the normal candidates in addition to c-bin error.

    k and the c interval currently come from observed real arrays. To certify
    a perturbed curvature data set, enclose k_i and the initial c domain too.
    """
    X,k,F,B=curve_samples(X,Xu,Xuu);n=len(k)
    i,j=material_pairs(n,skip)
    keep=(k[i]>1e-10)&(k[j]>1e-10)&(i!=j)
    i,j=i[keep],j[keep]
    if not len(i):return dict(status='no usable positive-curvature pair')
    K=1./required_r
    lo=float(np.sqrt(max(0.,k.max()**2-K**2)));hi=float(k.min())
    base=dict(number_of_material_positions=n,examined_pairs=len(i),r=required_r,c_domain=[lo,hi],
              scalar_position_error=position_error,scalar_normal_error=normal_error,
              float_slack_tolerance=2e-13)
    if lo>hi+2e-12:
        return dict(**base,status='order-two curvature spread exceeds the required bound',bins=[])
    # Replace the irrelevant frame at exact inflections. Inflections cannot
    # enter a pair above and also force the scalar geodesic curvature to zero.
    validk=np.maximum(k,1e-280)
    levels=np.linspace(min(lo,hi),hi,bins+1) if hi>lo+1e-15 else np.array([hi,hi])
    xerr=np.full(n,position_error);nerr=np.full(n,normal_error)
    rec=[cell(X,validk,F,B,i,j,required_r,a,b,xerr,nerr) for a,b in zip(levels[:-1],levels[1:],strict=True)]
    unresolved=sum(x['status']=='unresolved sign cell' for x in rec)
    return dict(**base,status='all cells excluded at supplied samples' if not unresolved else 'unresolved',
                unresolved=unresolved,bins=rec)
