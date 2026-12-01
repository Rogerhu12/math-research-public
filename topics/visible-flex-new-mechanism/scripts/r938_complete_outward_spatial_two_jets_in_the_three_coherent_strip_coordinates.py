"""Outward Cartesian two-jets of the coherent strong shell in the three fixed strip coordinates."""
from functools import lru_cache
import numpy as np
from r938_outward_binary_intervals_for_the_actual_registered_strip import (
    Box,asbox,sm,negative_exponential,total)
from r938_enclose_the_coherent_spines_and_their_two_true_derivatives_through_physical_time import (
    primitive,director,parameters)
from r938_the_rounded_material_strip_and_its_whole_cartesian_reference import L,W,R,tip_labels,chart
from r938_shear_the_complete_strong_turn_and_measure_signed_curvature_area import centers
from r938_local_spatial_jets_and_their_complete_position_on_the_strong_sphere import frames
from r938_bernstein_primitives_and_actual_spatial_jets_of_the_coherent_strong_shell import position

PAIRS=((0,0),(0,1),(0,2),(1,1),(1,2),(2,2))
ZERO=Box(0.)
ONE=Box(1.)

class Jet:
    def __init__(self,a,d=None,h=None):
        self.a=asbox(a)
        self.d=(ZERO,)*3 if d is None else tuple(d)
        self.h=(ZERO,)*6 if h is None else tuple(h)
    def __add__(self,b):
        if not isinstance(b,Jet):return Jet(self.a+b,self.d,self.h)
        return Jet(self.a+b.a,[x+y for x,y in zip(self.d,b.d)],[x+y for x,y in zip(self.h,b.h)])
    __radd__=__add__
    def __neg__(self):return Jet(-self.a,[-x for x in self.d],[-x for x in self.h])
    def __sub__(self,b):return self+(-b)
    def __rsub__(self,b):return -self+b
    def __mul__(self,b):
        if not isinstance(b,Jet):
            return Jet(self.a*b,[x*b for x in self.d],[x*b for x in self.h])
        return Jet(self.a*b.a,[x*b.a+self.a*y for x,y in zip(self.d,b.d)],
            [self.h[k]*b.a+self.a*b.h[k]+self.d[i]*b.d[j]+self.d[j]*b.d[i] for k,(i,j) in enumerate(PAIRS)])
    __rmul__=__mul__
    def __truediv__(self,b):
        return self*b.inverse() if isinstance(b,Jet) else self*(ONE/b)
    def apply(self,value,first,second):
        return Jet(value,[first*x for x in self.d],[first*self.h[k]+second*self.d[i]*self.d[j] for k,(i,j) in enumerate(PAIRS)])
    def sq(self):return self.apply(self.a.sq(),2*self.a,Box(2.))
    def smooth(self):
        z=self.a.clip(0.,1.)
        return self.apply(sm(z),30*z.sq()*(1.-z).sq(),60*z*(1.-z)*(1.-2*z))
    def expneg(self):
        # The caller establishes a nonnegative argument before exponentiation.
        value=negative_exponential(self.a.clip(0.,np.inf))
        return self.apply(value,-value,value)
    def inverse(self):
        v=ONE/self.a
        return self.apply(v,-v.sq(),2*v.sq()*v)
    def quartic(self):
        v=self.a.clip(0.,np.inf)
        return self.apply(v.sq().sq(),4*v.sq()*v,12*v.sq())
    def component(self,i):
        def at(b):return b if b.lo.ndim==0 else b[i]
        return Jet(at(self.a),list(map(at,self.d)),list(map(at,self.h)))
    def summed(self):
        def s(b):return b if b.lo.ndim==0 and np.all(b.lo==0.) and np.all(b.hi==0.) else total(b+Box(np.zeros_like(self.a.lo)),0)
        return Jet(s(self.a),list(map(s,self.d)),list(map(s,self.h)))

def variable(a,i):return Jet(a,[Box(float(k==i)) for k in range(3)])
def dot(a,b):return sum((x*y for x,y in zip(a,b,strict=True)),Jet(0.))
def row(X,J,j):return dot(X,[J[i,j] for i in range(3)])
def union(a,b):return Box(np.minimum(a.lo,b.lo),np.maximum(a.hi,b.hi))
def coord(x,s):return x.apply(*s)
def line(u,y,h,lo,hi,error):
    c=primitive(u.a,lo,hi,error);n=director(u.a,lo,hi)
    return (coord(u,c[0])+h*coord(u,n[0]),y,coord(u,c[1])+h*coord(u,n[1]))

@lru_cache(maxsize=8)
def cap_anchor(sx,sy,error):
    m=np.zeros((1,6,3));m[0,0]=[sx*L/2,sy*W,0.]
    native=position(m,0.)[0,0]
    result=line(Jet(m[0,0,0]),Jet(m[0,0,1]),Jet(0.),0.,0.,error)
    # The declared exact anchor and the frozen binary center used to plot its field both lie in these boxes.
    return [union(p.a,Box(n)) for p,n in zip(result,native,strict=True)]

def bumps(M,triples,r):
    out=[]
    for c,e,f in triples:
        d=[x-a for x,a in zip(M,c,strict=True)]
        w=(1.-sum(z.sq() for z in d)/r**2).quartic()
        z=dot(d,e)/r;v=dot(d,f)/r
        out.extend((w,w*z,w*v,w*z.sq()*.5,w*z*v,w*v.sq()*.5))
    return out

def static(M,ref,source,error):
    u,y,h=M;one=Jet(1.)
    side=2*((y+W)/(2*W)).smooth()-1.
    edge=((u-.315)/.046).smooth()+((-u-.315)/.046).smooth()
    mask=1.-edge*((h-.065)/.025).smooth();scale=one
    for a,b,c in tip_labels():
        scale=scale*(1.-(((u-a)/.042).sq()+((y-b)/.045).sq()+((h-c)/.045).sq()).expneg())
    x0,y0,h0,wx,wy,wz=np.array(centers()).T
    dist=(((u-x0)/wx).sq()+((y-y0)/wy).sq()+((h-h0)/wz).sq())*.5
    floor=float(np.min(dist.a.lo))
    shifted=(dist-floor).expneg()
    # The shift is a constant chosen once for this cell; all spatial derivatives of the common factor cancel.
    normal=shifted.summed().inverse()
    first=shifted*normal*(scale*mask);second=shifted*normal*(scale*(1.-mask))
    n=len(x0)
    out=[first.component(i) for i in range(n)]+[second.component(i) for i in range(n)]
    out.extend((one,side,u/(L/2+R),y/(W+R),h/R))
    for x in (-.30,0.,.30):
        for z in (-.084,.084):
            w=((((u-x)/.22).sq()+((h-z)/.082).sq())*.5).expneg()
            out.extend((w,w*side,w*y/(W+R)))
    raw=dist.expneg()
    out.extend(raw.component(i) for i in range(n))
    for x in (-.35,-.20,0.,.20,.35):
        z=(u-x)/.155;w=z.sq().expneg()
        out.extend((w,w*z,w*y/.125,w*h/.105,w*z.sq(),w*(y/.125)*(h/.105)))
    top=((y+.018)/.036).smooth()
    for sx in (-1,1):
        mark=((sx*u-(L/2-.14))/.14).smooth()
        for sy in (-1,1):
            win=mark*(top if sy>0 else 1.-top);anchor=cap_anchor(sx,sy,error)
            out.extend([win,*[win*(v-c)/R for v,c in zip(ref,anchor,strict=True)]])
    for x,y0,z in chart(source['registration_basis_labels'])[:,0]:
        s=(u-x)/.22;w=(s.sq()+((y-y0)/.105).sq()+((h-z)/.11).sq()).expneg()
        out.extend((w,w*s))
    for xyz in chart(source['normal_disk_centers']+source['mobile_support_labels'])[:,0]:
        z=[(v-d)/r for v,d,r in zip(M,xyz,(.085,.058,.060),strict=True)]
        w=(sum(v.sq() for v in z)*.5).expneg()
        out.extend([w,*[w*v for v in z]])
    out.extend(bumps(M,frames(source['localized_cartesian_jet_centers']),source['jet_radius']))
    return out,side

def combination(features,coeff):
    if len(features)!=len(coeff.lo):raise ArithmeticError('the actual Cartesian field lost a scalar column')
    get=lambda x:[x.a,*x.d,*x.h]
    slots=list(zip(*(get(v) for v in features),strict=True))
    components=[]
    for j in range(3):
        result=[]
        for p in slots:
            a=Box(np.stack([v.lo for v in p]),np.stack([v.hi for v in p]))
            result.append(total(a*coeff[:,j],0))
        components.append(Jet(result[0],result[1:4],result[4:]))
    return components

def image(bounds,tlo,thi,coeff,source,frozen,origin,more,radius,error):
    M=[variable(Box(*b),i) for i,b in enumerate(bounds)];u,y,h=M
    ref=line(u,y,h,0.,0.,error);fixed,side=static(M,ref,source,error)
    ax=[coord(u,c) for c in primitive(u.a,0.,0.,error,True)]
    def assemble(lo,hi,features,q):
        bend=line(u,y,h,lo,hi,error);s,width=parameters(lo,hi)[-2:]
        base=[ref[0]-ax[0]*s,y+side*(width-W),ref[2]-ax[1]*s]
        j=q[-3:];value=combination(features,q[:-3])
        return [p+v+row([b-a for b,a in zip(bend,base)],j,i) for i,(p,v) in enumerate(zip(value,base))]
    z=assemble(1.,1.,fixed,Box(frozen))
    A=[(v-c)/.5 for v,c in zip(z,origin,strict=True)]
    full=[*fixed,*A,*[A[i].sq() if i==j else A[i]*A[j] for i,j in PAIRS],*bumps(M,frames(more),radius)]
    return assemble(tlo,thi,full,coeff),ref

def tensor(y):
    H=[]
    for z in y:
        mat=[[None]*3 for _ in range(3)]
        for (i,j),v in zip(PAIRS,z.h,strict=True):mat[i][j]=mat[j][i]=v
        H.append(mat)
    return [list(z.d) for z in y],H
