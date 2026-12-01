"""Preserve the full original load while changing only the argument of its nonlinear latitude correction."""
from copy import copy
from fractions import Fraction as Q
from r935_close_the_material_latitude_with_its_actual_vertical_height import Latitude
from r935_enclose_a_whole_quartic_by_bilinear_meridian_supports_and_true_latitude_offsets import (
    ClosedBody,PolarSupport,PolynomialBody,old_displacement,diameter,box,I,DEN,ZERO)
from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import F


class Tempered(Latitude):
    def __init__(self,*args,ratio):
        super().__init__(*args)
        self.ratio=ratio

    def six(self,q):
        h=float(q[0])
        if not self.blend and not self.scale:
            self.V=self.C.V
            return self.C.six(q)
        ex,dv,_,_,_,D,dD=self.fields(self.ratio*h)
        self.V=self.C.V+self.ratio*(self.blend*dv+self.scale*dD)
        return self.X+h*self.C.V+self.blend*ex+self.scale*D+self.P@q[1:].reshape(-1,3)

    def diagnostic(self,h):
        return super().diagnostic(self.ratio*h)


class Whole(ClosedBody):
    def __init__(self,*args,ratio):
        super().__init__(*args)
        self.internal=copy(self)
        self.internal.h*=F(ratio)
        self.internal.t=self.internal.h/self.ell

    def latitude_offset(self,rad,angles,point):
        return ClosedBody.latitude_offset(self.internal,rad,angles,point)

    def position(self,rad,angles):
        base=PolynomialBody.position(self,rad[0],angles)
        extra=old_displacement(self.internal,rad,angles)
        u,v=self.latitude_offset(rad,angles,rad[2])
        return [box(a.a+b.a+Q(c.a,DEN),a.b+b.b+Q(c.b,DEN)) for a,b,c in zip(base,extra,(u,v,ZERO))]


class Support(PolarSupport):
    def position(self,unused,angles):
        b=self.body
        a,c=[PolynomialBody.position(b,rad,angles) for rad in self.hull]
        if b.blend:
            angles=[[I(max(Q(-1),x.a-Q(710*k,113*self.np)),min(Q(1),x.b+Q(710*k,113*self.np))) for x in pair]
                    for k,pair in enumerate(angles)]
            extra=old_displacement(b.internal,self.rad,angles)
        else:
            extra=[I(0)]*3
        return [box(min(x.a,y.a)-e+v.a+Q(h.a,DEN),max(x.b,y.b)+e+v.b+Q(h.b,DEN))
                for x,y,e,v,h in zip(a,c,self.eps,extra,(*self.lat,ZERO))]


def true_support(body,nz,np_,K):
    return diameter(Support(body,nz,np_),nz,np_,K)
