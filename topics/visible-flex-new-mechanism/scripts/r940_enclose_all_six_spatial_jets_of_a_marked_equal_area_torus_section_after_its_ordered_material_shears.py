"""Outward spatial two-jets of a genuine registered, equal-area torus section."""
from fractions import Fraction

import numpy as np
from flint import arb

from affine_conformal_rows import DEN
from certify_complete_areas_and_material_motion import moments,gauss10
from endpoint_conformal_proof import endpoint_area
from forward_bounds import I,Spline,box,stack,isum,up,down
from interval_material_anchors import combine,exact_parameter

HESS=((1,1),(1,2),(2,2))


def rational(q):
    v=float(q)
    if Fraction(v)==q:return I(v)
    return I(down(v),up(v))


def integral_controls(C):
    a=np.asarray(C)
    if a.dtype.kind not in 'iu' or np.max(abs(a.astype(object)))>=2**52:
        raise ArithmeticError('saved control net needs exact integer conversion')
    return I(a.astype(float))


def blend(nodes,controls,t,den,smooth):
    if den<=0 or int(den)!=den or den>=2**52:raise ArithmeticError('invalid control denominator')
    j,v=combine(nodes,t,smooth)
    return (integral_controls(controls[j])*rational(1-v)+integral_controls(controls[j+1])*rational(v))/int(den)


class Jet:
    def __init__(self,parts):
        self.a=tuple(box(v) for v in parts)

    @classmethod
    def const(cls,v):
        return cls((v,0.,0.,0.,0.,0.))

    def __add__(self,y):
        y=jet(y)
        return Jet([a+b for a,b in zip(self.a,y.a)])

    __radd__=__add__

    def __neg__(self):return Jet([-v for v in self.a])

    def __sub__(self,y):return self+(-jet(y))

    def __rsub__(self,y):return jet(y)+(-self)

    def __mul__(self,y):
        x=self.a;y=jet(y).a
        parts=[x[0]*y[0],x[1]*y[0]+x[0]*y[1],x[2]*y[0]+x[0]*y[2]]
        for h,(i,j) in enumerate(HESS,3):
            parts.append(x[h]*y[0]+x[i]*y[j]+x[j]*y[i]+x[0]*y[h])
        return Jet(parts)

    __rmul__=__mul__

    def univariate(self,f,df,h):
        a=self.a
        return Jet([f,df*a[1],df*a[2]]+[df*a[v]+h*a[i]*a[j] for v,(i,j) in enumerate(HESS,3)])

    def reciprocal(self):
        a=self.a[0]
        if np.any(a.l<=0):raise ArithmeticError('positive reciprocal needs a smaller spatial cell')
        t=I(1.)/a
        return self.univariate(t,-t.sq(),2*t*t.sq())

    def positive_cube(self):
        a=self.a[0];p=I(np.maximum(a.l,0.),np.maximum(a.h,0.))
        return self.univariate(p*p.sq(),3*p.sq(),6*p)


def jet(x):
    return x if isinstance(x,Jet) else Jet.const(x)


class Field:
    def __init__(self,C):
        self.base=Spline(C)
        self.d=[self.base,Spline(self.base.first[0],(4,5)),Spline(self.base.first[1],(5,4)),
                Spline(self.base.second[0][0],(3,5)),Spline(self.base.second[0][1],(4,4)),
                Spline(self.base.second[1][1],(5,3))]

    def compose(self,z):
        coordinates=stack([v.a[0] for v in z])
        raw=[f.at(coordinates) for f in self.d]
        output=[]
        for k in range(raw[0].l.shape[1]):
            val,dx,dy,dxx,dxy,dyy=[q[:,k] for q in raw]
            a,b=z[0].a,z[1].a
            parts=[val,dx*a[1]+dy*b[1],dx*a[2]+dy*b[2]]
            for h,(i,j) in enumerate(HESS,3):
                parts.append(dx*a[h]+dy*b[h]+dxx*a[i]*a[j]+
                             dxy*(a[i]*b[j]+a[j]*b[i])+dyy*b[i]*b[j])
            output.append(Jet(parts))
        return output


class Shear:
    def __init__(self,C,marks=None,t=0.):
        self.field=Field(C)
        self.marks=marks
        if marks is None:return
        self.anchor=self.field.base.at(I(marks.q))
        s=Fraction(float(t));cut=Fraction(.10)
        self.strength=rational(max(Fraction(0),1-min(s,1-s)/cut))
        self.r2=I(float(marks.radius)).sq()
        if self.r2.l<=0 or self.r2.h>=.0625:raise ArithmeticError('invalid marked radius')

    def apply(self,z):
        for k in (0,1):
            f=self.field.compose(z)[k]
            if self.marks is not None and self.strength.h>0:
                ranges=[v.a[0] for v in z]
                if any(np.max(w.h-w.l)>.9 or np.max(w.mag())>2**40 for w in ranges):
                    raise ArithmeticError('subdivide before selecting periodic marked lifts')
                for j,center in enumerate(self.marks.q):
                    shifts=[np.rint(.5*w.l+.5*w.h-c).astype(np.int64) for w,c in zip(ranges,center)]
                    anchor=self.strength*self.anchor[j,k]
                    for a in (-1,0,1):
                        for b in (-1,0,1):
                            offsets=[I(c)+I(e+v) for c,e,v in zip(center,shifts,(a,b))]
                            d2=isum((x-y).sq() for x,y in zip(ranges,offsets))
                            if np.all(d2.l>=self.r2.h):continue
                            gaps=[x-y for x,y in zip(z,offsets)]
                            bump=(1-(gaps[0]*gaps[0]+gaps[1]*gaps[1])*(I(1.)/self.r2)).positive_cube()
                            f=f-bump*anchor
            z[k]=z[k]+f


def bounds(lo,hi):
    return I(down(float(lo.lower())),up(float(hi.upper())))


class Section:
    def __init__(self,K,ts,k,g,layers,area_star=None,area=None,unit_scale=False):
        t=float(ts[k])
        self.world=Field(integral_controls(K[k])/DEN)
        marks=g['locks']
        self.shears=[Shear(blend(ts,z,t,g['chart_den'],True),marks,t) for z in reversed(layers)]
        for nodes,z in g['extra']:
            self.shears.append(Shear(blend(nodes,z,t,g['chart_den'],False),marks,t))
        chart=g['chart']
        self.shears.extend(Shear(blend(chart['nodes'],c,t,chart['denominator'],True)) for c in chart['layers'])
        c=g['c']
        self.shears.append(Shear(blend(c['time'],c['chart'][g['ix']],t,int(c['chart_denominator']),True)))
        f=g['f'];j,v=combine(f['shift_time'],t,True)
        self.shift=[rational((1-v)*Fraction(float(x))+v*Fraction(float(y)))
                    for x,y in zip(f['registered_shift'][j],f['registered_shift'][j+1])]
        self.b=[rational(x) for x in exact_parameter(g['maps'],t)]
        self.bb=isum(b.sq() for b in self.b)
        if unit_scale:
            self.scale=I(1.)
            return
        if area is None:area=endpoint_area(K[k],stack(self.b),sub=3)
        if area_star is None:
            area_star=moments(integral_controls(g['source'][0])/DEN,gauss10(),2)
        if not area[0]>0 or not area_star[0]>0:raise ArithmeticError('positive true section area required')
        self.scale=bounds((area_star[0]/area[1]).sqrt(),(area_star[1]/area[0]).sqrt())

    def at(self,q):
        q=box(q)
        z=[Jet((q[:,k],float(k==0),float(k==1),0.,0.,0.)) for k in (0,1)]
        for S in self.shears:S.apply(z)
        z=[a+b for a,b in zip(z,self.shift)]
        x=self.world.compose(z)
        x2=sum((v*v for v in x),Jet.const(0.))
        den=1-2*sum((v*b for v,b in zip(x,self.b)),Jet.const(0.))+x2*self.bb
        inv=den.reciprocal()
        y=[(v-x2*b)*inv*self.scale for v,b in zip(x,self.b)]
        return stack([stack([v.a[j] for v in y]) for j in range(6)],axis=1)
