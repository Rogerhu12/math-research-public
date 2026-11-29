"""Complete compact images over rational boxes; area weights and support estimates over all Euclidean motions."""
from fractions import Fraction as Q
from functools import lru_cache
from math import factorial

import numpy as np

from r860_enclosed_material_metric_and_hard_traces import I, add, bound, div, mul, neg, sqrtI, sub
from r860_whole_positive_outer_collar import CUT,RB,SIM,ZTOP,pack_interval,unpack
from r862_raw_central_curvature_and_complete_gram_boxes import square, hull
from r865_broad_stationary_bottom_and_physical_gates import BOTTOM,HEIGHT,RADIUS,SHIFT

SCALE=1<<28
PI0=Q('3.14159265358979323846264338327950288')
PI=(PI0,PI0+Q(1,10**35))
TOP_RIM=Q.from_float(float(RB)+.001)
A,C=Q.from_float(.070),Q.from_float(.0003)
BOT=Q.from_float(BOTTOM)


def trig(q,sine):
    """q is a fraction of pi in [0,1]. Two-sided Taylor remainder plus the pi interval."""
    if q==0:return I(0 if sine else 1)
    if q==1:return I(0 if sine else -1)
    if q==Q(1,2):return I(1 if sine else 0)
    x=q*PI0
    part=sum((-1)**j*x**(2*j+int(sine))/factorial(2*j+int(sine)) for j in range(19))
    end=36+int(sine)
    error=x**(end+1)/factorial(end+1)+q*(PI[1]-PI[0])
    return bound(max(-1,part-error),min(1,part+error))


trig=lru_cache(maxsize=4096)(trig)


def trig_range(a,b,sine):
    ends=[trig(a,sine),trig(b,sine)]
    if sine and a<=Q(1,2)<=b:ends.append(I(1))
    return hull(*ends)


def turn(start,end,n):
    """Continuous side derivative integrated in original turn parameter, including two integrable endpoints."""
    lo,hi=I(0),I(0)
    def circular(theta):
        return mul(A,sub(trig(theta,True),trig(start,True))),mul(A,sub(trig(theta,False),trig(start,False)))
    cells=[]
    for i in range(n):
        a,b=Q(i,n),Q(i+1,n);v,w=start+(end-start)*a,start+(end-start)*b
        sin_theta=trig_range(v,w,True);cos_theta=trig_range(v,w,False)
        if i in (0,n-1):
            mass=(b-a,sqrtI(2*(b-a))[1])
        else:
            mass=div(b-a,sqrtI(trig_range(a,b,True)))
        weight=mul(C,mul(mul(PI,end-start),mass))
        dr=mul(weight,cos_theta);dz=neg(mul(weight,sin_theta))
        rc=mul(A,sub(sin_theta,trig(start,True)))
        zc=mul(A,sub(cos_theta,trig(start,False)))
        cells.append((add(rc,add(lo,hull(0,dr))),add(zc,add(hi,hull(0,dz)))))
        lo,hi=add(lo,dr),add(hi,dz)
    r,z=circular(end)
    return cells,(add(r,lo),add(z,hi))


def true_side(n):
    if n<2:raise ValueError('need separate left and right integrable endpoints')
    turn1,end1=turn(Q(0),Q(3,4),n);turn2,end2=turn(Q(3,4),Q(1),n)
    def move(p,base):
        return tuple(add(x,y) for x,y in zip(p,base,strict=True))
    a=(TOP_RIM,ZTOP);b=move(end1,a)
    drop=sub(BOT,add(b[1],end2[1]))
    if drop[1]>=0:raise ArithmeticError('actual outer straight cone must descend')
    # At the original true angle 3pi/4 the radial and vertical increments agree.
    c=move((drop,drop),b);end=move(end2,c)
    mer=[move(p,a) for p in turn1]
    mer.extend(move((mul((Q(j,n),Q(j+1,n)),drop),)*2,b) for j in range(n))
    mer.extend(move(p,c) for p in turn2)
    return mer,end[0]


def quarter(u,v,quadrant):
    # cos,sin of 2 atan(parameter). Both monotone on [0,1].
    def pair(t):
        return (1-t*t)/(1+t*t),2*t/(1+t*t)
    c0,s0=pair(u);c1,s1=pair(v);c=(c1,c0);s=(s0,s1)
    return ((c,s),(neg(s),c),(neg(c),neg(s)),(s,neg(c)))[quadrant]


def as_fixed(box):
    """Outward conversion to signed binary fixed-point AABBs; each box contains an actual spatial point."""
    return [[int(Q(a)*SCALE//1),int(-(-Q(b)*SCALE//1))] for a,b in map(I,box)]


def fixed_vertices(points):
    p=np.asarray(points,dtype='<f8')
    if p.ndim!=2 or p.shape[1]!=3 or not np.isfinite(p).all() or np.max(abs(p))>4:
        raise ValueError('unexpected original spatial coordinates')
    # Exact multiplication by a power of two for these bounded binary64 coordinates.
    return np.stack((np.floor(p*SCALE),np.ceil(p*SCALE)),axis=-1).astype(np.int64)


def stationary_disk(r,c,s):
    x,y=mul(r,c),mul(r,s);z=I(BOT)
    for center in (-SHIFT,SHIFT):
        d=add(square(x),square(sub(y,center)))
        q=sub(1,div(d,RADIUS**2));q=tuple(max(0,a) for a in q)
        z=sub(z,mul(HEIGHT,mul(square(q),sqrtI(q))))
    return x,y,z


def image_boxes(atlas,donor,nr,na):
    """A full continuous R862 raw finite two-axis image, its real positive end, original complete side and new bottom."""
    if min(nr,na)<2 or max(nr,na)>512:raise ValueError('invalid material subdivision')
    mer,rend=true_side(nr)
    radial=[]
    for j in range(nr):
        y=(Q(j,nr),Q(j+1,nr));t=mul(Q(3,4),y)
        radial.append(('core',(t,neg(div(mul(square(t),t),3)),I(0),square(t))))
    for k,(l,h) in enumerate(zip(atlas.breaks,atlas.breaks[1:])):
        for j in range(nr):
            u=l+(h-l)*Q(j,nr);v=l+(h-l)*Q(j+1,nr)
            xy,m,a,_,_=atlas.radial(k,u,v)
            radial.append(('shoulder',(xy[0][0],xy[1][0],m[0],a[0])))
    z=[]
    for j in range(nr+1):
        d=CUT*Q(j,nr)
        z.append(I(ZTOP) if not d else unpack(donor.collar_point(d)['z']))
    for j in range(nr):
        d=(CUT*Q(j,nr),CUT*Q(j+1,nr))
        radial.append(('outer',(sub(RB,mul(SIM,d)),I(0),hull(z[j],z[j+1]),I(0))))
    static=[('platform',((RB,TOP_RIM),I(ZTOP)))]+[('side',v) for v in mer]
    static+= [('bottom',mul(rend,(Q(j,nr),Q(j+1,nr)))) for j in range(nr)]
    active=[];fixed=[]
    for quadrant in range(4):
        for i in range(na):
            co,si=quarter(Q(i,na),Q(i+1,na),quadrant)
            cos2=sub(square(co),square(si))
            c3=mul(co,sub(mul(4,square(co)),3))
            s3=mul(si,sub(3,mul(4,square(si))))
            for tag,(a,b,m,h) in radial:
                active.append(as_fixed((add(mul(a,co),mul(b,c3)),sub(mul(a,si),mul(b,s3)),add(m,mul(h,cos2)))))
            for tag,section in static:
                if tag=='bottom':
                    row=stationary_disk(section,co,si)
                else:
                    r,height=section
                    row=(mul(r,co),mul(r,si),height)
                fixed.append(as_fixed(row))
    return dict(active=np.asarray(active,np.int64),fixed=np.asarray(fixed,np.int64),
                class_counts=dict(core=nr,shoulder=nr*len(atlas.patches),outer=nr,
                          platform=1,side=len(mer),bottom=nr,angles=4*na),
                side_bottom_radius=pack_interval(rend),scale=SCALE,continuum=True)


def rotate(active):
    out=active[:,[1,0,2],:].copy()
    out[:,0,:]=-out[:,0,::-1]
    return out


def diameter_bound(a):
    sides=a[:,:,1].max(axis=0)-a[:,:,0].min(axis=0)
    return sqrtI(sum(Q(int(j),SCALE)**2 for j in sides))[1]


def center_width(a,v):
    # Bound supports by maxima/minima over all coordinate boxes. Each one is occupied.
    left=np.where(v[None,:]>=0,a[:,:,0],a[:,:,1])@v
    right=np.where(v[None,:]>=0,a[:,:,1],a[:,:,0])@v
    return int(left.max()-right.min()),int(right.max()-left.min())


def integral_face(active,fixed,face,level,row,j0,j1):
    """Signed contributions J_1,J_2,J_3 of the whole two phases, one block on a cube face."""
    if face not in range(6) or not 0<=level<=15:raise ValueError('invalid sphere face or depth')
    n=1<<level;axis=face//2
    if not (0<=row<n and 0<=j0<j1<=n):raise ValueError('invalid sphere cell range')
    others=[j for j in range(3) if j!=axis];sgn=(-1,1)[face%2]
    inputs=(np.vstack((active,fixed)),np.vstack((rotate(active),fixed)))
    for cloud in inputs:
        if cloud.dtype!=np.int64 or abs(cloud).max()>4*SCALE or np.any(cloud[:,:,0]>cloud[:,:,1]):
            raise ValueError('spatial cover exceeds exact int64 support contract')
    # For unnormalized v, osc width <= sum coordinate ranges times |delta v_i|.
    pads=[sum(int(cloud[:,j,1].max()-cloud[:,j,0].min()) for j in others) for cloud in inputs]
    sums=[I(0),I(0),I(0)]
    for j in range(j0,j1):
        ia,ib=2*row+1-n,2*j+1-n
        v=np.zeros(3,np.int64);v[axis]=sgn*n;v[others]=[ia,ib]
        widths=[]
        for cloud,pad in zip(inputs,pads,strict=True):
            lo,hi=center_width(cloud,v)
            widths.append((max(Q(0),Q(lo-pad,n*SCALE)),Q(hi+pad,n*SCALE)))
        base=add(1,add(square((Q(ia-1,n),Q(ia+1,n))), square((Q(ib-1,n),Q(ib+1,n)))))
        for p in (1,2,3):
            def power(box):
                return box[0]**p,box[1]**p
            delta=sub(power(widths[1]),power(widths[0]))
            k=(p+3)//2
            denom=(base[0]**k,base[1]**k)
            if (p+3)%2:denom=mul(denom,sqrtI(base))
            piece=div(mul(Q(4,n*n),delta),denom)
            sums[p-1]=add(sums[p-1],piece)
    return [pack_interval(z) for z in sums]


def finish(tiles,active,fixed):
    D=max(diameter_bound(np.vstack((a,fixed))) for a in (active,rotate(active)))
    if D<=0:raise ValueError('positive whole closed image diameter required')
    total=[I(0),I(0),I(0)]
    for values in tiles:
        for i,x in enumerate(values):total[i]=add(total[i],unpack(x))
    rows=[]
    for i,x in enumerate(total,1):
        gap=div(x,mul(4,PI))
        lower=max(Q(0),gap[0],-gap[1])/(2*i*D**(i-1))
        rows.append(dict(p=i,signed_J_difference=pack_interval(gap),whole_E3_lower=pack_interval(I(lower))))
    return dict(whole_diameter_upper=pack_interval(I(D)),powers=rows)
