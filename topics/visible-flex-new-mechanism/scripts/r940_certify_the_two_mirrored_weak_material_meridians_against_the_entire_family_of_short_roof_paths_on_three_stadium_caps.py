"""Only exact rational and alternating-series bounds on the three specified references."""
from fractions import Fraction as F
from math import factorial
import json
from pathlib import Path

def q(s):return F(str(s))
def sin_hi(x):return x-x**3/6+x**5/120
def cos_lo(x):return 1-x*x/2+x**4/24-x**6/720
def cos_hi(x):return 1-x*x/2+x**4/24
def show(x):return [str(x),float(x)]
def run():
    R=q(.996);e=q(.00001);b=1+F(22,65);A=F(1)
    for i in range(3,66,2):A*=F(i-1,i)
    A=1+22*A
    tau=q(.95);hardsep=2*((1-tau)*b+tau*A)
    assert A<q(4.407) and b-R<q(.343)
    rows=[]
    for d,B,end in [(q(.04),q(3.61),q(1.10)),(q(.18),q(3.72),q(1.34)),(q(.20),q(3.72),q(1.34))]:
        r=2*(B+R)/10
        W=B-end
        assert B*B*(1-e)-(A-R)**2>q(1.1)**2
        # Each core point on a true convex rounding moves monotonically in
        # horizontal radial scaling and y. The second unit normal also moves
        # by at most this variation divided by its positive cylinder radius.
        variation=(A-R+b-R)*e+(B**2+(A-R)**2)*e/q(2.2)
        turn_extra=variation/(B*(1-e))
        path=2*(R*(F(355,113)/2+turn_extra)+variation+b-R)
        assert path<q(3.816)
        axispath=R*F(355,113)+2*(b-R)+2*(B+b-R)*(e/(2-e))
        assert axispath<q(3.8141)
        ymax=q(.46);cosh=1/(1-(d*ymax)**2/2);t=23*d
        n2=d*d*t*t*cosh*cosh/(1+t*t-t*t*cosh*cosh)
        assert n2<q(1.04)**2
        if d==q(.04):
            n=q(.0372);L=q(.80025);alpha=q(.0113);beta=alpha+L/r
            assert q(.8)**2*(1+2*(q(.42)*n)**2)<L**2
            assert sin_hi(beta)<q(.772)
            first=r*(cos_hi(alpha)-cos_lo(beta));late=0
            axial_change=first+W*sin_hi(beta)
            sep=hardsep-q(.003348)
            axisexcess=(sep-axispath)/2-axial_change
            # cos_hi bounds the denominator from above. The sine tangent is
            # used only up to its maximum and then capped at one.
            curvature_moment=axisexcess/cos_hi(beta)
            assert curvature_moment>q(.118)
            assert 2*curvature_moment/W**2>q(.0374)
        else:
            n=q(1.5)
            assert q(.453)**2>q(.20464) and n*q(.30)<q(.5)
            early=q(.68)+n*n*(q(.453)**3-q(.30)**3)/3
            late=q(.36)+n*n*q(.30)**3/3
            assert early<q(.730) and late<q(.381)
            beta=early/r
            first=r*(1-cos_lo(beta))
            axial_change=first+(late+W)*sin_hi(beta)
            sep=hardsep
            assert (early+late)/r+d*q(.30)*F(6,1)<q(1.57)
        price=sep-2*axial_change-path
        assert price>q(.12)
        rows.append(dict(d=show(d),radius_lower=show(r),hard_z_lower=show(sep),
                         cap_pair_path_upper=show(path),axial_roof_path_upper=show(axispath),
                         hard_n_squared_upper=show(n2),first_angle_upper=show(beta),
                         inward_travel_if_straight=show(axial_change),shortage=show(price)))
    out=Path('proof');out.mkdir(exist_ok=True)
    (out/'three-exact-mirrored-stadium-shortages.json').write_text(json.dumps(rows,indent=2))
    print(json.dumps([{k:v[1] for k,v in r.items()} for r in rows]))
if __name__=='__main__':run()
