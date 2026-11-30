"""Whole-space and whole-phase fixed-g Gram bound for the actual six-packet field."""
import argparse
from fractions import Fraction as Q
import hashlib
import importlib.util
import json
from math import comb, isqrt
from pathlib import Path

HERE=Path(__file__).resolve().parent
REMAIN=HERE/'3f95_strong_packet_gram_remainders.py'
spec=importlib.util.spec_from_file_location('packet_remainders',REMAIN)
R=importlib.util.module_from_spec(spec);spec.loader.exec_module(R)
P=R.P;I=P.I
TH=Q(83,2000);W=Q(1,100)


def flip(poly):
    return [(-1)**i*sum(comb(j,i)*v for j,v in enumerate(poly) if j>=i)
            for i in range(len(poly))]


def pieces():
    e=Q(1,25);r=Q(47,100)
    lo=[Q(0),0,0,e/(1-e),-e/(2*(1-e))]
    mi=[e/(2*(1-e)),(1-2*e)/(1-e)]
    hi=[-v for v in flip(lo)];hi[0]+=1
    rise=[(r*e,lo),(r*(1-2*e),mi),(r*e,hi)]
    a=Q(0);out=[]
    for length,poly in rise+[(1-2*r,[Q(1)])]+[(l,flip(f)) for l,f in reversed(rise)]:
        poly=list(map(Q,poly));square=P.conv(poly,poly)
        # primitives for ∫p, ∫p², ∫(local coordinate) p² on this normalized span
        ints=[P.integral(poly),P.integral(square),P.integral([Q(0)]+square)]
        out.append((a,length,ints));a+=length
    assert a==1
    return out


def integrals(z,ps):
    """Local suffix integrals of p, p^2 and local material s p^2."""
    i1=i2=i3=Q(0)
    for a,l,ints in ps:
        if z>=a+l:continue
        h=max(Q(0),(z-a)/l)
        m1,m2,m3=[l*(sum(f)-P.at(f,h)) for f in ints]
        i1+=m1;i2+=m2;i3+=a*m2+l*m3
    return i1,i2,i3


def symmetric(x):
    a=I(x);return I(-a.h,a.h)


def angular_boxes(n):
    ps=pieces();total=integrals(Q(0),ps);m2=total[1]
    assert total[0]==Q(53,100) and total[2]==m2/2
    tau=I(3).sqrt()/2
    z1=[(I(1),I(0)),(I(-Q(1,2)),tau),(I(-Q(1,2)),-tau)]
    z2=[(a,-b) for a,b in z1]
    # A' = theta w c_j p, D' = -theta^2 w^2 times a rotated partial sum.
    # The complete suffix sums of the 3 equally spaced unit directions have
    # modulus <=1. A partial terminal packet is their convex interpolation.
    wa=symmetric(TH*W*Q(3,2*n));wd=symmetric(TH**2*W**2*m2*Q(3,2*n))
    ans=[]
    for j in range(n):
        u=Q(3*(2*j+1),2*n)
        ar=ai=dr=di=I(0)
        for k in range(3):
            if u>=k+1:continue
            m,s,t=total if u<=k else integrals(u-k,ps)
            e=(k-u)*s+t
            ar+=z1[k][0]*m;ai+=z1[k][1]*m
            dr+=z2[k][0]*e;di+=z2[k][1]*e
        ar=-ar*(TH*W)+wa;ai=-ai*(TH*W)+wa
        dr=dr*(TH**2*W**2)+wd;di=di*(TH**2*W**2)+wd
        ans.append((dr,di,ar**2-ai**2,2*ar*ai))
    return ans


def taper_boxes(n):
    length=Q(133,500);half=length/(2*n)
    ra=symmetric(8*half);rv=symmetric(62*half);rw=symmetric(8657*half)
    for j in range(n):
        x=Q(27,250)+Q(2*j+1,2*n)*length
        a,v,w=P.get_a(x);a=a+ra;v=v+rv;w=w+rw
        # a lies in [0,1] on the complete taper, and |a''|<62 from its formula.
        a=I(max(a.l,0),min(a.h,P.D))
        w=I(max(w.l,-62*P.D),min(w.h,62*P.D))
        aw=a*w
        yield aw+v**2,-aw/2


def proof(n,m):
    if min(n,m)<1:raise ValueError('partitions must be positive')
    angles=angular_boxes(m)
    maximum=0;position=None
    for i,(g,h) in enumerate(taper_boxes(n)):
        for j,(c,d,a,b) in enumerate(angles):
            xx=g*c+h*a;yy=g*d+h*b
            ss=max(-xx.l,xx.h)**2+max(-yy.l,yy.h)**2
            if ss>maximum:maximum=ss;position=(i,j)
    amplitude=Q(isqrt(maximum)+1,P.D)
    r=R.bounds()
    # Both the true phase and its 48-term mean have error <= re in E.
    # F and G below are already true deviations from that mean.
    upper=max(amplitude+2*r['re']+r['rf'],r['rg']+r['rf'])/r['lo']
    exact_upper=I(upper).h
    lower=P.proof()['target_free_lower']
    return dict(x_partitions=n,y_partitions=m,symmetric_halves=True,critical_box=position,
                leading_amp_upper=I(amplitude).h,energy_remainder=I(r['re']).h,
                F_deviation=I(r['rf']).h,G_deviation=I(r['rg']).h,g_min=I(r['lo']).l,
                same_g_whole_upper=exact_upper,real_two_phase_lower=lower,unit=P.D,
                approximate=[float(Q(lower,P.D)),float(Q(exact_upper,P.D))],
                identities={p.name:hashlib.sha256(p.read_bytes()).hexdigest()
                            for p in (Path(__file__),REMAIN,P.Path(P.__file__))})


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--x',type=int,default=512)
    parser.add_argument('--y',type=int,default=384);q=parser.parse_args()
    print(json.dumps(proof(q.x,q.y)))

