"""Time-enclosed tensor windows for a curved Euclidean interpolation through registered torus sections."""
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix

DEN=2**36


def spectrum(A):
    a=.5*(A[:,0,0]+A[:,1,1]);b=np.hypot(.5*(A[:,0,0]-A[:,1,1]),A[:,0,1])
    return float(np.min(a-b)),float(np.max(a+b))


def symprod(U,V):
    p=U@V.swapaxes(1,2)
    return (p+p.swapaxes(1,2))/2


class Curve:
    def __init__(self,left,middle,right,gain):
        self.left=left
        self.delta=right-left
        self.bend=4*gain*(middle-(left+right)/2)

    def at(self,t):
        return self.left+t*self.delta+t*(1.-t)*self.bend

    def controls(self,a,b):
        l=self.at(a);r=self.at(b)
        return l,l+.5*(b-a)*(self.delta+(1.-2*a)*self.bend),r


def windows(curve,divisions):
    bins=[];observed=[]
    for j in range(divisions):
        a,b=j/divisions,(j+1)/divisions
        u,v,w=curve.controls(a,b)
        coefficients=[symprod(u,u),symprod(u,v),(symprod(u,w)+2*symprod(v,v))/3,
                      symprod(v,w),symprod(w,w)]
        bins.append([spectrum(c) for c in coefficients])
        middle=curve.at(.5*(a+b))
        observed.extend((spectrum(coefficients[0]),spectrum(symprod(middle,middle))))
    observed.append(spectrum(coefficients[-1]))
    return np.asarray(bins),np.asarray(observed)


def fit_sequence(ranges,observed,epsilon,contacts=None,terminal=(1.,1.)):
    """Solve all node scales together on the whole physical movie.

    ranges[n,5,2] are degree-four Bernstein coefficient spectral extrema.
    observed[2*n+1,2] includes midpoints. contacts[2*n+1,3] gives both
    signed chord costs and the focal cost, in units of the same D0/10.
    Only the actual initial and final surface scales are prescribed.
    """
    n=len(ranges)
    if ranges.shape!=(n,5,2) or observed.shape!=(2*n+1,2) or not 0<epsilon<1:
        raise ValueError('inconsistent full time partition or error')
    if not np.isfinite(ranges).all() or np.min(observed[:,0])<=0:return None
    if contacts is not None:
        contacts=np.asarray(contacts)
        if contacts.shape!=(2*n+1,3) or not np.isfinite(contacts).all():return None
    rows=[];cols=[];data=[];rhs=[]
    def row(j,a,b,c):
        i=len(rhs);rows.extend((i,i));cols.extend((j,j+1));data.extend((a,b));rhs.append(c)
    for j in range(n):
        for k,(m,M) in enumerate(ranges[j]):
            a,b=1-k/4,k/4
            row(j,-a,-b,-M/(1+epsilon))
            row(j,a,b,m/(1-epsilon))
    if contacts is not None:
        for k,w in enumerate(np.max(contacts,axis=1)):
            if w<=0:continue
            j=min(k//2,n-1);b=k/2-j
            row(j,1-b,b,1/(w*(1.+2e-7))**2)
    mat=coo_matrix((data,(rows,cols)),shape=(len(rhs),n+1)).tocsr()
    bounds=[(1.,1.)]+[(2.**-20,None)]*(n-1)+[terminal]
    sol=linprog(np.ones(n+1),A_ub=mat,b_ub=rhs,bounds=bounds,method='highs')
    if not sol.success:return None
    ticks=np.rint(DEN*sol.x).astype(np.int64);ticks[0]=DEN
    lo,hi=int(np.ceil(terminal[0]*DEN)),int(np.floor(terminal[1]*DEN))
    if lo>hi:return None
    ticks[-1]=np.clip(ticks[-1],lo,hi)
    if np.min(ticks)<=0:return None
    q=ticks.astype(float)/DEN
    coeff=(q[:-1,None]*(4.-np.arange(5))+q[1:,None]*np.arange(5))/4.
    m=ranges[:,:,0]/coeff;M=ranges[:,:,1]/coeff
    node_q=np.empty(2*n+1);node_q[::2]=q;node_q[1::2]=(q[:-1]+q[1:])/2
    sample=[float(1-np.min(observed[:,0]/node_q)),float(np.max(observed[:,1]/node_q)-1)]
    geom=None if contacts is None else np.max(contacts*np.sqrt(node_q[:,None]),axis=0).tolist()
    return dict(q_ticks=ticks.tolist(),denominator=DEN,all_time_site_upper=float(max(1-m.min(),M.max()-1)),
                sampled_sides=sample,finite_geometry=geom)


def optimize(ranges,measured,epsilon,contacts=None,terminal=(1.,1.)):
    m,M=measured.T
    if np.any(m<=0):return dict(singular=True)
    lower=max(0.,float(np.max((M-m)/(M+m))),float(max(1-m[0],1-m[-1]/terminal[0],M[0]-1,M[-1]/terminal[1]-1)))
    if contacts is not None:
        if not np.isfinite(contacts).all() or (np.max(contacts[0])>=1 or np.max(contacts[-1])*np.sqrt(terminal[0])>=1):
            return dict(necessary_sample_floor=lower,singular_or_inadmissible_endpoint=True)
        lower=max(lower,float(np.max(M*np.max(contacts,axis=1)**2-1)))
    if lower>=epsilon:return dict(necessary_sample_floor=lower)
    a,b=lower,epsilon
    best=fit_sequence(ranges,measured,b,contacts,terminal)
    if best is None:return dict(necessary_sample_floor=lower,unresolved_mesh=len(ranges))
    for _ in range(13):
        k=.5*(a+b)
        test=fit_sequence(ranges,measured,k,contacts,terminal)
        if test is None:a=k
        else:b=k;best=test
    best.update(necessary_sample_floor=lower,subintervals=len(ranges))
    return best

def transfer(left,right,metric,geometry,epsilon):
    """Project one convex Bernstein window from its left scale onto its right scale."""
    bounds=[[],[]]
    x0,x1=left;y0,y1=right
    for k,(m,M) in enumerate(metric):
        a,b=1-k/4,k/4
        l,u=M/(1+epsilon),m/(1-epsilon)
        if k==0:x0,x1=max(x0,l),min(x1,u)
        elif k==4:y0,y1=max(y0,l),min(y1,u)
        else:
            bounds[0].append((l/a,-b/a))
            bounds[1].append((u/a,-b/a))
    if geometry is not None:
        g=np.max(np.asarray(geometry),axis=1)
        if not np.isfinite(g).all():return None
        cap=1/np.maximum(g*(1.+2.e-7),2.**-40)**2
        x1=min(x1,cap[0]);y1=min(y1,cap[2])
        bounds[1].append((2*cap[1],-1.))
    if x0>x1 or y0>y1:return None
    bounds[0].append((x0,0.));bounds[1].append((x1,0.))
    for l,a in bounds[0]:
        for u,b in bounds[1]:
            if a>b:y1=min(y1,(u-l)/(a-b))
            elif a<b:y0=max(y0,(u-l)/(a-b))
            elif l>u:return None
    return None if y0>y1 else (y0,y1,bounds)


def reach_scales(metric,geometry,epsilon,initial=(1.,1.),terminal=(1.,1.)):
    """Return the attainable continuous scale interval and one common dyadic clock."""
    n=len(metric);x=initial;history=[]
    for j,coefs in enumerate(metric):
        y=terminal if j==n-1 else (2.**-20,2.**20)
        contacts=None if geometry is None else geometry[2*j:2*j+3]
        step=transfer(x,y,coefs,contacts,epsilon)
        if step is None:return None
        x=step[:2];history.append(step[2])
    y=(x[0]+x[1])/2;path=[y]
    for low,high in reversed(history):
        l=max(a+b*y for a,b in low);u=min(a+b*y for a,b in high)
        if l-u>2.e-12*(1+max(abs(l),abs(u))):return None
        y=(l+u)/2;path.append(y)
    ticks=np.rint(DEN*np.asarray(path[::-1])).astype(np.int64)
    q=ticks.astype(float)/DEN
    elevated=(q[:-1,None]*(4.-np.arange(5))+q[1:,None]*np.arange(5))/4
    cost=max(1.-np.min(metric[:,:,0]/elevated),np.max(metric[:,:,1]/elevated)-1.)
    return dict(right=x,q_ticks=ticks.tolist(),all_time_site_upper=float(cost))
