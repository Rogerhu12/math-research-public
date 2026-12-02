"""Rational reach and differential budgets for the matched complete central surgery."""
from fractions import Fraction as F


class Box:
    def __init__(self,a,b=None):
        self.a,self.b=F(a),F(a if b is None else b)
    def __neg__(self):
        return Box(-self.b,-self.a)
    def __add__(self,x):
        if not isinstance(x,Box):x=Box(x)
        return Box(self.a+x.a,self.b+x.b)
    __radd__=__add__
    def __sub__(self,x):
        return self+(-x)
    def __rsub__(self,x):
        return (-self)+x
    def __mul__(self,x):
        if not isinstance(x,Box):x=Box(x)
        vals=[a*b for a in (self.a,self.b) for b in (x.a,x.b)]
        return Box(min(vals),max(vals))
    __rmul__=__mul__
    def __pow__(self,n):
        assert self.a>=0
        return Box(self.a**n,self.b**n)
    def absolute(self):
        return max(abs(self.a),abs(self.b))


def main():
    width=F(".04");span=F(".9")*width
    sup=[F(0)]*5
    for i in range(4096):
        u=Box(F(i,4096),F(i+1,4096));h=width/10+span*u
        w=(1-u)**3*(1+3*u+6*u*u)
        wp=-30*u*u*(1-u)**2*F(1,span)
        wpp=-60*u*(1-u)*(1-2*u)*F(1,span**2)
        terms=(h*w,w+h*wp,2*wp+h*wpp,wp,wpp)
        sup=[max(a,b.absolute()) for a,b in zip(sup,terms)]
    cap=list(map(F,(".013","1.01","141","53","4500")))
    assert all(max(x,b)<c for x,b,c in zip(sup,[width/10,1,0,0,0],cap))
    dx,dx_theta,dx_thetatheta,dy,dy_theta,dy_thetatheta=map(F,("9e-6","8e-5",".001",".00043",".0015","3.5"))
    delta=F(".00002");a=F(".0016");r=F(".1259");R=F(".1265")
    assert dx+cap[0]*dy<delta
    slope_y=cap[3]*dx+cap[1]*dy
    slope_u=dx_theta+cap[0]*dy_theta
    ly,lu,cross=map(F,(".85",".30",".1"))
    assert ((slope_y/ly)**2+(slope_u/lu)**2)/(1-cross)<a*a
    h_yy=cap[4]*dx+cap[2]*dy
    h_yu=cap[3]*dx_theta+cap[1]*dy_theta
    h_uu=dx_thetatheta+cap[0]*dy_thetatheta
    def tensor(yy,yu,uu):
        return (yy/ly**2+2*yu/(ly*lu)+uu/lu**2)/(1-cross)
    change_normal=a/(1-a)
    k_lim=(F("6.2")+tensor(h_yy,h_yu,h_uu)+change_normal*tensor(14,3,1))/(1-a)**2
    k=F("7.93")
    assert max(k_lim,F("6.69"),1/R)<k<1/r
    d=F(".15")
    # The far-pair quadratic is positive and increasing for d >= .15.
    def separation(d):
        return (d-2*delta)**2-2*r*(d*d/(2*R)+change_normal*d+2*delta)
    assert separation(d)>0 and 2*(1-r/R)*d-4*delta-2*r*change_normal>0
    z=d/(2*R)
    arc=(1+a)*2*R*(z+z**3/(3*(1-z*z)))
    assert arc*k<F("1.57")
    diameter=F("1.2579")+2*delta+2*F("1e-9")
    a_mark=F("3e-6");b_mark=F(".0045")
    marked=r*(1-a_mark)**2/(1+a_mark+r*b_mark)
    assert marked>diameter/10 and F(".06910")>diameter/20
    print("cutoff rational maxima",list(map(float,sup)),"limiting shoulder curvature",float(k_lim),
          "positive separated-pair margin",float(separation(d)),"near arc upper",float(arc),
          "marked reach lower",float(marked),"marked diameter upper",float(diameter),flush=True)


if __name__=="__main__":
    main()
