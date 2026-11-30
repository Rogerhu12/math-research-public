"""Exact rational comparisons for both support-radius tests at the actual R924 hard ends."""
from fractions import Fraction as Q
from math import factorial, isqrt
import json
from pathlib import Path


def q(v):
    return v if isinstance(v,Q) else Q(str(v))


class Box:
    def __init__(self,a,b=None):
        self.a=q(a);self.b=q(a if b is None else b)
        if self.a>self.b:
            raise ArithmeticError('reversed enclosure')

    @staticmethod
    def cast(x):
        return x if isinstance(x,Box) else Box(x)

    def __neg__(self):return Box(-self.b,-self.a)
    def __add__(self,x):
        x=self.cast(x);return Box(self.a+x.a,self.b+x.b)
    __radd__=__add__
    def __sub__(self,x):return self+-self.cast(x)
    def __rsub__(self,x):return self.cast(x)+-self
    def __mul__(self,x):
        x=self.cast(x);v=[self.a*x.a,self.a*x.b,self.b*x.a,self.b*x.b]
        return Box(min(v),max(v))
    __rmul__=__mul__
    def __truediv__(self,x):
        x=self.cast(x)
        if x.a<=0<=x.b:raise ArithmeticError('division through zero')
        return self*Box(1/x.b,1/x.a)
    def __rtruediv__(self,x):return self.cast(x)/self

    def root(self):
        if self.a<0:raise ArithmeticError('negative root')
        unit=2**96
        def lower(x):return isqrt((x.numerator*(unit**2))//x.denominator)
        return Box(Q(lower(self.a),unit),Q(lower(self.b)+1,unit))

    def bounds(self):return [str(self.a),str(self.b)]


def circle(x,sine):
    x=q(x);start=int(sine);powers=list(range(start,26,2))
    a=sum((-1)**j*x**p/factorial(p) for j,p in enumerate(powers))
    p=powers[-1]+2
    b=a+(-1)**len(powers)*x**p/factorial(p)
    return Box(min(a,b),max(a,b))


def cubic(r):return r+r*r*r/3


def certificate():
    rows={}
    def check(name,left,right):
        u=Box.cast(left);v=Box.cast(right);gap=v.a-u.b
        rows[name]={'left':u.bounds(),'right':v.bounds(),'gap':str(gap),'strict':gap>0}
    def inside(name,value,a,b):
        check(name+'-lower',a,value);check(name+'-upper',value,b)
    e=q(1)/2048;r=q(1)/32;t=q(3)/4;rr=r-e
    target=cubic(t)+q(1)/200
    aa=q('.75319');bb=q('.75320')
    check('left-radius-first-cubic',cubic(aa),target)
    check('left-radius-last-cubic',target,cubic(bb))
    for _ in range(80):
        mid=(aa+bb)/2
        if cubic(mid)<target:aa=mid
        else:bb=mid
    rl=Box(aa,bb);sc=(q(6)/5)/(r+r**3)
    c=(1-r*r)/(1+r*r);b=2*r/(1+r*r)
    dy=sc*(rr-rr**3/3)-(rl-rl*rl*rl/3)
    dz=q(4)/25-sc*c*rr**2+rl*rl;dx=-sc*b*rr**2
    ty=(1-rl*rl)/(1+rl*rl);tz=-2*rl/(1+rl*rl)
    ey=(1-rr**2)/(1+rr**2);ez=-2*c*rr/(1+rr**2);ex=-2*b*rr/(1+rr**2)
    inside('true-y',dy,'.5689','.5691');inside('true-z',dz,'.6910','.6912')
    check('true-x',abs(dx),'.003');check('end-tangent-x',abs(ex),'.004')
    inside('left-tangent-y',ty,'.27','.28');inside('left-tangent-minus-z',-tz,'.959','.963')
    inside('right-tangent-minus-z',-ez,'.060','.062')
    n=Box(1-ex*ex).root()
    wy=dy-( -tz-ez/n)/8;wz=dz-(ty+ey/n)/8
    inside('comparison-y',wy,'.440','.444');inside('comparison-z',wz,'.530','.535')
    wn=(wy*wy+wz*wz).root();inside('comparison-center-norm',wn,'.68','.70')
    def first_quadrant(name,x,y,a,b):
        check(name+'-lower',circle(a,True)*y,circle(a,False)*x)
        check(name+'-upper',circle(b,False)*x,circle(b,True)*y)
    first_quadrant('minus-alpha',-tz,ty,'1.28','1.30')
    first_quadrant('minus-beta',-ez,ey,'.059','.063')
    first_quadrant('center-angle',wz,wy,'.86','.89')
    check('tangent-offset',q(1)/4/wn,circle('.38',True))
    h=(wn*wn-q(1)/16).root();inside('straight-length',h,'.63','.654')
    check('angular-projection-error',abs(ex),circle('.005',True))
    check('surrogate-length-lower','.99',q('.63')+(q('1.72')+q('1.28')+q('.059'))/8)
    cmp_hi=q('.654')+(q('2.54')+q('1.30')+q('.063'))/8
    check('surrogate-length-upper',cmp_hi,'1.145')
    check('lower-radius-genuine-support',cmp_hi+abs(dx)+2*q('.123')*q('.005'),'1.15')
    check('lower-radius-upper-l',q('1.15'),q(47)/40)
    sy=q(7)/25;sz=q(24)/25
    check('witness-projection','.8225',sy*dy+sz*dz)
    z0=sy*ty+sz*tz;z1=sy*ey+sz*ez
    check('witness-initial-dot',z0,'-.842');check('witness-initial-angle',z0,circle('2.57',False))
    check('witness-initial-sine',(1-z0*z0).root(),'.54')
    check('witness-final-dot',z1,'.2224');check('witness-final-angle',z1,circle('1.34',False))
    check('upper-radius-genuine-support',q(47)/40, q('.8225')+q('.15')*(q('2.57')-q('.54')+q('1.34')-1))
    d0=dy*ty+dz*tz;d1=dy*ey+dz*ez+dx*ex
    dot=ty*ey+tz*ez
    inside('two-true-directions',dot,'.29','.35')
    check('separation-angle',dot,circle(1,False))
    check('opposite-initial-projection',-d0,'.515')
    check('opposite-initial-angle',circle(2,False),-dot)
    check('opposite-initial-sine','.93',(1-dot*dot).root())
    check('opposite-initial-excluded',q('.515')+q('.15')*(q(22)/7+2-q('.93')),q(47)/40)
    check('opposite-final-projection',-d1,'-.50')
    check('opposite-final-excluded',q('-.50')+q('.15')*2*q(22)/7,q(47)/40)
    check('initial-projection',d0,'.57');check('final-projection',d1,'.57')
    check('forward-directions-excluded',q('.57')+q('.15')*q(22)/7,q(47)/40)
    check('separated-straight-length','.38',q(47)/40-q('.15')*(2*q(22)/7-1))
    check('surrogate-end-intervals-separate',2*q(22)/7*q('.123'),'.99')
    return dict(material='R924 matched first shoulder',rational_comparisons=rows,
                passed=all(row['strict'] for row in rows.values()),full_shell=False)


if __name__=='__main__':
    x=certificate()
    Path('hard-end-results').mkdir(exist_ok=True)
    Path('hard-end-results/exact-brackets.json').write_text(json.dumps(x,sort_keys=True,indent=2)+'\n')
    print(json.dumps({'strict_support_brackets':x['passed'],'comparisons':len(x['rational_comparisons'])}))
    if not x['passed']:raise SystemExit(1)
