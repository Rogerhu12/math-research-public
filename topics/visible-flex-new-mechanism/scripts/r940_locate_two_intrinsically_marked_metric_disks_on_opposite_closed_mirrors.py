"""Use curvature and physical escape distances on two genuine axial neighborhoods of the initial sphere."""
import math
import sys
from flint import arb
import r940_a_two_pose_obstruction_outside_eleven_regions_and_a_true_local_quartic_position_change as base


def difference(row):
    return [b-a for a,b in zip(row,row[1:])]


def tensor(P,rv,rp):
    jets=[]
    for co in P:
        co=list(co)
        for i in range(rv):
            co=difference(co)
        n=5-rv
        co=[z*base.q.scale*(math.factorial(5)//math.factorial(n)) for z in co]
        for j in range(rp):
            co=[p.derivative() for p in co]
        power=[]
        for k in range(n+1):
            power.append(math.comb(n,k)*co[0])
            co=difference(co)
        jets.append(power)
    return jets


def evaluate(coeff,f,x):
    vec=[]
    for row in coeff:
        y=arb(0)
        for p in reversed(row):
            y=y*f+p(x)
        vec.append(y)
    return vec


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def gaussian(T,f,x):
    U,V,A,B,C=[evaluate(z,f,x) for z in T]
    N=[U[(i+1)%3]*V[(i+2)%3]-U[(i+2)%3]*V[(i+1)%3] for i in range(3)]
    det=dot(N,N)
    if not det>0:
        raise ArithmeticError('metric interval contains zero')
    return (dot(N,A)*dot(N,C)-dot(N,B)**2)/det**2


def enclosure(left,right,denom):
    return arb(left+right)/ (2*denom)+arb(0,arb(right-left)/(2*denom))


def cell(P,edge_dir,xend):
    E=tensor(P,0,0)
    T=[tensor(P,i,j) for i,j in ((1,0),(0,1),(2,0),(1,1),(0,2))]
    cuts=16
    lower=upper=radial=angular=None
    for a in range(cuts):
        f=enclosure(a,a+1,cuts)
        for b in range(cuts):
            x=enclosure(2*b-cuts,2*b+2-cuts,cuts)
            curv=gaussian(T,f,x)
            lower=curv.lower() if lower is None else min(lower,curv.lower())
            upper=curv.upper() if upper is None else max(upper,curv.upper())
        boundary=evaluate(E,f,arb(xend))[edge_dir].lower()
        angular=boundary if angular is None else min(angular,boundary)
    for b in range(cuts):
        x=enclosure(2*b-cuts,2*b+2-cuts,cuts)
        boundary=evaluate(E,arb(1),x)[2].lower()
        radial=boundary if radial is None else min(radial,boundary)
    return lower,upper,radial,angular


def cap_area(k,r):
    if k>0: return 4*arb.pi()*(k.sqrt()*r/2).sin()**2/k
    if k<0: return 4*arb.pi()*((-k).sqrt()*r/2).sinh()**2/(-k)
    return arb.pi()*r*r



def distance_interval(A,B):
    mins=[]
    for a,b in zip(A,B):
        x=a-b
        lower=arb(0) if x.contains(0) else min(abs(x.lower()),abs(x.upper()))
        mins.append(lower)
    return sum(t*t for t in mins).sqrt().lower()


def tube_info(P,side):
    T=[tensor(P,i,j) for i,j in ((1,0),(0,1),(2,0),(1,1),(0,2))]
    E=tensor(P,0,0)
    cuts=8
    sidevals=[];start=[];stop=[]
    kr=None
    xe=1 if side==0 else -1
    for a in range(cuts):
        ff=enclosure(a,a+1,cuts)
        ed=evaluate(E,ff,arb(xe))
        q=ed[1-side].lower()
        sidevals.append(q)
        for b in range(cuts):
            xx=enclosure(2*b-cuts,2*b+2-cuts,cuts)
            curv=gaussian(T,ff,xx)
            kr=curv if kr is None else kr.union(curv)
    for b in range(cuts):
        xx=enclosure(2*b-cuts,2*b+2-cuts,cuts)
        start.append(evaluate(E,arb(0),xx))
        stop.append(evaluate(E,arb(1),xx))
    xaxis=-1 if side==0 else 1
    center=evaluate(E,arb(0),arb(xaxis))
    return kr,min(sidevals),start,stop,center


def main():
    base.initialize(sys.argv[4])
    eta=arb(36)/10**6;kscale=(10*eta).exp();cape=(-eta).exp()
    old_label_distortion=((1+arb(137)/10**6)/(1-arb(137)/10**6)).sqrt()
    max_bilip=1+arb(45)/10**6
    discrepancy=(max_bilip-1+old_label_distortion-1)*arb('2.2868')
    assert discrepancy<arb('.000417')
    data=[]
    for side in (0,1):
        rows={}
        for a in range(4):
            j=239-a if side else a
            raw=base.full(j)
            for k in range(89):
                P=base.quartics(raw,j,k)[2][0][0]
                rows[a,k]=tube_info(P,side)
            print('BOUND_MERIDIAN_AND_OFFSET',side,j,flush=True)
        data.append(rows)
        base.cache.clear()
    best=0;candidate=None
    for center in range(1,87):
        for depth in (1,2,3,4,6,8):
            lo=max(0,center-depth);hi=min(89,center+depth)
            if lo>=center or center>=hi:continue
            for ng in range(1,5):
                if ng>2 and lo<53 and hi>48:continue
                bounds=[];escape=None
                for side,rows in enumerate(data):
                    pt=rows[0,center][4]
                    ks=[rows[j,k][0] for j in range(ng) for k in range(lo,hi)]
                    low=min(z.lower() for z in ks);high=max(z.upper() for z in ks)
                    low=low/kscale if low>0 else low*kscale
                    high=high*kscale if high>0 else high/kscale
                    outward=min(rows[ng-1,k][1] for k in range(lo,hi))
                    radial=min(distance_interval(pt,b) for j in range(ng) for b in rows[j,hi-1][3])
                    # At lo=0 the waist mirror gives another copy of the same data;
                    # restricting to the north box is always safe here.
                    radial=min(radial,min(distance_interval(pt,b) for j in range(ng) for b in rows[j,lo][2]))
                    esc=cape*min(outward,radial)-discrepancy
                    escape=esc if escape is None else min(escape,esc)
                    bounds.append((low,high))
                if not escape>arb('.001'):continue
                # Both centers have the same verified curvature bounds on every
                # ball of this radius, allowing the small displacement along a mirror.
                for side in (0,1):
                    A=bounds[side][0];B=bounds[1-side][1]
                    ka=math.floor(float(A)*100-1.e-7);kb=math.ceil(float(B)*100+1.e-7)
                    if ka<=kb:continue
                    a,b=arb(ka)/100,arb(kb)/100
                    assert A>a and B<b
                    R=math.floor(float(escape)*1.e6-1.e-6)
                    assert escape>arb(R)/10**6
                    r=arb(R-3)/10**6
                    if r>arb('.036'):r=arb('.036')
                    def test(n):
                        lam=1+arb(n)/10**8
                        return lam*r<arb(R)/10**6 and cap_area(b,r)>lam**2*cap_area(a,lam*r)
                    if not test(best+1):continue
                    mn,mx=best+1,4501
                    while mx>mn+1:
                        mid=(mn+mx)//2
                        if test(mid):mn=mid
                        else:mx=mid
                    best=mn
                    candidate=[center,lo,hi,ng,side,ka,kb,R,float(r),best]
                    print('CERTIFIED_PAIRED_BALL_HUNDREDTHS_PPM',candidate,flush=True)
    print('BEST_MERIDIAN_DISK_PAIR',best,candidate,flush=True)

if __name__=='__main__':
    main()
