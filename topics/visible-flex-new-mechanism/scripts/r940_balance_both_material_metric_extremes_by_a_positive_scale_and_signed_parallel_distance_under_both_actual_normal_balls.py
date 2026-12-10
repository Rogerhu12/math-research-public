"""Minimax reciprocal scale at one signed parallel distance for a registered material torus."""
import heapq
import numpy as np


def extrema(coeff,d):
    G,C,D=coeff
    tensor=G+d*C+d*d*D
    mid=(tensor[:,0,0]+tensor[:,1,1])/2
    rad=np.hypot((tensor[:,0,0]-tensor[:,1,1])/2,tensor[:,0,1])
    return float((mid-rad).min()),float((mid+rad).max())


def reciprocal_window(sl,d,mark,scale_bounds,normal_reserve):
    """Return a positive interval for x=1/s. mark=(L,E,Dlo,Dhi) only at the terminal time."""
    radius=sl.r/normal_reserve
    lower,upper=1/scale_bounds[1],1/scale_bounds[0]
    if sl.constant_power<0 or np.min(1-d*sl.k)<=0:return lower,0.
    upper=min(upper,(sl.side[0]+d)/radius,(sl.side[1]-d)/radius)
    q=sl.c0+d*sl.c1+d*d*sl.c2
    if q.min()<=0:return lower,0.
    ordinary=2*np.abs(sl.ordinary+d*sl.ordinary1)
    opposite=sl.opposite+np.hypot(sl.opposite,np.sqrt(q*sl.c2))
    # All rows are nonnegative. Zero denominator imposes no upper bound.
    for den in (ordinary,opposite):
        mask=den>0
        if np.any(mask):upper=min(upper,float(np.min(q[mask]/den[mask]))/radius)
    if mark is not None:
        witness,image,dlo,dhi=mark
        if dlo is None and d!=0:return lower,0.
        material=witness-(abs(d)/dlo if d else 0.)
        c=1/np.sqrt(2)
        lower=max(lower,(c-material)/(c-.3),1-(image-abs(d))/dhi)
        upper=min(upper,(c+material)/(c+.3),1+(image-abs(d))/dhi)
    return lower,upper


def balanced(lo,hi,xmin,xmax):
    if xmax<=0 or xmin>xmax or lo<=0 or hi<=0:
        return np.inf,np.nan
    x=float(np.clip(np.sqrt((lo+hi)/2),xmin,xmax))
    return max(1-lo/x**2,hi/x**2-1),1/x


def choose(sl,d_range=(-.02,.02),scale_bounds=(.85,1.2),mark=None,normal_reserve=.9996,
           tolerance=8e-4,max_evaluations=85):
    """Bound the continuous finite-site optimum. Report any unresolved interval gap explicitly."""
    if not 0<normal_reserve<=1:raise ValueError('reserve must belong to (0,1]')
    if d_range[0]>d_range[1] or not 0<scale_bounds[0]<=scale_bounds[1]:
        raise ValueError('invalid offset or scale interval')
    radius=sl.r/normal_reserve
    D=sl.coeff[2]
    dm=(D[:,0,0]+D[:,1,1])/2
    dr=np.hypot((D[:,0,0]-D[:,1,1])/2,D[:,0,1])
    lip=float(np.sqrt(max(0.,(dm+dr).max())))
    xmin=1/scale_bounds[1]
    def trial(d):
        lo,hi=extrema(sl.coeff,d)
        left,right=reciprocal_window(sl,d,mark,scale_bounds,normal_reserve)
        e,s=balanced(lo,hi,left,right)
        return e,s,lo,hi
    def lower_bound(a,b,lo,hi):
        # At a midpoint maximizer and minimizer, singular values change by at most lip*halfwidth.
        delta=lip*(b-a)/2
        floor=max(0.,np.sqrt(max(0.,hi))-delta)**2
        ceiling=(np.sqrt(max(0.,lo))+delta)**2
        xmax=min(1/scale_bounds[0],(sl.side[0]+b)/radius,(sl.side[1]-a)/radius)
        if xmax<xmin:return np.inf
        x=float(np.clip(np.sqrt((floor+ceiling)/2),xmin,xmax))
        return max(0.,floor/x**2-1,1-ceiling/x**2)
    a,b=map(float,d_range)
    locations={a,b}
    if a<=0<=b:locations.add(0.)
    best=(np.inf,0.,np.nan)
    for d in sorted(locations):
        e,s,_,_=trial(d)
        if e<best[0]:best=(e,d,s)
    count=len(locations);queue=[]
    if a==b:return (*best,best[0],count)
    def insert(u,v):
        nonlocal best,count
        t=(u+v)/2;e,s,lo,hi=trial(t);count+=1
        if e<best[0]:best=(e,t,s)
        lb=lower_bound(u,v,lo,hi)
        if lb<best[0]:heapq.heappush(queue,(lb,u,v))
    insert(a,b)
    while queue and count+2<=max_evaluations and queue[0][0]<best[0]-tolerance:
        _,u,v=heapq.heappop(queue);m=(u+v)/2
        insert(u,m);insert(m,v)
    lb=min(best[0],queue[0][0]) if queue else best[0]
    return (*best,lb,count)
