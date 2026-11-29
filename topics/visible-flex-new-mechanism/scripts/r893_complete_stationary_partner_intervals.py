"""All stationary partners of each indicated moving point, including absolute marks and both source orders."""
from fractions import Fraction as Q
import numpy as np
from r871_enneper_interval_equations import I,DEN,val,union
from r893_stationary_full_marked_surface import STATIC_RADIUS,ROUNDING,RIM,RB,ZTOP,MARK_HEIGHT,MARKS


def sine_node(i,n):
    if i==0:return val(0)
    if 2*i==n:return val(1)
    # Rational bounds on pi; Taylor remainder after degree 35 is no larger than x^37/37!.
    pi=union(Q(3141592653589793238462643383279,10**30),Q(3141592653589793238462643383280,10**30))
    x=pi*Q(i,n);p=x;result=x
    for k in range(1,18):
        p=p*x.sq()/((2*k)*(2*k+1))
        result=result+(-p if k%2 else p)
    tail=p*x.sq()/(36*37)
    return (result+I(-tail.hi,tail.hi)).meet(union(0,1))


def series_table(n,tau,mark_divisions):
    if n<2 or n%2 or mark_divisions<1:raise ValueError('invalid full stationary partition')
    pi=union(Q(3141592653589793238462643383279,10**30),Q(3141592653589793238462643383280,10**30))
    S,c,rb,ri,zt,H=map(val,(STATIC_RADIUS,ROUNDING,RB,RIM,ZTOP,MARK_HEIGHT))
    half=[sine_node(i,n) for i in range(n//2+1)]
    sn=half+half[-2::-1]
    cs=half[::-1]+[-v for v in half[1:]]
    step=pi/n
    integ=val(0);boxes=[];labels=[]
    rads=[-val(tau),val(tau)]
    def expose(label,r,z,centers):
        labels.append(label)
        row=[]
        for a in (r,z,*centers):
            row.extend((np.nextafter(float(Q(a.lo,DEN)),-np.inf),
                        np.nextafter(float(Q(a.hi,DEN)),np.inf)))
        boxes.append(row)
    def revolved(label,r,z,s,c):
        centers=[]
        for delta in rads:
            centers.extend((r+delta*s,z+delta*c))
        expose(label,r,z,centers)
    revolved(['flat top'],union(rb,ri),zt,val(0),val(1))
    for i in range(n):
        s=union(sn[i],sn[i+1]);v=union(cs[i],cs[i+1])
        increment=step*s.sqrt()
        heights=union(integ,integ+increment)
        r=ri+S*s+2*c*s.sqrt();z=zt-S*(1-v)-c*heights
        revolved(['shoulder',i,n],r,z,s,v)
        integ=integ+increment
    zb=zt-2*S-c*integ
    revolved(['full bottom reference disk'],union(0,ri),zb,val(0),val(-1))
    for im,(cx,cy,radius) in enumerate(MARKS):
        cx,cy,r0=map(val,(cx,cy,radius))
        # Every square touches only one nonflat support. Outside the disk h=0.
        edges=[val(Q(2*j,mark_divisions)-1)*r0 for j in range(mark_divisions+1)]
        for i in range(mark_divisions):
            dx=union(edges[i],edges[i+1])
            for j in range(mark_divisions):
                dy=union(edges[j],edges[j+1])
                q=1-(dx.sq()+dy.sq())/r0.sq()
                if q.hi<=0:continue
                q=I(max(0,q.lo),min(DEN,q.hi));rt=q.sqrt()
                x=cx+dx;y=cy+dy
                z=zb-H*q.sq()*rt
                coef=-5*H*q*rt/r0.sq()
                hx=coef*dx;hy=coef*dy
                norm=(1+hx.sq()+hy.sq()).sqrt()
                r=(x.sq()+y.sq()).sqrt()
                centers=[]
                for delta in rads:
                    a=x-delta*hx/norm;b=y-delta*hy/norm
                    centers.extend(((a.sq()+b.sq()).sqrt(),z-delta/norm))
                expose(['marked bottom',im,i,j,mark_divisions],r,z,centers)
    return dict(boxes=np.asarray(boxes),labels=labels,theta_partition=n,mark_partition=mark_divisions,
                exact_bottom_height_times_2pow88=zb.pack(),radius=float(tau))


def down(x):
    return np.nextafter(x,-np.inf)


def up(x):
    return np.nextafter(x,np.inf)


def square(x):
    lo,hi=x
    a=lo*lo;b=hi*hi
    return np.maximum(0,np.where((lo<=0)&(hi>=0),0.,down(np.minimum(a,b)))),up(np.maximum(a,b))


def norm(x,y):
    a,b=square(x);c,d=square(y)
    return np.maximum(0,down(np.sqrt(np.maximum(0,down(a+c))))),up(np.sqrt(up(b+d)))


def clearance(P,N,tau,table):
    if not np.isfinite(P).all() or not np.isfinite(N).all() or table['radius']!=tau:
        raise ValueError('invalid moving normal or different certified stationary geometry')
    box=np.asarray(table['boxes'])
    def gap(x,static):
        a,b=x;lo,hi=static
        return np.maximum(0.,np.maximum(down(a[:,None]-hi),down(lo-b[:,None])))
    def check(rad,z,r0,z0,r2):
        a=gap(rad,r0);b=gap(z,z0)
        return down(down(down(a*a)+down(b*b))-r2[:,None])
    def shifted(k,delta):
        a=delta*N[:,k]
        return down(P[:,k]+down(a)),up(P[:,k]+up(a))
    def axis(col):return box[:,col],box[:,col+1]
    raw_r=norm((P[:,0],P[:,0]),(P[:,1],P[:,1]));raw_z=(P[:,2],P[:,2])
    norm2=up(up(up(N[:,0]**2)+up(N[:,1]**2))+up(N[:,2]**2))
    r2=up(tau*tau)
    results=[]
    for sign,col in ((-1,4),(1,8)):
        delta=sign*tau;sr=norm(shifted(0,delta),shifted(1,delta))
        first=check(sr,shifted(2,delta),axis(0),axis(2),up(r2*norm2))
        second=check(raw_r,raw_z,axis(col),axis(col+2),np.full(len(P),r2))
        for order,slack in [('moving source',first),('stationary source',second)]:
            row,cell=np.unravel_index(int(np.argmin(slack)),slack.shape)
            lower=np.min(slack,axis=1)
            results.append(dict(sign=sign,source_order=order,lower_at_each_moving_label=lower,
                         least_lower=float(slack[row,cell]),source_row=int(row),
                         stationary_cell=table['labels'][cell],unresolved_moving_count=int(np.count_nonzero(lower<0))))
    return results
