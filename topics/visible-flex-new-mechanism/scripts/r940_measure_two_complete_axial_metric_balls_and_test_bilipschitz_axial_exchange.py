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


def main():
    base.initialize(sys.argv[4])
    regions=[]
    for side in (0,1):
        tile={}
        for j0 in range(4):
            j=j0 if side==0 else 239-j0
            raw=base.full(j)
            for k in range(4):
                P=base.quartics(raw,j,k)[2][0][0]
                tile[j0,k]=cell(P,1-side,1 if side==0 else -1)
                print('ESCAPE_AND_K',side,j,k,*[str(x) for x in tile[j0,k]],flush=True)
        regions.append(tile)
        base.cache.clear()
    # A diagonal with each log-scale bounded by 36 ppm preserves the estimates
    # below with a factor exp(360ppm) on K and exp(-36ppm) on separations.
    eta=arb(36)/10**6
    scale=(10*eta).exp()
    best=0
    for nj in range(1,5):
        for nk in range(1,5):
            idx=[(j,k) for j in range(nj) for k in range(nk)]
            high=min(regions[0][key][0] for key in idx)
            low=max(regions[1][key][1] for key in idx)
            high=high/scale if high>0 else high*scale
            low=low*scale if low>0 else low/scale
            escape=min(min(data[j,nk-1][2] for j in range(nj)) for data in regions)
            escape=min(escape,min(min(data[nj-1,k][3] for k in range(nk)) for data in regions))
            escape*=(-eta).exp()
            # Use conservative printed rational numbers for every consequence.
            kl=math.floor(float(high)*100-1.e-7)
            kh=math.ceil(float(low)*100+1.e-7)
            radius=math.floor(float(escape)*1.e6-1.e-6)
            if radius<10 or kl<=kh:continue
            kx,ky=arb(kl)/100,arb(kh)/100
            assert high>kx and low<ky and escape>arb(radius)/10**6
            # The radial comparison at both ends is available up to the common
            # escape radius. lambda-bilipschitz would force A_y(r)<=lambda^2 A_x(lambda*r).
            r=arb(radius-3)/10**6
            e=0
            for n in range(1,2001):
                lam=1+arb(n)/10**7
                if not (lam*r<arb(radius)/10**6 and cap_area(ky,r)>lam**2*cap_area(kx,lam*r)):break
                e=n
            print('BALL_AREA_LOWER',nj,nk,kl,kh,radius,'bilip_tenths_ppm',e,flush=True)
            best=max(best,e)
    print('BEST_AXIAL_BALL_BILIPSCHITZ_TENTHS_PPM',best,flush=True)
if __name__=='__main__':
    main()
