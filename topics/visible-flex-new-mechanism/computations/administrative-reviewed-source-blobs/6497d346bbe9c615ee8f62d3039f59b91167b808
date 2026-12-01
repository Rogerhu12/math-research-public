"""Enclose the seven actual rotated positions, both corrected labeled endpoints and the entire initial diameter."""
from fractions import Fraction as Q
from functools import lru_cache
from math import atan2,pi,isqrt,factorial

from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import (
    I,F,box,SCALE,squared_lower,ceiling_sqrt,true_diameter,
)


def rounded(x):return box(x.a,x.b)
def unit(x):return I(max(Q(-1),x.a),min(Q(1),x.b))
def rowmul(A,x):return [sum(V*y for V,y in zip(a,x,strict=True)) for a in A]
def cross(x,y):return [x[(i+1)%3]*y[(i+2)%3]-x[(i+2)%3]*y[(i+1)%3] for i in range(3)]


@lru_cache(maxsize=1)
def pi_box():
    def arc(x):
        s=sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(24))
        return I(s,s+x**49/49)
    return rounded(16*arc(Q(1,5))-4*arc(Q(1,239)))


@lru_cache(maxsize=8192)
def circle(turn):
    quadrant=(4*turn+Q(1,2))//1
    x=2*(turn-Q(quadrant,4))*pi_box()
    m=(x.a+x.b)/2;er=(x.b-x.a)/2+abs(m)**21/factorial(21)
    c=sum((-1)**j*m**(2*j)/factorial(2*j) for j in range(11))
    s=sum((-1)**j*m**(2*j+1)/factorial(2*j+1) for j in range(10))
    c=unit(rounded(I(c-er,c+er)));s=unit(rounded(I(s-er,s+er)))
    return ((c,s),(-s,c),(-c,-s),(s,-c))[quadrant%4]


def evaluate(body,n):
    z=unit(n[2]);s=(1-z.sq()).sqrt()
    trig=[(I(1),I(0))]
    if s.a>0:
        inv=I(1/s.b,1/s.a);x=unit(n[0]*inv);y=unit(n[1]*inv)
        for _ in range(body.maxk):
            a,b=trig[-1]
            trig.append((unit(rounded(a*x-b*y)),unit(rounded(a*y+b*x))))
    else:trig += [(I(-1,1),I(-1,1))]*body.maxk
    return body.position(body.radial(z.a,z.b),trig)


class AffineCover:
    def __init__(self,mother,live,coefficients):
        self.mother=mother;self.live=live;self.maxk=max(mother.maxk,live.maxk)
        q=[sum(F(row[i]) for row in coefficients) for i in range(7)]
        xx,yy,zz,xy,xz,yz=self.v=q[:6];self.s=q[6]
        self.E=[[xx,xy,xz],[xy,yy,yz],[xz,yz,zz]]
        A=[[v+int(i==j) for j,v in enumerate(row)] for i,row in enumerate(self.E)]
        self.cof=[cross(A[(i+1)%3],A[(i+2)%3]) for i in range(3)]
    def radial(self,l,r):return self.mother.radial(l,r),self.live.radial(l,r)
    def position(self,rad,trig):
        # sign-independent straight envelope for the physical initial numerator before the bounded normal field
        m=self.mother.position(rad[0],trig);v=self.live.position(rad[1],trig)
        a=rowmul(self.E,m)
        return [rounded(x+y) for x,y in zip(v,a,strict=True)]

    @lru_cache(maxsize=512)
    def point(self,z,p,half_tan,eps):
        u=half_tan;c=(1-u*u)/(1+u*u);s=2*u/(1+u*u)
        x,y=circle(p);rs=I(1-z*z).sqrt();n=[rs*x,rs*y,I(z)]
        v=self.live.point(z,p);m=self.mother.point(z,p)
        v=[v0+a for v0,a in zip(v,rowmul(self.E,m),strict=True)]
        if self.s==0:return v
        directions=[]
        for j in range(3):
            a=(j+1)%3;b=(j+2)%3;ends=[]
            for sg in (-1,1):
                nn=n.copy();nn[a]=c*n[a]-sg*s*n[b];nn[b]=sg*s*n[a]+c*n[b]
                ends.append(evaluate(self.mother,nn))
            directions.append([rounded((y-x)*(1/(2*s))) for x,y in zip(*ends,strict=True)])
        J=[I(0),I(0),I(0)]
        for i in range(3):
            w=cross(directions[(i+1)%3],directions[(i+2)%3])
            J=[rounded(x+n[i]*y) for x,y in zip(J,w,strict=True)]
        a=rowmul(self.cof,J);mag=(sum(t.sq() for t in a)+eps*eps).sqrt()
        inv=I(1/mag.b,1/mag.a)
        return [rounded(vi+self.s*unit(t*inv)) for vi,t in zip(v,a,strict=True)]


def strict(mother,live,mat,chart,reg,settings,terminal_pair):
    f=[AffineCover(mother,live,b) for b in mat]
    u=Q(settings['rational_half_tan']);eps=Q(settings['regularizer'])
    d,active=true_diameter(f[0],*settings['diameter_cells'])
    D=d+2*abs(f[0].s);out=[]
    for part in reg['components']:
        w=list(map(F,part['weights']));wt=sum(w)
        w=[t/wt for t in w];x=[];y=[];err=Q(0);tags=[]
        for i in part['indices']:
            v=chart.labels[i];z=max(Q(-1),min(Q(1),F(v[2])))
            p=Q(round(atan2(v[1],v[0])*2**30/(2*pi)),2**30)
            x0=f[0].point(z,p,u,eps);y1=f[1].point(z,p-Q(1,2),u,eps)
            for arr,pos in ((x,x0),(y,y1)):arr.append([(a.a+a.b)/2 for a in pos])
            err=max(err,sum(ceiling_sqrt(sum(((a.b-a.a)/2)**2 for a in pos)) for pos in (x0,y1)))
            tags.append([str(z),str(p)])
        q=squared_lower(x,y,w,part['parity'])
        lower=max(Q(0),Q(isqrt(q.numerator*SCALE*SCALE//q.denominator),SCALE)-err)
        out.append(dict(parity=part['parity'],lower=str(lower),combined_position_error=str(err),tags=tags,weights=list(map(str,w))))
    # A true terminal chord compared with the whole initial upper bound also separates the two images.
    end=[]
    for v in terminal_pair:
        z=max(Q(-1),min(Q(1),F(v[2])));p=Q(round(atan2(v[1],v[0])*2**30/(2*pi)),2**30)
        end.append(f[1].point(z,p,u,eps))
    diff=[x-y for x,y in zip(*end,strict=True)]
    ss=sum(q.sq().a for q in diff)
    chord=Q(isqrt(ss.numerator*SCALE*SCALE//ss.denominator),SCALE)
    return dict(terminal_chord_lower=str(chord),unregistered_image_distance_lower=str(max(Q(0),(chord-D)/2)),
                diameter_upper=str(D),affine_cartesian_diameter_upper=str(d),initial_offset_budget=str(2*abs(f[0].s)),
                diameter_active=active,two_handed_material=out,lower_ratio=str(min(Q(v['lower']) for v in out)/D))
